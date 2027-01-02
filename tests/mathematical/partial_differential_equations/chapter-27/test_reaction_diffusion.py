"""Finite regressions of reaction-diffusion formulas, not proof substitutes."""
import math
import unittest

class ReactionDiffusionChecks(unittest.TestCase):
    def test_wave_characteristic(self):
        for D,r,c in ((1,1,2),(1,1,3),(2,3,6)):
            k=(c-math.sqrt(c*c-4*D*r))/(2*D)
            self.assertAlmostEqual(D*k*k-c*k+r,0)
    def test_explicit_kpp_wave(self):
        for z in (-3,-1,0,1,3):
            w=math.exp(z/math.sqrt(6));U=(1+w)**-2
            d=-2*w/math.sqrt(6)/(1+w)**3
            dd=-w/(3*(1+w)**3)+w*w/(1+w)**4
            self.assertAlmostEqual(dd+5/math.sqrt(6)*d+U*(1-U),0)
    def test_moving_bump_speed(self):
        D,r,d=1,1,3
        c1=1.5;r0=.8;L=20
        self.assertLess(c1*c1/(4*D)+D*d*math.pi**2/(4*L*L),r0)
        self.assertLess(r0,r)
    def test_bistable_profile(self):
        D,r=2,3
        for a in (.1,.5,.9):
            k=math.sqrt(r/(2*D));c=math.sqrt(D*r/2)*(1-2*a)
            for U in (.1,.4,.7,.95):
                du=-k*U*(1-U);ddu=k*k*U*(1-U)*(1-2*U)
                self.assertAlmostEqual(D*ddu+c*du+r*U*(1-U)*(U-a),0)
    def test_tanh_front(self):
        D=2.
        for x in (-2,0,.2,3):
            V=math.tanh(x/math.sqrt(2*D))
            self.assertAlmostEqual(-V*(1-V*V)+V-V**3,0)
    def test_turing_polynomial(self):
        for mu in (.1,.2,.3,.5,.6):
            determinant=(1-mu)*(-3-10*mu)+4
            self.assertAlmostEqual(determinant,10*mu**2-7*mu+1)
        self.assertLess(10*.3**2-7*.3+1,0)
    def test_schnakenberg(self):
        u,v=1,.9
        self.assertAlmostEqual(.1-u+u*u*v,0)
        self.assertAlmostEqual(.9-u*u*v,0)
        a,b,c,d=-1+2*u*v,u*u,-2*u*v,-u*u
        self.assertAlmostEqual(a+d,-.2)
        self.assertAlmostEqual(a*d-b*c,1)
        self.assertAlmostEqual(10*a+d,7)
    def test_spectral_gap(self):
        D,L=2,4
        self.assertGreater(D*(2*math.pi/L)**2,1)

if __name__=='__main__': unittest.main()
