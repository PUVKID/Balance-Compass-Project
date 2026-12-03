import math,unittest
from financelab.costs import rebalance,mark_to_market
class CostTests(unittest.TestCase):
 def test_buy_implicit_cost(self):
  r=rebalance(100.,[0.],[1.],.01)
  self.assertAlmostEqual(r['fee'],100/101,places=10)
  self.assertAlmostEqual(r['risky'][0],10000/101,places=10)
  self.assertAlmostEqual(r['cash'],0.)
 def test_sell_to_cash(self):
  r=rebalance(100.,[1.],[0.],.01)
  self.assertAlmostEqual(r['fee'],1.);self.assertAlmostEqual(r['cash'],99.)
 def test_no_trade_no_fee(self):
  r=rebalance(100.,[.2,.3],[.2,.3],.02)
  self.assertEqual(r['fee'],0.);self.assertAlmostEqual(r['cash'],50.)
 def test_zero_cost(self):
  r=rebalance(100.,[0.],[.5],0.)
  self.assertEqual(r['fee'],0.);self.assertEqual(r['risky'],[50.]);self.assertEqual(r['cash'],50.)
 def test_cash_identity(self):
  r=rebalance(100.,[.1,.4],[.5,.2],.03)
  self.assertAlmostEqual(sum(r['risky'])+r['cash']+r['fee'],100.,places=9)
  self.assertAlmostEqual(r['fee'],.03*sum(abs(x-y) for x,y in zip(r['risky'],[10.,40.])),places=9)
 def test_total_loss_not_below(self):
  r=mark_to_market([100.],0.,[-1.],.001);self.assertEqual(r['wealth'],0.)
  with self.assertRaises(ValueError):mark_to_market([100.],0.,[-1.01],0.)
 def test_cash_rf(self):
  r=mark_to_market([50.],50.,[.1],.01);self.assertAlmostEqual(r['wealth'],105.5)
 def test_domain(self):
  for c in [-.1,1.,float('nan')]:
   with self.assertRaises(ValueError):rebalance(100.,[0.],[1.],c)
  for wealth in [0.,-1.,math.inf]:
   with self.assertRaises(ValueError):rebalance(wealth,[0.],[1.],.01)
  for w in [[-1.],[1.1],[1+5e-13],[math.nan]]:
   with self.assertRaises(ValueError):rebalance(100.,[0.],w,.01)
 def test_dimension(self):
  with self.assertRaises(ValueError):rebalance(100.,[0.],[.5,.5],.01)
 def test_cost_near_one_preserves_positive_remainder(self):
  r=rebalance(100.,[1.],[0.],math.nextafter(1.,0.))
  self.assertLess(r['cost_fraction'],1.);self.assertGreater(r['wealth_after_cost'],0.)
if __name__=='__main__':unittest.main()
