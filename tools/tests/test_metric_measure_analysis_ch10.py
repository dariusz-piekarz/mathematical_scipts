"""Finite witness checks for Poincare constants and chain construction."""
import unittest
from itertools import product
class AMM10(unittest.TestCase):
    def test_jacobian_split(self):
        for n,t in product(range(1,7),(0,.1,.25,.5,.75,.9,1)):
            self.assertLessEqual(max(t,1-t)**(-n),2**n)
    def test_chain_time_error(self):
        steps=(.1,.2,.3,.1)
        nodes=[0]
        for s in steps: nodes.append(nodes[-1]+s)
        times=[i/100 for i in range(71)]
        f=lambda t:max(z for z in nodes if z<=t+1e-12)
        for a,b in product(times,repeat=2):
            self.assertLessEqual(abs(f(a)-f(b)),abs(a-b)+.6+1e-12)
    def test_snowflake_ball_growth(self):
        for a,r in product((.25,.5,.75),(1,3,7)):
            self.assertAlmostEqual(2*(2*r)**(1/a)/(2*r**(1/a)),2**(1/a))
if __name__=='__main__':unittest.main()
