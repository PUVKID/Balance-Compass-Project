import unittest,tempfile,json,hashlib,sys,types
from pathlib import Path
from unittest.mock import patch
from rentlab import experiment_runner as runner
from rentlab import engine

class ExecutionCodeGuardV12(unittest.TestCase):
    def fixture(self,base):
        root=base/'input';root.mkdir();(root/'수집진행.json').write_text(json.dumps(dict(stage='completed',processed=48,normalized=48)),encoding='utf8')
        (root/'자료_manifest.json').write_text('{}',encoding='utf8')
        code=base/'code';(code/'rentlab').mkdir(parents=True)
        (code/'rentlab/engine.py').write_text('# controlled engine',encoding='utf8')
        module=code/'rentlab/research_metrics.py';module.write_text('# controlled analysis',encoding='utf8')
        return root,code,module
    def test_analysis_module_change_during_run_cannot_complete(self):
        with tempfile.TemporaryDirectory() as tmp:
            base=Path(tmp);root,code,module=self.fixture(base)
            def fake_run(*a,**k):module.write_text('# changed',encoding='utf8');return dict(mode='SYNTHETIC',rows=1)
            with patch.object(runner,'ROOT',code):result=runner.execute(root,base/'run',run=fake_run)
            self.assertEqual(result,2)
            state=json.loads((base/'run/학습진행.json').read_text(encoding='utf8'));self.assertEqual(state['status'],'failed')
            self.assertIn('코드',state['error'])
    def test_analysis_module_change_during_combination_cannot_complete(self):
        with tempfile.TemporaryDirectory() as tmp:
            base=Path(tmp);root,code,module=self.fixture(base)
            def combine(*a,**k):module.write_text('# changed',encoding='utf8')
            with patch.object(runner,'ROOT',code),patch.object(runner,'combine_results',side_effect=combine):
                result=runner.execute(root,base/'run',run=lambda *a,**k:dict(mode='SYNTHETIC',rows=1),with_holdout='서울특별시')
            self.assertEqual(result,2)
    def test_unchanged_code_hashes_recorded(self):
        with tempfile.TemporaryDirectory() as tmp:
            base=Path(tmp);root,code,module=self.fixture(base)
            with patch.object(runner,'ROOT',code):result=runner.execute(root,base/'run',run=lambda *a,**k:dict(mode='SYNTHETIC',rows=1))
            self.assertEqual(result,0)
            state=json.loads((base/'run/학습진행.json').read_text(encoding='utf8'))
            self.assertIn('code_files_sha256',state)
            self.assertEqual(state['code_files_sha256']['rentlab/research_metrics.py'],hashlib.sha256(module.read_bytes()).hexdigest())
    def test_direct_engine_rejects_changed_analysis_code_before_publish(self):
        actual_binary=engine.rust_binary()
        with tempfile.TemporaryDirectory() as tmp:
            base=Path(tmp);_,code,module=self.fixture(base)
            fake=types.ModuleType('rentlab.research_metrics')
            def research(*a,**k):module.write_text('# changed',encoding='utf8');return dict(hypotheses=[],artifacts=[])
            fake.write_research_results=research
            def fit(data,*a,**k):return {'split_counts':{}},data.copy(),{}
            with patch.object(engine,'ROOT',code),patch.object(engine,'rust_binary',return_value=actual_binary),patch.object(engine,'fit_target',side_effect=fit),patch.object(engine,'write_artifacts',return_value=[]),patch.dict(sys.modules,{'rentlab.research_metrics':fake}):
                with self.assertRaises(ValueError):engine.run(base/'result',synthetic=True)
            self.assertFalse((base/'result').exists())
