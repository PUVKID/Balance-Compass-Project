import unittest
import numpy as np
from bandlab.portfolio import simulate_band

class ComparisonPolicyModes(unittest.TestCase):
    def test_periodic_orders_ignore_band_gain_and_buyhold_keeps_quantity(self):
        args=(np.array([[0.,0.],[1.,0.],[0.,0.]]),np.zeros(3),np.full((3,2),.5),
              np.zeros((3,2)),np.ones((3,2)),np.zeros(3))
        periodic=simulate_band(*args,cost_rate=0.,every=1,mode='periodic')
        hold=simulate_band(*args,cost_rate=0.,every=1,mode='buy_hold')
        self.assertEqual(periodic['decisions'][2]['after_trade_risky'],[.75,.75])
        self.assertEqual(hold['decisions'][2]['after_trade_risky'],[1.,.5])
        self.assertEqual(sum(x['kind']=='rebalance' for x in periodic['trades']),2)
        self.assertEqual(sum(x['kind']=='rebalance' for x in hold['trades']),0)
    def test_undeclared_mode_is_rejected(self):
        with self.assertRaises(ValueError):simulate_band(np.zeros((1,1)),np.zeros(1),np.ones((1,1)),np.zeros((1,1)),np.ones((1,1)),np.zeros(1),mode='invented')

if __name__=='__main__':unittest.main()
