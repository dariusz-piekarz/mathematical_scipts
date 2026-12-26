"""Independent numerical checks of the new interactive RRZ illustrations."""
import json,subprocess
from pathlib import Path
import numpy as np
from scipy.integrate import solve_ivp,simpson
from mpmath import mp
mp.dps=50
allr=json.loads(subprocess.check_output(["node",str(Path(__file__).with_name("test_rrz_new_visual_calculations.cjs"))],text=True));total=0;worst={}
def check(a,b,tol,k):
 global total
 e=np.max(np.abs(np.asarray(a)-np.asarray(b)));worst[k]=max(worst.get(k,0),e);assert e<=tol,(k,e,tol);total+=np.size(a)
for name,r in allr.items():
 print(name,r['configs'],'configurations')
 if 'res' in r:
  for q in r['res']:
   w,v,t=q['w'],q['v'],q['t'];ref=solve_ivp(lambda t,y:[y[1],np.cos(v*t)-w*w*y[0]],[0,20],[0,0],t_eval=t,rtol=1e-10,atol=1e-12).y[0]
   check(q['u'],ref,1e-7,'resonance')
 if 'floquet' in r:
  tr=r['floquet'];x=np.array(tr[0]['y']);ref=np.array(tr[1]['y']);check([x[0],x[-1]],[1,ref[-1]],1e-10,'floquet')
 if 'green' in r:
  for q in r['green']:
   a=q['r'];v=q['vals'];check(v,[0,-(a-.001)*(1-a),-a*(1-a),-a*(1-a-.001),0],1e-12,'green')
   check((v[3]-v[2])/.001-(v[2]-v[1])/.001,1,1e-10,'green jump')
 if 'sturm' in r:
  for q in r['sturm']:
   y=np.array(q['values']);t=np.linspace(0,2,1001);b,j=q['b'],q['j']
   check(simpson(y*y,x=t),1,1e-7,'sturm norm')
   k=(j if b==0 else j-1 if b==1 else j-.5)*np.pi/2
   f=np.cos if b==1 else np.sin
   ref=np.ones_like(t)/np.sqrt(2) if b==1 and j==1 else f(k*t)
   check(y,ref,1e-12,'sturm shape')
 if 'bratu' in r:
  for q in r['bratu']:
   assert len(q['roots'])==(2 if q['d']<0 else 1 if q['d']==0 else 0)
   for k in q['roots']:check(k/np.cosh(k),q['level'],1e-11,'Bratu boundary')
 if 'spiral' in r:
  for q in r['spiral']:
   t=np.array(q['t']);c=q['c'];r0=q['r'];ref=solve_ivp(lambda t,y:[-y[1]+c*(y@y)*y[0],y[0]+c*(y@y)*y[1]],[0,t[-1]],[r0,0],t_eval=t,rtol=1e-10,atol=1e-12)
   check(q['x'],ref.y[0],1e-6,'spiral x');check(q['y'],ref.y[1],1e-6,'spiral y')
 if 'damped' in r:
  for q in r['damped']:
   a,d=q['a'],q['d'];t=q['t'];ref=solve_ivp(lambda t,y:[y[1],-d*y[1]-np.sin(y[0])],[0,30],[a,0],t_eval=t,rtol=1e-11,atol=1e-12)
   check(q['X'],ref.y[0],1e-6,'pendulum angle');check(q['V'],ref.y[1],1e-6,'pendulum velocity')
   assert np.max(np.diff(q['E']))<1e-9,(a,d,np.max(np.diff(q['E'])))
 if 'center' in r:
  for q in r['center']:
   x,v=q['x'],q['v'];t=q['t'];ref=solve_ivp(lambda t,y:[-y[0]**3,-y[1]+y[0]**2-2*y[0]**4],[0,10],[x,x*x+v],t_eval=t,rtol=1e-11,atol=1e-12)
   check(q['values'],ref.y.T,1e-8,'center manifold')
 if 'sep' in r:
  for q in r['sep']:
   u=np.array(q['u']);t=np.array(q['t']);check(.5*u*u+1-np.cos(t),q['E'],1e-12,'pendulum energy')
 if 'adapt' in r:
  for q in r['adapt']:
   m=q['m'];h=mp.mpf(str(q['h']));p=1 if m==0 else 4
   R=lambda x:mp.fsum(x**j/mp.factorial(j) for j in range(p+1))
   whole,half=R(h),R(h/2)**2
   check(q['e'],[float(abs(half-whole)/(2**p-1)),float(abs(mp.exp(h)-half))],1e-14,'step estimator')
 if 'multi' in r:
  y=np.array(r['multi'][0]['y']);u=np.array(r['multi'][1]['y']);check(y[2:],(4*y[1:-1]-y[:-2])/3,1e-12,'BDF2 recurrence');check(np.diff(u,2),0,1e-12,'double root')
print('numeric comparisons',total,'max errors',worst,'configurations',sum(r['configs'] for r in allr.values()))
