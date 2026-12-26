"""Finite models for GW05 vertex/edge covers, maximal and maximum matchings."""
from itertools import combinations
from pathlib import Path
import runpy

def main():
    graphs=covers=maximal=zero=0
    for n in range(6):
        E=list(combinations(range(n),2));allv=set(range(n))
        for mask in range(1<<len(E)):
            edges=[e for i,e in enumerate(E) if mask>>i&1]
            graphs+=1;matchings=[];edge_cover_min=None
            for i in range(1<<len(edges)):
                F=[e for j,e in enumerate(edges) if i>>j&1]
                endpoints=[v for e in F for v in e]
                if len(set(endpoints))==len(endpoints):matchings.append(F)
                if set(endpoints)==allv:
                    edge_cover_min=len(F) if edge_cover_min is None else min(edge_cover_min,len(F))
            nu=max(map(len,matchings))
            tau=n;alpha=0
            for k in range(n+1):
                for b in combinations(range(n),k):
                    S=set(b)
                    if all(u in S or v in S for u,v in edges):tau=min(tau,k)
                    if all(not (u in S and v in S) for u,v in edges):alpha=max(alpha,k)
            assert tau+alpha==n and nu<=tau
            if edge_cover_min is not None:
                assert nu+edge_cover_min==n;covers+=1
                M=next(M for M in matchings if len(M)==nu)
                covered={v for e in M for v in e};extra={next(e for e in edges if v in e) for v in allv-covered}
                assert len(set(M)|extra)==edge_cover_min
            else:
                assert any(all(v not in e for e in edges) for v in range(n));zero+=1
            for M in matchings:
                C={v for e in M for v in e}
                if all(u in C or v in C for u,v in edges):
                    assert nu<=tau<=2*len(M)
                    maximal+=1
    print('PASS graphs / edge covers / maximal matchings / no edge cover',graphs,covers,maximal,zero)
    f=runpy.run_path(str(Path(__file__).with_name('test_graph_and_knot_foundations.py')))
    print('PASS Hall/Hamilton',f['test_chapter05_hall_hamilton']())
    print('PASS constructions',f['test_chapter05_constructions']())
if __name__=='__main__':main()
