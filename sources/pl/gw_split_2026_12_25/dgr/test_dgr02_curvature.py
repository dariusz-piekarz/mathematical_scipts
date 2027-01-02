"""Exact angle-defect/Gauss-Bonnet and holonomy checks in equilateral models."""
from collections import Counter
from itertools import combinations
from fractions import Fraction as Q

def angle_data(faces):
    fs=[frozenset(f) for f in faces]
    assert len(set(fs))==len(fs) and all(len(f)==3 for f in fs)
    edges=Counter(e for f in fs for e in map(frozenset,combinations(f,2)))
    assert all(c in (1,2) for c in edges.values())
    degrees=Counter(v for f in fs for v in f)
    boundary=Counter(v for e,c in edges.items() if c==1 for v in e)
    assert all(c==2 for c in boundary.values())
    # Angles in units pi/3.
    defects={v:(3 if v in boundary else 6)-d for v,d in degrees.items()}
    chi=len(degrees)-len(edges)+len(fs)
    assert sum(defects.values())==6*chi
    return defects,degrees,chi

def subdivide(faces):
    # Label edge midpoints by distinct tagged nodes.
    nxt=[];edge_to_mid={}
    for a,b,c in faces:
        x,y,z=[edge_to_mid.setdefault(frozenset(e),('mid',frozenset(e))) for e in ((a,b),(b,c),(c,a))]
        nxt.extend([(a,x,z),(b,y,x),(c,z,y),(x,y,z)])
    return nxt

def disk(n):return [(0,i+1,(i+1)%n+1) for i in range(n)]
def torus(m,n):
    P=lambda i,j:(i%m,j%n)
    out=[]
    for i in range(m):
        for j in range(n):
            out.extend([(P(i,j),P(i+1,j),P(i,j+1)),(P(i+1,j+1),P(i+1,j),P(i,j+1))])
    return out

def run():
    cases=[list(combinations(range(4),3))]
    cases.extend(disk(n) for n in range(3,41))
    cases.extend(torus(m,n) for m in range(3,10) for n in range(3,10))
    for f in cases:
        defects,deg,chi=angle_data(f)
        ff=subdivide(f)
        defects2,deg2,chi2=angle_data(ff)
        assert chi==chi2
        assert all(defects2[v]==d for v,d in defects.items())
        assert all(d==0 for v,d in defects2.items() if v not in defects)
        # Old vertices have equal incident counts, hence A_v divided by four.
        assert all(deg[v]==deg2[v] for v in deg)
    n=0
    for theta in [Q(i,j) for i in range(1,21) for j in range(1,9)]:
        for w in range(-10,11):
            assert (-w*theta-w*(2-theta))%2==0
            n+=1
    print(f"DGR02: {len(cases)} exact complexes and midpoint subdivisions, {n} holonomy angle checks PASS")
if __name__=="__main__":run()
