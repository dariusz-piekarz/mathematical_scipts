"""Exact Newton and trust-region checks, including the hard case."""
from fractions import Fraction as F
import itertools, math, unittest

class NewtonTrustRegion(unittest.TestCase):
    def test_local_quadratic_bound(self):
        for i in range(-12,13):
            x=F(i,144)
            for _ in range(3):
                g=x+x**3;h=1+3*x*x
                xp=x-g/h
                self.assertLessEqual(abs(xp),6*x*x)
                self.assertLessEqual(abs(xp),abs(x)/2)
                x=xp

    def test_local_full_step_armijo(self):
        f=lambda x:x*x/2+x**4/4
        c=F(1,4)
        for i in range(-20,21):
            x=F(i,120);g=x+x**3;s=-g/(1+3*x*x)
            self.assertLessEqual(f(x+s),f(x)+c*g*s)

    def test_damped_direction_backtracking(self):
        f=lambda x,y:(x*x+4*y*y)/2
        for a,b,u,v in itertools.product(range(-3,4),range(-3,4),(1,2,4),(1,2,4)):
            if not (a or b):continue
            x,y=F(a),F(b);gx,gy=x,4*y
            dx,dy=-gx/u,-gy/v
            gd=gx*dx+gy*dy
            self.assertLessEqual(gd,-(gx*gx+gy*gy)/4)
            t=F(1);c=F(1,4);beta=F(1,2)
            while f(x+t*dx,y+t*dy)>f(x,y)+c*t*gd:t*=beta
            self.assertGreaterEqual(t,F(3,16))
            self.assertLessEqual(f(x+t*dx,y+t*dy),f(x,y)-c*t*(gx*gx+gy*gy)/4)

    def test_certificates_exact(self):
        for b1,b2,lam in itertools.product(range(-3,4),range(-3,4),range(5)):
            if b1+lam<0 or b2+lam<0:continue
            sx,sy=F(3,5),F(4,5)
            gx,gy=-(b1+lam)*sx,-(b2+lam)*sy
            q=lambda x,y:gx*x+gy*y+(b1*x*x+b2*y*y)/2
            for i,j in itertools.product(range(-5,6),repeat=2):
                x,y=F(i,5),F(j,5)
                if x*x+y*y>1:continue
                gap=q(x,y)-q(sx,sy)
                rhs=((b1+lam)*(x-sx)**2+(b2+lam)*(y-sy)**2+lam*(1-x*x-y*y))/2
                self.assertEqual(gap,rhs)
                self.assertGreaterEqual(gap,0)

    def test_hard_case(self):
        q=lambda x,y:y+(-x*x+2*y*y)/2
        for sign in (-1,1):
            x=sign*2*math.sqrt(2)/3;y=-1/3
            self.assertAlmostEqual(x*x+y*y,1)
            self.assertAlmostEqual(q(x,y),-2/3)
        self.assertEqual(q(F(0),F(-1,2)),F(-1,4))
        for i,j in itertools.product(range(-30,31),repeat=2):
            x,y=F(i,30),F(j,30)
            if x*x+y*y<=1:self.assertGreaterEqual(q(x,y),F(-2,3))

    def test_cauchy_decrease_and_ratio(self):
        for g,b,delta in itertools.product(range(-4,5),range(-4,5),(F(1,64),F(1,8),F(1),F(2))):
            if g==0:continue
            t=delta/abs(g)
            if b>0:t=min(t,F(1,b))
            s=-t*g
            q=g*s+F(b,2)*s*s
            self.assertLessEqual(abs(s),delta)
            self.assertGreaterEqual(-q,F(abs(g),2)*min(delta,F(abs(g),4)))
            # f(x)=x^2/2, L=1 and |b|<=4
            rho=(-(g*s+s*s/2))/(-q)
            self.assertLessEqual(abs(1-rho),5*delta*delta/(abs(g)*min(delta,F(abs(g),4))))

    def test_trust_update(self):
        x=F(3);delta=F(4);eta=F(1,4)
        accepted=rejected=0
        for k in range(40):
            if x==0:break
            # Deliberately indefinite model with B=-1
            s=-delta if x>0 else delta
            q=x*s-s*s/2
            rho=(x*x-(x+s)**2)/2/(-q)
            if rho>=eta:
                self.assertLessEqual((x+s)**2,x*x)
                x+=s;delta=min(2*delta,F(4));accepted+=1
            else:
                delta/=2;rejected+=1
        self.assertGreater(accepted,0)
        self.assertGreater(rejected,0)
        self.assertLess(abs(x),F(1,100))

if __name__=="__main__":
    unittest.main()
