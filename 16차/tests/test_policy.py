import math,unittest
import numpy as np
from bandlab.policy import decide_rebalance

class PolicyHandCases(unittest.TestCase):
    def case(self,**changes):
        args=dict(wealth=100.,current=[.5,.5],target=[.75,.25],mu=[.01,0.],halfwidth=[.02,.02],rf=0.,cost_rate=0.,penalty=.1)
        args.update(changes);return decide_rebalance(**args)

    def test_zero_cost_gain_and_box_margin_handcalculation(self):
        r=self.case();self.assertTrue(r['trade'])
        self.assertAlmostEqual(r['expected_gain'],.0025)
        self.assertAlmostEqual(r['risk_margin'],.001)

    def test_large_uncertainty_blocks_positive_point_gain(self):
        r=self.case(penalty=.5);self.assertFalse(r['trade'])
        self.assertAlmostEqual(r['risk_margin'],.005)

    def test_implicit_fee_is_in_gain_once(self):
        r=self.case(cost_rate=.01,penalty=0.)
        k=.005/1.005
        self.assertAlmostEqual(r['fee_fraction'],k)
        self.assertAlmostEqual(r['expected_gain'],.0025-1.0075*k)
        self.assertFalse(r['trade'])

    def test_wealth_scale_does_not_change_fraction_decision(self):
        a=self.case(wealth=1.,cost_rate=.001);b=self.case(wealth=10000.,cost_rate=.001)
        self.assertEqual(a['trade'],b['trade'])
        self.assertAlmostEqual(a['expected_gain'],b['expected_gain'])
        self.assertAlmostEqual(a['candidate_trade']['fee']*10000,b['candidate_trade']['fee'])

    def test_identical_current_target_is_no_trade_not_positive_ulp_gain(self):
        r=self.case(current=[.75,.25],cost_rate=.001,penalty=0.)
        self.assertFalse(r['trade']);self.assertEqual(r['expected_gain'],0.)

    def test_cash_opportunity_return_is_observable_rf(self):
        r=self.case(current=[0.,0.],target=[1.,0.],mu=[.001,0.],rf=.02,penalty=0.)
        self.assertFalse(r['trade']);self.assertAlmostEqual(r['expected_gain'],-.019)

    def test_comparison_uses_post_cost_dollar_changes(self):
        r=self.case(cost_rate=.001,penalty=.1)
        k=r['fee_fraction'];expected=.1*.02*(abs((1-k)*.75-.5)+abs((1-k)*.25-.5))
        self.assertAlmostEqual(r['risk_margin'],expected)

    def test_return_forecast_is_not_silently_clipped(self):
        r=self.case(mu=[-2.,0.],penalty=0.)
        self.assertAlmostEqual(r['expected_gain'],-.5)

    def test_invalid_domains_fail_closed(self):
        cases=[{'mu':[math.nan,0.]},{'mu':[1.]},{'halfwidth':[-.1,.1]},
               {'halfwidth':[.1,math.inf]},{'penalty':-.1},{'penalty':True},
               {'rf':-1.01},{'rf':math.nan},{'wealth':0.},{'wealth':True},
               {'current':[-.1,1.1]},{'target':[.75,.2500000001]},
               {'cost_rate':1.},{'cost_rate':True},{'mu':[[.01,0.]]}]
        for change in cases:
            with self.subTest(change=change),self.assertRaises(ValueError):self.case(**change)

    def test_finite_numpy_numeric_vectors_are_supported(self):
        r=self.case(mu=np.array([.01,0.]),halfwidth=np.array([.02,.02]))
        self.assertTrue(r['trade'])

if __name__=='__main__':unittest.main()
