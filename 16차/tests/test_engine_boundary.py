import tempfile,unittest
from pathlib import Path
import numpy as np
from bandlab.engine import atomic_json,read_control,checked_packet,validate_resume

class EngineBoundaries(unittest.TestCase):
    def test_stop_intent_and_malformed_control_fail_closed(self):
        with tempfile.TemporaryDirectory() as directory:
            p=Path(directory)/'control.json'
            self.assertFalse(read_control(p))
            atomic_json(p,dict(status='running',targets=[],intent=None));self.assertTrue(read_control(p))
            for change in ({'status':'paused'},{'intent':'stop'},{'targets':[12]},{'mirror_stop':True}):
                atomic_json(p,dict(dict(status='running',targets=[],intent=None),**change));self.assertFalse(read_control(p))
            p.write_text('{',encoding='utf8');self.assertFalse(read_control(p))
    def test_resume_contract_changes_never_allow_factory(self):
        previous=dict(run_id='a',freeze_sha='b',runtime={'numpy':'2'})
        validate_resume(previous,previous)
        for change in ({'run_id':'new'},{'freeze_sha':'changed'},{'runtime':{'numpy':'3'}}):
            with self.assertRaises(ValueError):validate_resume(previous,dict(previous,**change))
    def test_prediction_packet_checks_absolute_target_and_shape(self):
        p=dict(target_indices=np.array([100,101]),origin_indices=np.array([98,99]),pred=np.zeros((2,49)),y=np.zeros((2,49)),sigma=np.ones((2,49)),
            rf_origin=np.zeros(2),target_dates=np.array(['20200102','20200103']),test_features_sha=np.array('0'*64))
        checked_packet(p)
        with self.assertRaises(ValueError):checked_packet(dict(p,origin_indices=np.array([99,100])))
        with self.assertRaises(ValueError):checked_packet(dict(p,pred=np.zeros((2,48))))

if __name__=='__main__':unittest.main()
