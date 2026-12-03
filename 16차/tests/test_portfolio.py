import unittest
import numpy as np
from bandlab.portfolio import simulate_band

class SignalExecutionClocks(unittest.TestCase):
    def run_case(self,execution_return=0.,penalty=0.):
        r=np.zeros((4,2));r[1,0]=execution_return
        targets=np.array([[.5,.5],[.5,.5],[.6,.4],[.6,.4]])
        return simulate_band(r,np.zeros(4),targets,
            np.tile([.002*np.log(1.5),0.],(4,1)),np.full((4,2),.02),
            np.zeros(4),cost_rate=0.,every=1,penalty=penalty)

    def test_execution_day_return_cannot_change_already_fixed_gate(self):
        a=self.run_case();b=self.run_case(1.)
        ga=a['decisions'][2];gb=b['decisions'][2]
        self.assertTrue(ga['trade']);self.assertTrue(gb['trade'])
        self.assertEqual(ga['signal_weights'],gb['signal_weights'])
        self.assertEqual(ga['signal_origin_index'],0)
        self.assertAlmostEqual(gb['execution_weights'][0],2/3)
        self.assertAlmostEqual(gb['after_trade_risky'][0],1.5*.6)

    def test_skip_preserves_actual_dollars_until_price_mark(self):
        out=self.run_case(1.,penalty=1.)
        self.assertFalse(out['decisions'][2]['trade'])
        self.assertEqual(out['decisions'][2]['before_trade_risky'],out['decisions'][2]['after_trade_risky'])
        self.assertEqual(out['decisions'][2]['after_trade_risky'],[1.,.5])

    def test_signal_close_includes_previous_order_executed_at_that_close(self):
        out=simulate_band(np.zeros((3,2)),np.zeros(3),np.array([[.5,.5],[.9,.1],[.6,.4]]),
            np.array([[0.,0.],[.1,0.],[0.,.01]]),np.zeros((3,2)),np.zeros(3),cost_rate=0.,every=1,penalty=0.)
        self.assertTrue(out['decisions'][1]['trade'])
        self.assertEqual(out['decisions'][2]['signal_weights'],[.9,.1])
        self.assertTrue(out['decisions'][2]['trade'])
        self.assertAlmostEqual(out['decisions'][2]['expected_gain'],.003)

    def test_entry_and_liquidation_addback_uses_same_daily_denominator(self):
        out=simulate_band(np.zeros((1,1)),np.zeros(1),np.ones((1,1)),
            np.zeros((1,1)),np.ones((1,1))*.02,np.zeros(1),cost_rate=.01)
        self.assertAlmostEqual(out['gross_returns'][0],0.)
        self.assertAlmostEqual(out['wealth'][0],.99/1.01)
        self.assertEqual([x['kind'] for x in out['trades']],['entry','liquidation'])

    def test_bankruptcy_is_absorbing_and_control_is_fail_closed(self):
        out=simulate_band(np.array([[-1.],[.5]]),np.zeros(2),np.ones((2,1)),
            np.zeros((2,1)),np.ones((2,1))*.02,np.zeros(2),cost_rate=0.)
        np.testing.assert_equal(out['wealth'],[0.,0.])
        np.testing.assert_equal(out['net_returns'],[-1.,0.])
        with self.assertRaises(RuntimeError):
            simulate_band(np.zeros((1,1)),np.zeros(1),np.ones((1,1)),
                np.zeros((1,1)),np.ones((1,1)),np.zeros(1),control=lambda:False)

if __name__=='__main__':unittest.main()
