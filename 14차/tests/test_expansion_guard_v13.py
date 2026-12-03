import json,tempfile,unittest
from pathlib import Path
from unittest.mock import patch
import pandas as pd
from rentlab import engine,expansion

class ExpansionGuardV13(unittest.TestCase):
    def exercise(self,base,mutate):
        module=base/'code/rentlab/feature_store.py';module.parent.mkdir(parents=True);module.write_text('# before')
        features=base/'features.json';features.write_text(json.dumps(dict(features=['base_rate'],sha256='0'*64)))
        raw=engine.synthetic_data().iloc[:2]
        obs=pd.DataFrame({'feature':['base_rate']})
        data=pd.DataFrame({'rent':[0,10],'source_row_id':['a','b']})
        predictions=pd.DataFrame({'date':['2025-01-01'],'region':['x'],'cluster_id':['a'],'external_matched':[True]})
        def comparison(*a,**k):
            if mutate:module.write_text('# changed')
            return {},predictions.copy()
        with patch.object(engine,'ROOT',base/'code'),patch.object(expansion,'readiness',return_value={'ready':True}),patch.object(expansion,'validate_feature_manifest',return_value=obs),patch.object(engine,'read_manifest',return_value=(raw,{})),patch.object(engine,'prepare',return_value=(data.assign(exclusion_reason=''),{})),patch.object(expansion,'join_features',return_value=(data,{})),patch.object(expansion,'run_comparison',side_effect=comparison):
            return expansion.evaluate(base/'contracts.json',features,base/'result')
    def test_expansion_cannot_publish_mixed_code(self):
        with tempfile.TemporaryDirectory() as tmp:
            base=Path(tmp)
            with self.assertRaisesRegex(ValueError,'코드'):self.exercise(base,True)
            self.assertFalse((base/'result').exists())
            self.assertFalse(list(base.glob('.expansion-*')))
    def test_expansion_records_unchanged_code(self):
        with tempfile.TemporaryDirectory() as tmp:
            base=Path(tmp);result=self.exercise(base,False)
            self.assertIn('code_files_sha256',result)
            self.assertIn('rentlab/feature_store.py',result['code_files_sha256'])
