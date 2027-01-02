"""Preservation of GW-42 remainder and small exact Hoeffding graph checks."""
from pathlib import Path
import collections as C
import itertools as I
from fractions import Fraction as Q
import math
import re
p=Path('sources/pl/gw_split_2026_12_25')
s=(p/'migration_parts/GW-42-GRF-18-grafy-losowe.tex').read_text()
n=(p/'grf/18-grafy-losowe-progi-i-przejscia-fazowe.tex').read_text()
n=n.replace('Z nierówności Czebyszewa otrzymujemy zbieżność\nwedług prawdopodobieństwa do granicy średniej.','Nierówność Czebyszewa i granica wartości oczekiwanej\ndają zbieżność według prawdopodobieństwa.').replace('Niech $c\\geq0$. Wtedy $q(c)$ jest\nnajmniejszym rozwiązaniem równania','Dla $c\\geq0$ prawdopodobieństwo $q(c)$ jest najmniejszym\nrozwiązaniem równania')
for env in ['proof','przyklad','tikzpicture','definicja','twierdzenie','stwierdzenie','lemat','wniosek']:
    def find(v):
        return re.findall(r'\\begin\{'+env+r'\}.*?\\end\{'+env+r'\}',v,re.S)
    assert C.Counter(find(s))<=C.Counter(find(n)),env
    print(env,len(find(s)),len(find(n)))
def labels(v):
    return re.findall(r'\\label\{([^}]+)\}',v)
assert set(labels(s))<=set(labels(n))
assert 'ch:advancedlimits' in labels(next(Path('chapters/pl/probability_volume_i').glob('11-*.tex')).read_text())
alltext='\n'.join(q.read_text() for q in (p/'grf').glob('*.tex'))
ls=labels(alltext);assert len(ls)==len(set(ls))
for ref in re.findall(r'\\(?:ref|eqref)\{([^}]+)\}',alltext):assert ref in ls,ref
# Exact graph enumeration through five vertices, rational p.
cases=0
for k in range(2,6):
    ps=list(I.combinations(range(k),2));N=len(ps)
    stats=[]
    for mask in range(1<<N):
        ds=[0]*k
        for i,(u,v) in enumerate(ps):
            if mask>>i&1:ds[u]+=1;ds[v]+=1
        stats.append((mask.bit_count(),tuple(ds)))
    for pp in [Q(0),Q(1,4),Q(1,2),Q(3,4),Q(1)]:
        prob=[pp**m*(1-pp)**(N-m) for m in range(N+1)]
        for t in (Q(1,2),Q(1),Q(2),Q(3),Q(4)):
            eprob=sum(prob[m] for m,ds in stats if abs(m-N*pp)>=t)
            dprob=sum(prob[m] for m,ds in stats if max(abs(d-(k-1)*pp) for d in ds)>=t)
            assert float(eprob)<=2*math.exp(-2*float(t*t)/N)+1e-14
            assert float(dprob)<=2*k*math.exp(-2*float(t*t)/(k-1))+1e-14
            cases+=2
assert 2000*math.exp(-12800/999)<0.006
print(cases,'exact probability bounds PASS;',len(ls),'staged labels')
