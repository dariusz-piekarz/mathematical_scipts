"""Preservation of Ramsey/moment material and exact finite LLL checks."""
from pathlib import Path
import collections as C
import itertools as I
from fractions import Fraction as Q
import re
p=Path('sources/pl/gw_split_2026_12_25')
n=(p/'grf/17-teoria-ramseya-i-metoda-probabilistyczna.tex').read_text()
r=(p/'migration_parts/GW-41-GRF-17-ramseya.tex').read_text()
s=next(Path('sources/pl/gw_split_2026_12_25/legacy/chapters/pl/graph_and_knot_theory').glob('42-*.tex')).read_text()
a=s.index(r'\section{Metoda pierwszego i drugiego momentu}')
b=s.index(r'\section{Trójkąty i próg ich pojawiania się}')
c=s.index(r'\section{Probabilistyczne oszacowanie liczb Ramseya}')
d=s.index(r'\section{Rozkład stopni w grafie rzadkim}')
assert (p/'migration_parts/GW-42-GRF-18-grafy-losowe.tex').read_text()==s[:a]+s[b:c]+s[d:]
old=r+s[a:b]+s[c:d]
for env in ['proof','przyklad','tikzpicture','definicja','twierdzenie','stwierdzenie','lemat','wniosek']:
    def find(v):
        return re.findall(r'\\begin\{'+env+r'\}.*?\\end\{'+env+r'\}',v,re.S)
    assert C.Counter(find(old))<=C.Counter(find(n)),env
    print(env,len(find(old)),len(find(n)))
def labels(v):
    return re.findall(r'\\label\{([^}]+)\}',v)
assert set(labels(old))<=set(labels(n))
alltext='\n'.join(q.read_text() for q in (p/'grf').glob('*.tex'))
ls=labels(alltext);assert len(ls)==len(set(ls))
for ref in re.findall(r'\\(?:ref|eqref)\{([^}]+)\}',alltext):assert ref in ls,ref

# Every family of 1–3 distinct four-element hyperedges of a six-element universe.
case=0;conditional=0
edges=list(I.combinations(range(6),4))
for N in range(1,4):
    for H in I.combinations(edges,N):
        H=tuple(set(F) for F in H)
        dmax=max(sum(bool(F&G) for G in H if G!=F) for F in H)
        x=Q(1,dmax+1) if dmax else Q(1,2)
        pp=Q(1,8)
        assert pp<=x*(1-x)**dmax
        bad=[]
        for bits in I.product((0,1),repeat=6):
            bad.append(sum(1<<j for j,F in enumerate(H) if len({bits[i] for i in F})==1))
        assert Q(sum(B==0 for B in bad),len(bad))>=(1-x)**N
        for i in range(N):
            for S in range(1<<N):
                if S>>i&1:continue
                sample=[B for B in bad if not B&S]
                assert sample
                assert Q(sum(bool(B>>i&1) for B in sample),len(sample))<=x
                conditional+=1
        case+=1
print(case,'hypergraph families;',conditional,'exact conditional bound checks PASS;',len(ls),'staged labels')
