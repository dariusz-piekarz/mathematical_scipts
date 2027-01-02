"""Finite witness checks for varying curvature and collapse estimates."""
import math
from itertools import product
import unittest

class MetricGeometryCh21(unittest.TestCase):
    def test_model_interpolation_flat_limit(self):
        for k,L,t,theta in product((-.001,.001,-.00001,.00001),(0.5,1.2),(0.25,.5,.75),(.4,1.1)):
            a=0.8
            rho=math.sqrt(abs(k))
            sc=math.sin if k>0 else math.sinh
            cc=math.cos if k>0 else math.cosh
            inv=math.acos if k>0 else math.acosh
            cb=cc(rho*a)*cc(rho*L)+(1 if k>0 else -1)*sc(rho*a)*sc(rho*L)*math.cos(theta)
            b=inv(cb)/rho
            A=sc(rho*(1-t)*L)/sc(rho*L)
            B=sc(rho*t*L)/sc(rho*L)
            h=inv(A*cc(rho*a)+B*cc(rho*b))/rho
            flat=(1-t)*a*a+t*b*b-t*(1-t)*L*L
            self.assertLess(abs(h*h-flat),10*abs(k))
    def test_product_projection(self):
        for a,b in product((0,.1,1,10),(0,.1,1,4)):
            self.assertLessEqual(math.hypot(a,b)-a,b)
            self.assertLessEqual(max(a,b)-a,b)
    def test_screw_quotient(self):
        for u,v,t,s,eps in product((-2,-.5,1,3),(-1,.7,2),(-.7,0,1.3),(-.3,1),(.1,.3,1)):
            a=min(abs(u-v),abs(u+v))
            K=math.ceil(abs(t-s)/eps)+4
            d=min(math.hypot(u-(-1)**k*v,t-s-k*eps) for k in range(-K,K+1))
            self.assertGreaterEqual(d,a-1e-12)
            self.assertLessEqual(d,a+eps+1e-12)

if __name__=='__main__':unittest.main()
