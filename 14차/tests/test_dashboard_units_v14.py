import json,tempfile,unittest
from pathlib import Path
import run_dashboard

class DashboardUnitTests(unittest.TestCase):
 def test_model_call_progress_sanitized_and_strict_denominator(self):
  with tempfile.TemporaryDirectory() as directory:
   p=Path(directory)/'progress.json'
   good=dict(status='running',expected_model_fits=32,completed_model_fits=4,progress_unit='completed_outer_model_fit_calls_not_research_completion',private_path='secret')
   p.write_text(json.dumps(good),encoding='utf8');r=run_dashboard.read_progress(p)
   self.assertEqual((r.get('completed_model_fits'),r.get('expected_model_fits')),(4,32));self.assertNotIn('private_path',r)
   for invalid in [dict(completed_model_fits=True),dict(completed_model_fits=-1),dict(completed_model_fits=33),dict(expected_model_fits=0),dict(expected_model_fits=32.0),dict(progress_unit='whole_research_percent'),dict(expected_model_fits=10**1000),dict(expected_model_fits=10**1001,completed_model_fits=10**1000),dict(expected_model_fits=2**53)]:
    p.write_text(json.dumps({**good,**invalid}),encoding='utf8')
    with self.subTest(invalid=invalid):self.assertEqual(run_dashboard.read_progress(p).get('status'),'unavailable')

 def test_source_units_and_labels_retained_but_private_fields_not_exposed(self):
  with tempfile.TemporaryDirectory() as directory:
   p=Path(directory)/'progress.json';p.write_text(json.dumps(dict(stage='collecting',processed=1,total=2,normalized=1,rows=10,unit='자료묶음',source_label='선택한 공식자료 취득',normalization_label='CSV 구조 검사',scope_note='선택한2종이며전체국내자료아님',private_path='secret')),encoding='utf8')
   r=run_dashboard.read_progress(p,collection=True)
   self.assertEqual(r.get('unit'),'자료묶음');self.assertEqual(r.get('source_label'),'선택한 공식자료 취득');self.assertIn('scope_note',r);self.assertNotIn('private_path',r)
 def test_labels_cannot_be_objects(self):
  with tempfile.TemporaryDirectory() as directory:
   p=Path(directory)/'progress.json';p.write_text(json.dumps(dict(unit={'not':'text'})),encoding='utf8')
   self.assertEqual(run_dashboard.read_progress(p,collection=True).get('status'),'unavailable')
 def test_per_source_bytes_sanitized(self):
  with tempfile.TemporaryDirectory() as directory:
   p=Path(directory)/'progress.json';p.write_text(json.dumps(dict(sources=[dict(name='상권',downloaded_bytes=10,total_bytes=20,stage='downloading_archive',private='hidden')])),encoding='utf8')
   r=run_dashboard.read_progress(p,collection=True)
   self.assertEqual(r.get('sources'),[dict(name='상권',downloaded_bytes=10,total_bytes=20,stage='downloading_archive')])
 def test_invalid_per_source_bytes_rejected(self):
  with tempfile.TemporaryDirectory() as directory:
   p=Path(directory)/'progress.json'
   for value in [True,-1,'10']:
    p.write_text(json.dumps(dict(sources=[dict(name='상권',downloaded_bytes=value,total_bytes=20,stage='downloading_archive')])),encoding='utf8')
    with self.subTest(value=value):self.assertEqual(run_dashboard.read_progress(p,collection=True).get('status'),'unavailable')
