"""Numerical cross-check of real Plotly input generation against scipy/mpmath."""
import json, subprocess
from pathlib import Path
import numpy as np
from scipy.special import gamma, hyp1f1
from mpmath import mp
mp.dps=65
r=json.loads(subprocess.check_output(["node", str(Path(__file__).with_name("test_ru_visual_calculations.cjs"))],text=True))
tot=0;worst={}
def check(a,b,tol,k):
 global tot
 err=np.max(np.abs(np.asarray(a)-np.asarray(b)));worst[k]=max(worst.get(k,0),err);assert err<=tol,(k,err,tol);tot+=np.size(a)
for name,v in r.items():
 print(name,v['configs'],'configurations')
 if 'gamma' in v:check(v['gamma'],gamma(np.linspace(.05,2,40)),1e-10,'gamma')
 if 'weights' in v:
  for a,z in zip([.05,.25,.5,.75,.95],v['weights']):
   k=np.arange(81);ref=gamma(k+1-a)/gamma(1-a)/gamma(k+1);check(z,ref,1e-12,'GL weights')
 if 'ml' in v:
  osc='oscillator' in name;aa=[1.05,1.3,1.5,1.8,2] if osc else [.5,.55,.75,1,1.25,1.75,2]
  for a,arr in zip(aa,v['ml']):
   zz=[0,.1,1,2.25*2**a,2.25*4**a] if osc else [0,.5,1,2,3]
   refs=[float(mp.fsum([(-mp.mpf(str(z)))**k/mp.gamma(mp.mpf(str(a))*k+1) for k in range(250)])) for z in zz]
   check(arr,refs,5e-8,'Mittag-Leffler')
 if 'gauss' in v:
  x=np.linspace(-4,4,31)
  for s,a in zip([.1,.15,.25,.5,.75,1.],v['gauss']):
   ref=2**(2*s)*gamma(s+.5)/np.sqrt(np.pi)*hyp1f1(s+.5,.5,-x*x);check(a,ref,1e-5,'fractional laplacian')
 if 'gl' in v:
  for a,arr in zip([.1,.25,.5,.75,.95],v['gl']):
   errs=[]
   for n,g in zip([8,32,128],arr):
    t=np.array(g['t']);check(g['exact'],2*t**(2-a)/gamma(3-a),1e-11,'GL exact');errs.append(g['err'])
   assert errs[0]>errs[1]>errs[2],(a,errs)
print('Numeric comparisons',tot,'max errors',worst,'configurations',sum(v['configs'] for v in r.values()))
