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
    def test_open_bad_set_radius_and_doubling(self):
        # For a witnessing interval intersecting B(z,s), radius above s:
        # B(w,t) lies in B(z,3t), and the latter in B(w,5t).
        for s,t,w in product((.1,.2,.4),(.15,.3,.5),(-.6,-.3,0,.3,.6)):
            if t>s and abs(w)<s+t:
                self.assertLessEqual(abs(w)+t,3*t+1e-12)
                self.assertLessEqual(abs(w)+3*t,5*t+1e-12)
    def test_nested_energy(self):
        for p,k,j in product((1.1,1.5,2,4),range(1,12),range(0,12)):
            if j>k:continue
            h=sum(2**i for i in range(1,j+1))/k
            upper=2**p/k**p*sum(2**(i*p) for i in range(1,j+1))
            self.assertLessEqual(h**p,upper+1e-9)
    def test_gap_length_and_recursion(self):
        # With delta=1/16 and L=4C, the length budget is never exhausted.
        for C,i,Delta in product((1,2,10),range(1,10),(0,.001,.02,.0625)):
            L=4*C; gaps=Delta*2**(-i)
            self.assertLessEqual(C+L*gaps,L)
            self.assertLessEqual(L*gaps,L/16)
        # Iterate a normalized inequality upward in scale; ratio of successive
        # arguments is >= 4B and the coefficient <1/4.
        B,theta,K,L=2.,.2,12.,4.
        for tau in (1e-16,1e-8,1e-4,.1,1,2):
            n=0;s=tau
            while s<1:s*=4*B;n+=1
            bound=sum(K*theta**j for j in range(n))+theta**n*L
            self.assertLessEqual(bound,K/(1-theta)+L+1e-12)
    def test_layer_cake_constant(self):
        for q,H,m in product((1.1,1.5,2,3),(.25,1,4),(.5,1,2)):
            t0=(H/m)**(1/q)
            value=m*t0+H*t0**(1-q)/(q-1)
            self.assertAlmostEqual(value,q/(q-1)*m*(H/m)**(1/q))
if __name__=='__main__':unittest.main()
