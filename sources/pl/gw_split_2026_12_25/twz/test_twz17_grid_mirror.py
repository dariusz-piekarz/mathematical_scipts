"""Exact check of reflected grid gradings, rectangular chains and HFK ranks."""
from pathlib import Path
import sys
from itertools import permutations
sys.path.insert(0,str(Path(__file__).resolve().parents[4]/"tools/tests"))
from test_graph_and_knot_gw62 import grades, rects, calc, knot

def check(O,X):
    n=len(O)
    o,x=O[::-1],X[::-1]
    om={(v,r) for r,v in enumerate(O)}
    xm={(v,r) for r,v in enumerate(X)}
    rm={(v,n-1-r) for v,r in om|xm}
    def reflect(s):
        return tuple(s[(-r)%n] for r in range(n))
    count=0
    for s in permutations(range(n)):
        z=reflect(s)
        a,b=grades(s,O,X)
        c,d=grades(z,o,x)
        assert a+c==b+d==1-n
        for t,R in rects(s):
            Rstar=frozenset((v,n-1-r) for v,r in R)
            assert (z,Rstar) in set(rects(reflect(t)))
            assert bool(R&(om|xm))==bool(Rstar&rm)
            count+=1
    _,_,_,h=calc(O,X)
    _,_,_,hr=calc(o,x)
    assert {(-m,-a):v for (m,a),v in h.items()}==hr
    return count

if __name__=="__main__":
    total=0; cases=0
    for n in (2,3,4,5):
        ps=list(permutations(range(n)))
        valid=[(O,X) for O in (ps if n<4 else ps[::max(1,len(ps)//5)])
               for X in ps if all(a!=b for a,b in zip(O,X)) and knot(O,X)]
        if n>=4: valid=valid[::max(1,len(valid)//12)][:12]
        for O,X in valid:
            total+=check(O,X); cases+=1
    print(f"TWZ17 {cases} grid diagrams, {total} reflected rectangles, gradings and HFK ranks PASS")
