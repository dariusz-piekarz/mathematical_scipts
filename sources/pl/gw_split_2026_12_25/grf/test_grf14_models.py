"""Preservation of model and obstruction results; separator transfer checks."""
from pathlib import Path
import collections as C
import itertools as I
import re
p=Path('sources/pl/gw_split_2026_12_25')
n=(p/'grf/14-minory-separatory-i-struktura-klas.tex').read_text()
m=(p/'migration_parts/GW-52-GRF-14-minory.tex').read_text()
s=next(Path('sources/pl/gw_split_2026_12_25/legacy/chapters/pl/graph_and_knot_theory').glob('10-*.tex')).read_text()
a=s.index(r'\begin{definicja}[Model minora]')
b=s.index(r'\begin{lemat}[Trzy lub cztery zaznaczone końce drzewa]',a)
model=s[a:b];assert model in n
for env in ['proof','przyklad','tikzpicture','definicja','twierdzenie','stwierdzenie','lemat','wniosek']:
    def find(v):
        return re.findall(r'\\begin\{'+env+r'\}.*?\\end\{'+env+r'\}',v,re.S)
    assert C.Counter(find(model)+find(m))<=C.Counter(find(n)),env
    print(env,len(find(model)+find(m)),len(find(n)))
def labels(v):
    return re.findall(r'\\label\{([^}]+)\}',v)
assert set(labels(model)+labels(m))<=set(labels(n))
assert 'lem:tg-kuratowski-model-minor' in labels(n)
alltext='\n'.join(q.read_text() for q in (p/'grf').glob('*.tex'))
ls=labels(alltext);assert len(ls)==len(set(ls))
for ref in re.findall(r'\\(?:ref|eqref)\{([^}]+)\}',alltext):assert ref in ls,ref
def components(V,E):
    todo=set(V);out=[]
    while todo:
        comp={todo.pop()}; old=None
        while old!=len(comp):
            old=len(comp)
            for x,y in E:
                if x in comp and y in todo:comp.add(y);todo.remove(y)
                if y in comp and x in todo:comp.add(x);todo.remove(x)
        out.append(comp)
    return out
cases=0;models=0
for k in range(1,5):
    pairs=list(I.combinations(range(k),2));V=set(range(k))
    # Canonical disjoint branch sets indexed by first occurrence, unused vertices -1.
    assignments=[]
    for a0 in I.product(range(-1,k),repeat=k):
        used=sorted(set(a0)-{-1})
        if used!=list(range(len(used))) or not used:continue
        if [a0.index(i) for i in used]!=sorted(a0.index(i) for i in used):continue
        assignments.append([{v for v in V if a0[v]==i} for i in used])
    for mask in range(1<<len(pairs)):
        E={q for i,q in enumerate(pairs) if mask>>i&1}
        for W in assignments:
            if any(len(components(B,{(u,v) for u,v in E if u in B and v in B}))!=1 for B in W):continue
            models+=1
            H=set(range(len(W)));F={(i,j) for i,j in I.combinations(H,2) if any((u in W[i] and v in W[j]) or (v in W[i] and u in W[j]) for u,v in E)}
            w={i:i+1 for i in H};wg={v:0 for v in V}
            for i,B in enumerate(W):wg[min(B)]=w[i]
            for t in range(1<<k):
                S={i for i in V if t>>i&1};X={i for i,B in enumerate(W) if B&S};assert len(X)<=len(S)
                GC=components(V-S,{(u,v) for u,v in E if u not in S and v not in S})
                HC=components(H-X,{(u,v) for u,v in F if u not in X and v not in X})
                bound=max((sum(wg[v] for v in D) for D in GC),default=0)
                for CC in HC:
                    union=set().union(*(W[i] for i in CC))
                    assert any(union<=D for D in GC)
                    assert sum(w[i] for i in CC)<=bound
                cases+=1
print(models,'minor models;',cases,'separator cases PASS;',len(ls),'staged labels')
