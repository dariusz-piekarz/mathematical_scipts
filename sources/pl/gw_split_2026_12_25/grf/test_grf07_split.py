"""Preservation of GW-46 and finite checks of 1-factor constructions."""
from pathlib import Path
import collections as C
import itertools as I
import re
s=next(Path('sources/pl/gw_split_2026_12_25/legacy/chapters/pl/graph_and_knot_theory').glob('46-*.tex')).read_text()
p=Path('sources/pl/gw_split_2026_12_25')
n=(p/'grf/07-skojarzenia-ogolne-i-faktoryzacje.tex').read_text()
m=(p/'migration_parts/GW-46-AGRF-10-algorytmy-skojarzen.tex').read_text()
a=s.index(r'\section{Skojarzenia dwudzielne: algorytm Hopcrofta--Karpa}')
assert m==s[a:]
for env in ['proof','przyklad','tikzpicture','definicja','twierdzenie','stwierdzenie','lemat','wniosek']:
    def find(v):
        return re.findall(r'\\begin\{'+env+r'\}.*?\\end\{'+env+r'\}',v,re.S)
    assert C.Counter(find(s))<=C.Counter(find(n)+find(m)),env
    print(env,[len(find(x)) for x in [s,n,m]],'new',len(find(n)+find(m))-len(find(s)))
def labels(v):
    return re.findall(r'\\label\{([^}]+)\}',v)
assert set(labels(s))<=set(labels(n)+labels(m)) and len(labels(n)+labels(m))==len(set(labels(n)+labels(m)))
assert 'sec:gw-blossom-contraction' in m and 'sec:gw-blossom-contraction' not in n
# All regular bipartite graphs with equal part sizes up to four.
cases=0
for k in range(1,5):
    pairs=list(I.product(range(k),repeat=2))
    matchings=[set(enumerate(f)) for f in I.permutations(range(k))]
    for bits in range(1<<(k*k)):
        E={e for j,e in enumerate(pairs) if bits>>j&1}
        degrees=[sum(x==i for x,y in E) for i in range(k)]+[sum(y==i for x,y in E) for i in range(k)]
        if len(set(degrees))!=1:continue
        remainder=E.copy()
        for _ in range(degrees[0]):
            M=next(q for q in matchings if q<=remainder)
            remainder-=M
        assert not remainder
        cases+=1
print('bipartite regular graphs',cases)
# Complete even graphs; compare unordered pairs to the complete edge set.
for m0 in range(1,26):
    q=2*m0-1;inf=q
    seen=set()
    for a0 in range(q):
        M={tuple(sorted((inf,a0)))}|{tuple(sorted(((a0+i)%q,(a0-i)%q))) for i in range(1,m0)}
        assert len(M)==m0
        assert sorted(I.chain.from_iterable(M))==list(range(q+1))
        assert not seen&M
        seen|=M
    assert seen==set(I.combinations(range(q+1),2))
print('complete graphs 25; PASS')
alltext='\n'.join(q.read_text() for q in (p/'grf').glob('*.tex'))
ls=labels(alltext);assert len(ls)==len(set(ls))
for ref in re.findall(r'\\(?:ref|eqref)\{([^}]+)\}',alltext):assert ref in ls,ref
print('all staged GRF local refs valid',len(ls))
