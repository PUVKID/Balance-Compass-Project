import unittest
import numpy as np
from bandlab.all_results import choose_lambda,policy_targets,resolved_cell,period_mask

class ResultContracts(unittest.TestCase):
    def test_lambda_tie_uses_smallest_declared_penalty(self):
        self.assertEqual(choose_lambda({0.:1.,.01:1.,.05:.9,.1:.8}),0.)
        with self.assertRaises(ValueError):choose_lambda({0.:1.})
    def test_runtime_primary_alias_matches_selected_family_without_extra_cell(self):
        cell=dict(group='auxiliary',series='selected_primary',family='selected_primary',interval='normalized63',period='test',policy='ai',cost_bps=5,every=5,id='retained')
        got=resolved_cell(cell,'ridge')
        base=resolved_cell(dict(cell,group='base',series='ridge',family='ridge',interval='normalized252'),'ridge')
        self.assertEqual(got['canonical_key'],base['canonical_key']);self.assertEqual(got['id'],'retained')
    def test_softmax_has_no_leverage_and_risk_only_ignores_point_prediction(self):
        p=np.array([[.01,-.01]]);h=np.array([[.02,.01]])
        a=policy_targets('risk_only',p,h);b=policy_targets('risk_only',-p,h)
        np.testing.assert_array_equal(a,b);self.assertAlmostEqual(float(a.sum()),1.)
        np.testing.assert_array_equal(policy_targets('equal_weight',p,h),[[.5,.5]])
    def test_development_trading_mask_excludes_last_unmatured_label(self):
        dates=np.array(['20201231','20210104','20231229','20240102','20260102'])
        mask=period_mask(dates,np.arange(5),'development_trade',first_calibration_target=3)
        np.testing.assert_equal(mask,[False,True,False,False,False])

if __name__=='__main__':unittest.main()
