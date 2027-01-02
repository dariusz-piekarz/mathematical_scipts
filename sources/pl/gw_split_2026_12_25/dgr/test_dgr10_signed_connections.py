"""Signed discrete Morse connections, including nonorientable surfaces."""
from random import Random
from itertools import combinations
from collections import defaultdict, Counter
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[4]/"tools/tests"))
from test_graph_and_knot_gw15 import simplices, codim1, chain
from test_graph_and_knot_gw56 import match_random, reduce, torus

def run():
    rng=Random(60130)
    sphere=simplices(list(combinations(range(4),3)))
    rp2=simplices([(0,1,2),(0,1,3),(0,2,4),(0,3,5),(0,4,5),
                  (1,2,5),(1,3,4),(1,4,5),(2,3,4),(2,3,5)])
    models=[sphere,simplices(torus(3)),rp2]
    count=0;twos=0
    for K in models:
        orig_dims,orig_D=chain(K)
        inc=defaultdict(list)
        for t in orig_dims[2]:
            for a in codim1(t):inc[a].append(t)
        assert all(len(ts)==2 for ts in inc.values())
        for _ in range(120):
            pairs=match_random(K,rng)
            dims,D=reduce(K,pairs)
            low={a:b for a,b in pairs if len(a)==1}
            high={b:a for a,b in pairs if len(a)==2}
            def down(x):
                seen=set()
                while x in low:
                    assert x not in seen;seen.add(x)
                    x,=set((v,) for v in low[x])-{x}
                return x
            def up(x):
                seen=set();sgn=1
                while x in high:
                    assert x not in seen;seen.add(x)
                    e=high[x];y,=set(inc[e])-{x}
                    sgn*=-orig_D[2][(e,y)]*orig_D[2][(e,x)]
                    x=y
                return x,sgn
            for a in dims[1]:
                d0=Counter();d0[down((a[1],))]+=1;d0[down((a[0],))]-=1
                d2=Counter()
                for tau in inc[a]:
                    t,s=up(tau);d2[t]+=orig_D[2][(a,tau)]*s
                for v in dims[0]:
                    assert D[1].get((v,a),0)==d0[v];count+=1
                for t in dims[2]:
                    assert D[2].get((a,t),0)==d2[t];count+=1
                    twos+=abs(d2[t])==2
    assert twos>0,twos
    print(f"DGR10: 360 signed surface matchings, {count} exact integral incidences, {twos} coefficients of absolute value 2 PASS")
if __name__=="__main__":run()
