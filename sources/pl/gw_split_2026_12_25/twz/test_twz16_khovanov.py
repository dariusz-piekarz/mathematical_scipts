"""Exact checks for mirror duality and the marked-circle quotient."""
from pathlib import Path
import sys
from itertools import product
from collections import Counter
sys.path.insert(0,str(Path(__file__).resolve().parents[4]/"tools/tests"))
from test_graph_and_knot_gw61 import circles, model, homology, matrix

def check(word,strands):
    basis,d=model(word,strands=strands)
    mirror,dm=model(tuple(-a for a in word),strands=strands)
    states={bits:circles(word,bits,strands) for bits in product((0,1), repeat=len(word))}
    def opposite(x):
        bits,labels=x
        return tuple(1-b for b in bits),tuple(1-a for a in labels)
    def sign(x):
        return (-1)**sum(h*b for h,b in enumerate(x[0]))
    def marked(x):
        bits,labels=x
        k=next(k for k,c in enumerate(states[bits]) if 0 in c)
        return labels[k]
    def change(x):
        bits,labels=x
        k=next(k for k,c in enumerate(states[bits]) if 0 in c)
        return bits,labels[:k]+(1,)+labels[k+1:]
    for (i,j),xs in basis.items():
        assert {opposite(x) for x in xs}==set(mirror[-i,-j])
        for x in xs:
            ox=opposite(x)
            for y,c in d[x].items():
                assert sign(x)*c==sign(y)*dm[opposite(y)][ox]
            if marked(x):
                assert all(marked(y) for y,c in d[x].items() if c)
            else:
                quotient=Counter({change(y):c for y,c in d[x].items() if not marked(y) and c})
                reduced=Counter({y:c for y,c in d[change(x)].items() if c})
                assert quotient==reduced
    # Compare cohomology ranks after reflection in three characteristics.
    if len(word)<=4:
        for p in (0,2,3):
            assert {(-i,-j):v for (i,j),v in homology(basis,d,p).items()}==homology(mirror,dm,p)
    return sum(map(len,basis.values()))

if __name__=="__main__":
    total=0; count=0
    for n in range(6):
        for word in product((1,-1),repeat=n):
            total+=check(word,2); count+=1
    for n in range(4):
        for word in product((1,-1,2,-2),repeat=n):
            total+=check(word,3); count+=1
    b,d=model((-1,-1,-1))
    assert homology(b,d)=={(0,-1):1,(0,-3):1,(-2,-5):1,(-3,-9):1}
    (a,b,c),(e,f,g),(h,i,j)=matrix(b,d,-3,-7)
    assert abs(a*(f*j-g*i)-b*(e*j-g*h)+c*(e*i-f*h))==2
    print(f"TWZ16 {count} signed braid cubes, {total} basis vectors, integral mirror and quotient checks PASS")
