"""Exact quasi-Newton and CG identities; numerical Chebyshev bounds."""
from fractions import Fraction as F
import itertools, math, unittest

def dot(a,b):return sum(x*y for x,y in zip(a,b))
def add(a,b):return [x+y for x,y in zip(a,b)]
def scale(a,c):return [c*x for x in a]
def mv(A,x):return [dot(r,x) for r in A]
def tr(A):return [list(c) for c in zip(*A)]
def mm(A,B):return [[dot(a,b) for b in tr(B)] for a in A]
def outer(a,b):return [[x*y for y in b] for x in a]
def ma(A,B):return [add(a,b) for a,b in zip(A,B)]
def ms(A,c):return [scale(a,c) for a in A]
def eye(n):return [[F(i==j) for j in range(n)] for i in range(n)]
def inverse2(A):
    a,b=A[0];c,d=A[1];det=a*d-b*c
    return [[d/det,-b/det],[-c/det,a/det]]
def bfgs(B,s,y):
    bs=mv(B,s)
    return ma(ma(B,ms(outer(bs,bs),-1/dot(s,bs))),ms(outer(y,y),1/dot(s,y)))
def inv_bfgs(H,s,y):
    rho=1/dot(s,y);V=ma(eye(len(s)),ms(outer(s,y),-rho))
    return ma(mm(mm(V,H),tr(V)),ms(outer(s,s),rho))

def cg(A,b,x):
    r=add(b,scale(mv(A,x),-1));p=r;steps=[]
    for _ in range(len(x)):
        if not any(r):break
        alpha=dot(r,r)/dot(p,mv(A,p));xn=add(x,scale(p,alpha));rn=add(r,scale(mv(A,p),-alpha))
        steps.append((x,p,r,alpha,xn,rn))
        if not any(rn):return xn,steps
        p=add(rn,scale(p,dot(rn,rn)/dot(r,r)));x,r=xn,rn
    return x,steps

class QuasiNewtonCG(unittest.TestCase):
    def test_bfgs_secant_and_inverse_exact(self):
        B=[[F(3),F(1)],[F(1),F(2)]];H=inverse2(B)
        for a,b,c,d in itertools.product(range(-3,4),repeat=4):
            s=[F(a),F(b)];y=[F(c),F(d)]
            if dot(s,y)<=0:continue
            bn=bfgs(B,s,y);hn=inv_bfgs(H,s,y)
            self.assertEqual(mv(bn,s),y)
            self.assertEqual(mv(hn,y),s)
            self.assertEqual(mm(bn,hn),eye(2))
            self.assertGreater(bn[0][0],0)
            self.assertGreater(bn[0][0]*bn[1][1]-bn[0][1]**2,0)

    def test_lbfgs_two_loop(self):
        pairs=[([F(1),F(1)],[F(3),F(1)]),([F(-1),F(2)],[F(-3),F(4)]),([F(3),F(-2)],[F(2),F(-1)])]
        gamma=F(3,5);H=ms(eye(2),gamma)
        for s,y in pairs:H=inv_bfgs(H,s,y)
        for a,b in itertools.product(range(-3,4),repeat=2):
            g=[F(a),F(b)];q=g;aa=[]
            for s,y in reversed(pairs):
                alpha=dot(s,q)/dot(s,y);aa.insert(0,alpha);q=add(q,scale(y,-alpha))
            z=scale(q,gamma)
            for (s,y),alpha in zip(pairs,aa):
                beta=dot(y,z)/dot(s,y);z=add(z,scale(s,alpha-beta))
            self.assertEqual(z,mv(H,g))

    def test_dfp_and_sr1(self):
        H=eye(2);s=[F(1),F(0)];y=[F(1,2),F(1)]
        h=bfgs(H,y,s)
        self.assertEqual(mv(h,y),s)
        self.assertGreater(h[0][0]*h[1][1]-h[0][1]**2,0)
        u=add(y,scale(s,-1))
        B=ma(eye(2),ms(outer(u,u),1/dot(u,s)))
        self.assertEqual(mv(B,s),y)
        self.assertLess(dot(u,mv(B,u)),0)

    def test_cg_finite_termination_and_orthogonality(self):
        for a,b in itertools.product(range(-4,5),repeat=2):
            A=[[F(3),F(1),F(0)],[F(1),F(4),F(1)],[F(0),F(1),F(2)]]
            rhs=[F(a),F(b),F(2)];x=[F(0),F(1),F(-1)]
            out,steps=cg(A,rhs,x)
            self.assertEqual(mv(A,out),rhs)
            for i,(_,p,r,_,_,rn) in enumerate(steps):
                for _,prev,rold,*_ in steps[:i]:
                    self.assertEqual(dot(p,mv(A,prev)),0)
                    self.assertEqual(dot(r,rold),0)
                    self.assertEqual(dot(rn,prev),0)

    def test_cg_two_steps_exact(self):
        A=[[F(1),F(0)],[F(0),F(4)]]
        out,steps=cg(A,[F(0),F(0)],[F(1),F(1,4)])
        self.assertEqual(steps[0][3],F(2,5));self.assertEqual(steps[1][3],F(5,8))
        self.assertEqual(steps[1][1],[F(-24,25),F(6,25)])
        self.assertEqual(out,[F(0),F(0)])

    def test_chebyshev_bound(self):
        for vals in ((1,2,4,9),(1,5,7,100),(2,3,5,9)):
            n=len(vals);A=[[F(vals[i] if i==j else 0) for j in range(n)] for i in range(n)]
            x=[F(i+1) for i in range(n)];e0=math.sqrt(float(dot(x,mv(A,x))))
            q=(math.sqrt(max(vals)/min(vals))-1)/(math.sqrt(max(vals)/min(vals))+1)
            _,steps=cg(A,[F(0)]*n,x)
            for k,(_,_,_,_,xn,_) in enumerate(steps,1):
                self.assertLessEqual(math.sqrt(float(dot(xn,mv(A,xn)))),2*q**k*e0+1e-12)

    def test_preconditioned_cg_equivalence(self):
        # C=diag(4,9), so C^(1/2)=diag(2,3) is exact.
        A=[[F(8),F(2)],[F(2),F(18)]]
        Croot=[[F(2),F(0)],[F(0),F(3)]]
        Cinvroot=inverse2(Croot);Cinv=mm(Cinvroot,Cinvroot)
        transformed=mm(mm(Cinvroot,A),Cinvroot)
        b=[F(1),F(3)];rhs=mv(Cinvroot,b);x=[F(1),F(-1)]
        out,steps=cg(transformed,rhs,mv(Croot,x))
        r=add(b,scale(mv(A,x),-1));z=mv(Cinv,r);p=z
        for _,pt,rt,alpha,un,rtn in steps:
            self.assertEqual(pt,mv(Croot,p));self.assertEqual(rt,mv(Cinvroot,r))
            self.assertEqual(alpha,dot(r,z)/dot(p,mv(A,p)))
            x=add(x,scale(p,alpha));rn=add(r,scale(mv(A,p),-alpha))
            self.assertEqual(un,mv(Croot,x));self.assertEqual(rtn,mv(Cinvroot,rn))
            zn=mv(Cinv,rn)
            if not any(rn):break
            p=add(zn,scale(p,dot(rn,zn)/dot(r,z)));r,z=rn,zn
        self.assertEqual(mv(Cinvroot,out),x)
        self.assertEqual(mv(A,x),b)

    def test_fr_descent_recursion(self):
        for c in (F(1,10),F(1,4),F(2,5)):
            lo=-1/(1-c);hi=-(1-2*c)/(1-c)
            for signs in itertools.product((-1,1),repeat=8):
                a=F(-1)
                for sign in signs:
                    a=-1+sign*c*abs(a)
                    self.assertGreaterEqual(a,lo);self.assertLessEqual(a,hi)

if __name__=="__main__":
    unittest.main()
