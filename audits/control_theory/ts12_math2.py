"""TS-12: niezależne sprawdzenia algebraiczne i numeryczne (seed 20261224)."""
from collections import Counter
import math
import numpy as np
import sympy as sp

rng=np.random.default_rng(20261224)
counts=Counter()
def check(name, cond):
    if not bool(cond):
        raise AssertionError(name)
    counts[name]+=1

s=sp.Symbol("s")
# Wyznacznik zamkniętej pętli z bezpośrednio ułożonych skalarnych realizacji.
for _ in range(120):
    a,b,c,d,e,f,h,j=map(int,rng.integers(-5,6,size=8))
    if 1+d*j==0:
        continue
    P=d+c*b/(s-a)
    Q=j+h*f/(s-e)
    # u_P=-h*x_Q-j*u_Q, u_Q=c*x_P+d*u_P.
    m=sp.Integer(1+d*j)
    A=sp.Matrix([[a-b*j*c/m,-b*h/m],[f*c/m,e-f*d*h/m]])
    p=sp.cancel((s-a)*(s-e)*(1+P*Q)/m)
    check("closed loop determinant",sp.expand(p-A.charpoly(s).as_expr())==0)
    check("monic characteristic",sp.Poly(p,s).LC()==1)
# Bode and sinusoidal response: direct solution of scalar ODE and discrete recurrence.
for _ in range(240):
    a=float(rng.uniform(.25,5)); w=float(rng.uniform(.01,10)); t=float(rng.uniform(1,10))
    p=1/(a+1j*w)
    direct=(np.exp(1j*w*t)-np.exp(-a*t))/(a+1j*w)
    check("harmonic continuous",abs(direct-np.exp(1j*w*t)*p+np.exp(-a*t)*p)<1e-12)
    check("Bode amplitude",abs(20*np.log10(abs(1+1j*w/a))-10*np.log10(1+(w/a)**2))<1e-12)
    check("Bode phase",abs(np.angle(1+1j*w/a)-np.arctan(w/a))<1e-12)
    check("reflection of zero",abs(abs(1+1j*w/a)-abs(1-1j*w/a))<1e-12)
    ar=float(rng.uniform(-.95,.95)); th=float(rng.uniform(-np.pi,np.pi)); k=int(rng.integers(1,100))
    x=0j
    for z in range(k):
        x=ar*x+np.exp(1j*th*z)
    G=1/(np.exp(1j*th)-ar)
    check("harmonic discrete",abs(x-G*(np.exp(1j*th*k)-ar**k))<1e-11)
# Rezonans: bezpośrednia gęsta próbka wraz z punktem krytycznym.
for xi in np.linspace(.08,.99,120):
    r0=math.sqrt(max(0.,1-2*xi**2))
    r=np.r_[np.linspace(0,4,8193),r0]
    mod=1/np.abs(1-r*r+2j*xi*r)
    exact=1/(2*xi*math.sqrt(1-xi**2)) if xi<1/math.sqrt(2) else 1
    check("resonance maximum",abs(mod.max()-exact)<1e-10)
    check("resonance location",abs(r[np.argmax(mod)]-r0)<1e-10)
# Indeks mierzony sumą inkrementów argumentu przy jawnej orientacji.
# Każdy test porównuje wynik z niezależnym pierwiastkowaniem
# jawnych wielomianów licznika funkcji powrotu i mianownika.
def index(values):
    closed=np.r_[values,values[0]]
    delta=np.angle(closed[1:]/closed[:-1])
    check("winding resolved mesh",np.max(abs(delta))<np.pi/2)
    winding=delta.sum()/(2*np.pi)
    check("winding integer",abs(winding-round(winding))<1e-9)
    return round(winding)
def random_poly(n, kind):
    if kind=="continuous":
        r=rng.choice([-4.,-2.,-.8,.6,1.4,3.],size=n)
    else:
        r=rng.choice([-2.,-1.6,-.6,.2,.7,1.4,2.1],size=n)
    if n>=2 and rng.random()<.5:
        if kind=="continuous":
            real=float(rng.choice([-3.,-1.,.8,2.])); imag=float(rng.uniform(.25,2.))
        else:
            rho=float(rng.choice([.35,.65,1.4,1.9])); ang=float(rng.uniform(.2,2.8))
            real=rho*math.cos(ang); imag=rho*math.sin(ang)
        r=r.astype(complex); r[:2]=[complex(real,imag),complex(real,-imag)]
    return np.poly(r).real
for kind in ("continuous","discrete"):
    accepted=0
    while accepted<150:
        n=int(rng.integers(1,5)); m=int(rng.integers(0,n+1))
        a=random_poly(n,kind); b=float(rng.choice([-.8,-.4,.4,.8,1.3,2.7]))*random_poly(m,kind)
        f=np.polyadd(a,b)
        if abs(f[0])<1e-8: continue
        pa=np.roots(a); zz=np.roots(f)
        if kind=="continuous":
            if np.min(abs(np.real(zz)))<.08: continue
            R=2+2*max(np.max(abs(pa)),np.max(abs(zz)))
            contour=np.r_[1j*np.linspace(R,-R,16385),R*np.exp(1j*np.linspace(-np.pi/2,np.pi/2,8193))[1:]]
            expected=np.count_nonzero(np.real(zz)>0)-np.count_nonzero(np.real(pa)>0)
        else:
            if np.min(abs(abs(zz)-1))<.08: continue
            contour=np.exp(-1j*np.linspace(0,2*np.pi,16385))
            expected=np.count_nonzero(abs(zz)>1)-np.count_nonzero(abs(pa)>1)
        vals=np.polyval(f,contour)/np.polyval(a,contour)
        # Zera i bieguny wspólnych czynników znoszą się w różnicy.
        check("Nyquist "+kind,index(vals)==expected)
        accepted+=1
# Wycięcia dla bieguna na granicy: L=k/s, sprawdzenie pełnej krzywej.
for k in np.geomspace(.1,10,50):
    R=16+k; eps=.01*min(1,k)
    gamma=np.r_[1j*np.linspace(R,eps,4097),
                eps*np.exp(1j*np.linspace(np.pi/2,-np.pi/2,4097))[1:],
                1j*np.linspace(-eps,-R,4097)[1:],
                R*np.exp(1j*np.linspace(-np.pi/2,np.pi/2,4097))[1:]]
    check("Nyquist indentation",index(1+k/gamma)==0)
    check("indent image RHP",np.min(np.real(k/gamma))> -1e-9)
# Trzeci stopień: pierwiastki wielomianu i dokładne przekroczenie.
for k in np.linspace(.1,16,160):
    if abs(k-8)<1e-12: continue
    z=np.roots([1,3,3,1+k])
    check("cubic actual roots",(np.max(z.real)<0)==(k<8))
    check("gain crossover",abs(abs(k/(1+1j*np.sqrt(3))**3)-k/8)<1e-12)
    if 1<k<8:
        w=math.sqrt(k**(2/3)-1)
        check("unity crossing",abs(abs(k/(1+1j*w)**3)-1)<1e-12)
        check("phase margin",math.pi-3*math.atan(w)>0)
# Wewnętrzny niestabilny czynnik skrócony, dyskretna granica.
check("hidden unstable factor",sp.expand((s-1)*(s+2)+(s-1)-(s-1)*(s+3))==0)
for k in np.linspace(.05,4,80):
    if min(abs(k-1),abs(k-3))<1e-12: continue
    check("discrete first order",(abs(2-k)<1)==(1<k<3))
for name, count in sorted(counts.items()):
    print(f"{name}: {count}")
print("PASS",sum(counts.values()),"individual assertions")
