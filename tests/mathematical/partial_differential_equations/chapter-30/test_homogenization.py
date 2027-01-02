"""Finite regressions of cell and correction formulas, not substitutes for proofs."""
import math
import unittest

class Homogenization(unittest.TestCase):
    def test_harmonic_mean(self):
        a,b=1,4
        eff=1/(.5/a+.5/b)
        self.assertAlmostEqual(eff,1.6)
        self.assertAlmostEqual(.5*(a+b),2.5)
        self.assertAlmostEqual(.5*(eff/a-1)+.5*(eff/b-1),0)
    def test_corrector(self):
        eff=1.6
        for a in (1,4):
            self.assertAlmostEqual(a*(1+(eff/a-1)),eff)
    def test_dual_cell(self):
        for eta in (.1,1,3):
            val=.5*eta*eta+.5*eta*eta/4
            self.assertAlmostEqual(val,eta*eta/1.6)
    def test_1d_constant(self):
        for n in (1,2,4,10,100):
            num=sum(5*k/8+7/32 for k in range(n))/n**2
            self.assertAlmostEqual(num/(5/8),.5-3/(20*n))
    def test_skew_flux(self):
        # choose k=(1,2), F=(2,-1), so k.F=0; Fourier factors cancel.
        k=(1,2);F=(2,-1);q=sum(t*t for t in k)
        B=[[(k[i]*F[j]-k[j]*F[i])/q for j in range(2)] for i in range(2)]
        for i in range(2):
            self.assertAlmostEqual(sum(k[j]*B[j][i] for j in range(2)),F[i])
            for j in range(2):self.assertAlmostEqual(B[i][j],-B[j][i])
    def test_cell_mean_contraction(self):
        h=[1,2,4,8];m=sum(h)/4
        self.assertLessEqual(m*m,sum(x*x for x in h)/4)
    def test_mosco_lower(self):
        for v,h in ((1,1),(3,2),(-2,3)):
            a=1.6
            self.assertLessEqual(2*a*v*h-a*h*h,a*v*v)
    def test_unfold_isometry(self):
        # finite exact integration of piecewise constant cell samples
        for n in (2,3,7):
            z=[[i+j for j in range(3)] for i in range(n)]
            orig=sum(x*x for cell in z for x in cell)/(3*n)
            unfolded=sum(sum(x*x for x in cell)/3/n for cell in z)
            self.assertAlmostEqual(orig,unfolded)
if __name__=='__main__': unittest.main()
