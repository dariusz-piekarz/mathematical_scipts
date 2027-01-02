"""Finite exact checks supplementary to the analytical proofs in RC-32."""
from fractions import Fraction as Q
import sympy as s
import math
n=0
# General rank-one algebra: h, h', D, c, with D'=c h^2, D''=2 c h h'.
h,hp,D,c=s.symbols('h hp D c', nonzero=True)
Dp=c*h**2
Dpp=2*c*h*hp
q=-2*Dpp/D+2*Dp**2/D**2
v=h/D
vdd_k2v=-(2*hp*Dp+h*Dpp)/D**2+2*h*Dp**2/D**3
assert s.simplify(vdd_k2v-q*v)==0;n+=1
I,hj=s.symbols('I hj')
wj=hj-c*h*I/D
derivative=c*(2*I*h*hj/D-I**2*Dp/D**2)
assert s.simplify(wj**2-hj**2+derivative)==0;n+=1
a=s.symbols('a')
assert s.simplify(s.diff(a/(1+c*a),a)-(1+c*a)**-2)==0;n+=1
# Marchenko single exponential: w relative center, w'=-2 kappa w.
w,kappa,k=s.symbols('w kappa k', positive=True)
Kdiag=-2*kappa*w/(1+w)
q=-2*s.diff(Kdiag,w)*(-2*kappa*w)
assert s.simplify(q+8*kappa**2*w/(1+w)**2)==0;n+=1
T=(1-w)/(1+w)
b=(kappa*T-s.I*k)/(kappa-s.I*k)
dx=lambda f:s.diff(f,w)*(-2*kappa*w)
assert s.simplify(dx(dx(b))+2*s.I*k*dx(b)-q*b)==0;n+=1
assert s.simplify(b.subs(w,0)-1)==0;n+=1
assert s.simplify(s.limit(b,w,s.oo)-(k-s.I*kappa)/(k+s.I*kappa))==0;n+=1
assert s.simplify(dx(T)-kappa*(1-T**2))==0;n+=1
assert s.simplify(kappa**2*T**2-kappa*dx(T)-kappa**2-q)==0;n+=1
assert s.simplify(kappa**2*T**2+kappa*dx(T)-kappa**2)==0;n+=1
# Finite-rank Cauchy Gram matrices at x=0 with sqrt(c_j) integer.
# Verify solve and trace/derivative using exact rational matrices.
for size in range(1,6):
    for shift in range(1,5):
        ks=[shift+2*i for i in range(size)]
        for mult in range(1,6):
            b=s.Matrix([mult*(i+1) for i in range(size)])
            G=s.Matrix(size,size,lambda i,j:b[i]*b[j]/s.Integer(ks[i]+ks[j]))
            M=s.eye(size)+G
            assert all(M[:j,:j].det()>0 for j in range(1,size+1));n+=size
            v=M.inv()*b
            assert M*v==b;n+=size
            dM=-b*b.T
            direct=sum(M.cofactor(i,j)*dM[i,j] for i in range(size) for j in range(size))/M.det()
            assert s.simplify(direct+(b.T*v)[0])==0;n+=1
# Trace formula at varying rational weights.
for kap in range(1,8):
    for a in range(1,13):
        for d in range(1,8):
            w=Q(a,d)
            K=-2*kap*w/(1+w)
            q0=-8*kap**2*w/(1+w)**2
            assert q0==4*kap*K+2*K*K;n+=1
            assert q0<0;n+=1
# Visual samples separately checked, not counted as exact proofs.
for x0 in (-1.25,1.25):
    vals=[-2/math.cosh(i/20-x0)**2 for i in range(-80,81)]
    assert min(vals)==-2 and max(vals)<0
    assert vals.index(min(vals))==int(80+20*x0)
print(n,'exact assertions PASS; 2 visual profiles independently checked')
