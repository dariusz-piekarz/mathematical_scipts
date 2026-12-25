"""Logarithmic reformulations and exponential-cone models."""
import math,itertools,unittest

class GeometricProgramming(unittest.TestCase):
    def test_log_transform(self):
        for x,y in itertools.product((.2,.5,1.,2.,5.),repeat=2):
            f=3*x**1.5*y**(-.5)+2*x**(-1)*y**2
            u,v=math.log(x),math.log(y)
            g=math.log(math.exp(math.log(3)+1.5*u-.5*v)+math.exp(math.log(2)-u+2*v))
            self.assertAlmostEqual(math.log(f),g)

    def test_gp_example(self):
        for i in range(1,101):
            x=i/20;y=1/x
            self.assertGreaterEqual(2*x+y,2*math.sqrt(2)-1e-14)
        x=1/math.sqrt(2);y=math.sqrt(2)
        self.assertAlmostEqual(x*y,1)
        self.assertAlmostEqual(2*x+y,2*math.sqrt(2))

    def test_logsumexp_hessian(self):
        p=[(-1.,2.),(2.,0.),(.5,.2)]
        for y in itertools.product((-2.,0.,1.5),repeat=2):
            e=[math.exp(sum(a*b for a,b in zip(row,y))) for row in p]
            w=[a/sum(e) for a in e]
            mean=[sum(a*row[i] for a,row in zip(w,p)) for i in range(2)]
            for h in itertools.product((-1.,0.,2.),repeat=2):
                cov=sum(a*sum((row[i]-mean[i])*h[i] for i in range(2))**2 for a,row in zip(w,p))
                direct=sum(a*sum(row[i]*h[i] for i in range(2))**2 for a,row in zip(w,p))-sum(mean[i]*h[i] for i in range(2))**2
                self.assertAlmostEqual(cov,direct)
                self.assertGreaterEqual(cov,0)

    def test_exp_cone_boundary_and_lse(self):
        for a in (-2.,-1.,0.):
            for j in (1,10,100):
                b=1/j;c=b*math.exp(a/b)
                self.assertLessEqual(c,b)
        z=(-2.,1.,3.);t=math.log(sum(math.exp(a) for a in z))
        u=[math.exp(a-t) for a in z]
        self.assertAlmostEqual(sum(u),1)
        self.assertGreater(sum(math.exp(a-(t-.1)) for a in z),1)

    def test_relative_entropy(self):
        for u,v in itertools.product((.1,.5,1.,2.),repeat=2):
            t=u*math.log(u/v)
            self.assertAlmostEqual(u*math.exp(-t/u),v)
            self.assertGreater(u*math.exp(-(t-.1)/u),v)
        a=.5*math.log(9/8)
        for i in range(50,101):
            p=i/100
            val=p*math.log(3*p)+(1-p)*math.log(3*(1-p)/2) if p<1 else math.log(3)
            self.assertGreaterEqual(val,a-1e-14)

    def test_entropy_variational(self):
        z=(-1.,2.,.5);L=math.log(sum(math.exp(a) for a in z))
        q=[math.exp(a-L) for a in z]
        def value(p):return sum(a*b-a*math.log(a) if a>0 else 0 for a,b in zip(p,z))
        self.assertAlmostEqual(value(q),L)
        for i in range(11):
            for j in range(11-i):
                p=[i/10,j/10,(10-i-j)/10]
                self.assertLessEqual(value(p),L+1e-14)

if __name__=='__main__':
    unittest.main()
