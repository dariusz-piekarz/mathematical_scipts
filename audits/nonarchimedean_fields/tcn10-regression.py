"""Finite exact Laurent polynomial tests for valuation, truncation and Frobenius."""
from itertools import product
def add(a,b,p):
    return {i:z for i in a.keys()|b.keys() if (z:=(a.get(i,0)+b.get(i,0))%p)}
def mul(a,b,p):
    c={}
    for i,x in a.items():
        for j,y in b.items():c[i+j]=(c.get(i+j,0)+x*y)%p
    return {i:x for i,x in c.items() if x}
def power(a,n,p):
    out={0:1}
    for _ in range(n):out=mul(out,a,p)
    return out
def v(a):return min(a) if a else float('inf')
count=0
for p in (2,3,5):
    pol=[{i-2:x for i,x in enumerate(z) if x} for z in product(range(p),repeat=4)]
    for a in pol:
        assert power(a,p,p)=={p*i:x for i,x in a.items()}
        count+=1
        groups=[{i-r:x for i,x in a.items() if i%p==r} for r in range(p)]
        out={}
        for r,g in enumerate(groups):
            assert all(i%p==0 for i in g)
            out=add(out,{i+r:x for i,x in g.items()},p)
            count+=1
        assert out==a;count+=1
    for a,b in product(pol[:90],repeat=2):
        c=mul(a,b,p);s=add(a,b,p)
        if a and b:assert v(c)==v(a)+v(b);count+=1
        assert v(s)>=min(v(a),v(b));count+=1
        for n in range(1,5):
            # For nonnegative exponents, coefficients below n depend only on such inputs.
            aa={i+2:x for i,x in a.items()};bb={i+2:x for i,x in b.items()}
            cut=lambda f:{i:x for i,x in f.items() if i<n}
            assert cut(mul(aa,bb,p))==cut(mul(cut(aa),cut(bb),p));count+=1
print(count,'exact checks passed')
