"""Finite regressions of inverse/control formulas; not proof substitutes."""
import math
import unittest

class InverseControl(unittest.TestCase):
    def test_tikhonov_noise(self):
        for a in (.1,1,3):
            for s in (.1,1,3):
                self.assertLessEqual(s/(s*s+a),1/(2*math.sqrt(a))+1e-12)
    def test_morozov_residual(self):
        for s in (.1,1,3):
            residual=[a/(s*s+a) for a in (.01,.1,1,10)]
            self.assertEqual(residual,sorted(residual))
    def test_landweber_filter(self):
        gamma=.5
        for t in (0,.01,.5,1,3):
            for j in (1,5,50):
                g=gamma*sum((1-gamma*t)**k for k in range(j))
                self.assertLessEqual(t*g*g,2*gamma*j+1e-12)
    def test_log_cutoff(self):
        for delta in (.1,.01,1e-6):
            T=2;M=1;L=math.log(M/delta)/(2*T)
            self.assertAlmostEqual(delta*math.exp(T*L),math.sqrt(M*delta))
    def test_gramian(self):
        for l in (.1,1,10):
            T=.5;w=-math.expm1(-2*l*T)/(2*l)
            self.assertGreater(w,0)
            self.assertLessEqual(math.exp(-2*l*T)/w,1/T)
    def test_coeff_identification(self):
        # a=2, C=1/2, L=1
        for x in (.1,.2,.7,.9):
            self.assertAlmostEqual((.5-x)/((.5-x)/2),2)
    def test_coeff_second_derivative(self):
        a=2; f=3; h=.5;k=.7
        z_h=-h*f/a**2;z_k=-k*f/a**2
        self.assertAlmostEqual(-(h*z_k+k*z_h)/a,2*h*k*f/a**3)
    def test_hum_scalar(self):
        S=.5;L=.25;y0=1
        C=abs(S/L);h=-S*y0/L
        self.assertAlmostEqual(L*h,-S*y0)
        self.assertAlmostEqual(abs(h),C*abs(y0))
    def test_spectral_interpolation(self):
        for N in (1,2,4,8):
            dx=.5/(4*N+2)
            for i in range(2*N):
                x=(2*i+.5)*dx;y=(2*(i+1)+.5)*dx
                self.assertGreaterEqual(abs(complex(math.cos(x),math.sin(x))-complex(math.cos(y),math.sin(y))),2*dx/math.pi)
    def test_telescoping(self):
        D,B=1.,9.
        ell=[2.**(-j-1) for j in range(6)]
        for j in range(1,len(ell)):
            self.assertLessEqual(D*ell[j]**-3-B*sum(l**-3 for l in ell[:j]),0)
if __name__=='__main__': unittest.main()
