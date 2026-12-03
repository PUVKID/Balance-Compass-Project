import unittest
import numpy as np
from financelab.portfolio import simulate,current_weights

class PortfolioTests(unittest.TestCase):
    def test_drift_weights_rounding_does_not_create_leverage(self):
        import math
        holdings=[0.577352145256762,0.7045718362149235,0.045824383655662215]
        wealth=math.fsum(holdings)
        self.assertGreater(math.fsum(h/wealth for h in holdings),1.)
        weights=current_weights(holdings,0.,wealth)
        self.assertLessEqual(math.fsum(weights),1.)
        for h,w in zip(holdings,weights):self.assertAlmostEqual(h/wealth,w,places=15)
    def test_entry_and_terminal_fees(self):
        out=simulate(np.array([[0.]]),np.array([0.]),np.array([[1.]]),.01,5)
        self.assertAlmostEqual(out['wealth'][-1],.99/1.01)
        self.assertAlmostEqual(out['net_returns'][0],.99/1.01-1)

    def test_drift_not_daily_target_reset(self):
        out=simulate(np.array([[1.,0.],[0.,1.]]),np.zeros(2),np.full((2,2),.5),0.,5)
        self.assertAlmostEqual(out['wealth'][-1],2.)
        np.testing.assert_allclose(out['net_returns'],[.5,1/3])

    def test_cash_earns_matching_rf(self):
        out=simulate(np.zeros((2,1)),np.array([.1,.2]),np.zeros((2,1)),0.,5)
        self.assertAlmostEqual(out['wealth'][-1],1.32)

    def test_bankruptcy_absorbs_without_dropping_dates(self):
        out=simulate(np.array([[-1.],[.2],[.3]]),np.zeros(3),np.ones((3,1)),0.,1)
        np.testing.assert_array_equal(out['net_returns'],[-1.,0.,0.])
        np.testing.assert_array_equal(out['wealth'],[0.,0.,0.])

if __name__=='__main__': unittest.main()
