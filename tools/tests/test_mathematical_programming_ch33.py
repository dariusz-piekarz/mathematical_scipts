"""Exact McCormick geometry, spatial certificates and truncated moments."""
from fractions import Fraction as F
import itertools, unittest

class GlobalOptimization(unittest.TestCase):
    def test_mccormick_weights(self):
        for i,j in itertools.product(range(11),repeat=2):
            u,v=F(i,10),F(j,10)
            lo=max(0,u+v-1);hi=min(u,v)
            self.assertLessEqual(lo,u*v)
            self.assertLessEqual(u*v,hi)
            self.assertLessEqual(hi-lo,F(1,2))
            for w in (lo,hi,(lo+hi)/2,u*v):
                weights=(1-u-v+w,u-w,v-w,w)
                self.assertGreaterEqual(min(weights),0)
                self.assertEqual(sum(weights),1)
                self.assertEqual(weights[1]+weights[3],u)
                self.assertEqual(weights[2]+weights[3],v)

    def test_mccormick_affine_general(self):
        for a,b,c,d in ((-2,3,-4,1),(1,2,3,7),(-6,-1,2,5)):
            for u,v in itertools.product((F(0),F(1,3),F(1)),repeat=2):
                x=a+(b-a)*u;y=c+(d-c)*v;z=x*y
                self.assertGreaterEqual(z,max(a*y+c*x-a*c,b*y+d*x-b*d))
                self.assertLessEqual(z,min(b*y+c*x-b*c,a*y+d*x-a*d))

    def test_mccormick_intersection_gap(self):
        x=y=F(1,2)
        self.assertEqual(x*y,F(1,4))
        self.assertLessEqual(max(0,x+y-1),0)
        self.assertLessEqual(0,min(x,y))

    def test_lipschitz_branch_bound(self):
        f=lambda x:(x-F(3,10))**2
        K=F(2)
        def record(a,b):
            c=(a+b)/2;r=(b-a)/2
            return (f(c)-K*r,a,b,f(c))
        for eps in (F(1,4),F(1,16),F(1,100)):
            leaves=[record(F(0),F(1))];U=leaves[0][3]
            count=0
            while U-min(t[0] for t in leaves)>eps:
                parent=min(leaves);leaves.remove(parent)
                L,a,b,val=parent
                self.assertGreater(K*(b-a)/2,eps)
                c=(a+b)/2;children=[record(a,c),record(c,b)]
                U=min(U,*(t[3] for t in children));leaves.extend(children)
                count+=1;self.assertLess(count,2048)
            self.assertLessEqual(U,eps)
            self.assertLessEqual(min(t[0] for t in leaves),0)

    def test_interval_inclusion(self):
        for a,b,c,d in itertools.product(range(-3,4),repeat=4):
            if a>b or c>d:continue
            vals=[a*c,a*d,b*c,b*d]
            for x,y in itertools.product((F(a),F(a+b,2),F(b)),(F(c),F(c+d,2),F(d))):
                self.assertLessEqual(min(vals),x*y)
                self.assertLessEqual(x*y,max(vals))

    def test_sos_gram_and_dirac_moments(self):
        # sigma=(x^2-1)^2, Q=aa^T, a=(-1,0,1).
        a=(-1,0,1)
        for x in (F(-2),F(-1),F(0),F(1,2),F(1),F(2)):
            v=(1,x,x*x)
            gram=sum(v[i]*a[i]*a[j]*v[j] for i,j in itertools.product(range(3),repeat=2))
            self.assertEqual(gram,(x*x-1)**2)
            y=[x**j for j in range(5)]
            self.assertEqual(y[4]-2*y[2]+y[0],gram)
            for coef in ((1,0,0),(1,2,-1),(-1,0,1)):
                form=sum(coef[i]*coef[j]*y[i+j] for i,j in itertools.product(range(3),repeat=2))
                self.assertGreaterEqual(form,0)
            for b in ((1,2),(-2,1)):
                local=sum(b[i]*b[j]*(4*y[i+j]-y[i+j+2]) for i,j in itertools.product(range(2),repeat=2))
                self.assertGreaterEqual(local,0)

if __name__=="__main__":
    unittest.main()
