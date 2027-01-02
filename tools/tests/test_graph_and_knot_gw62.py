#!/usr/bin/env python3
"""Finite checks for GW62: grid gradings, rectangles, weighted square and examples."""
from itertools import permutations
from collections import Counter, defaultdict

def I(P,Q): return sum(x<u and y<v for x,y in P for u,v in Q)
def J2(P,Q): return I(P,Q)+I(Q,P)
def M(s,z):
    n=len(s); P=[(2*x,2*y) for y,x in enumerate(s)]; Z=[(2*x+1,2*y+1) for y,x in enumerate(z)]
    return I(P,P)-J2(P,Z)+I(Z,Z)+1
def grades(s,O,X):
    m=M(s,O); a2=m-M(s,X)-len(s)+1
    assert a2%2==0
    return m,a2//2

def rects(s):
    n=len(s)
    for y in range(n):
        for v in range(n):
            if y==v: continue
            x,u=s[y],s[v]
            h=(v-y)%n; w=(u-x)%n
            pts=[(i,j) for j,i in enumerate(s) if (0<(i-x)%n<w and 0<(j-y)%n<h)]
            if pts: continue
            cells=frozenset(((x+i)%n,(y+j)%n) for i in range(w) for j in range(h))
            t=list(s);t[y],t[v]=t[v],t[y]
            yield tuple(t),cells

def rank(cols):
    piv={}
    for c in cols:
        while c:
            i=c.bit_length()-1
            if i in piv:c^=piv[i]
            else:piv[i]=c;break
    return len(piv)

def calc(O,X):
    n=len(O)
    marksO={(x,y) for y,x in enumerate(O)};marksX={(x,y) for y,x in enumerate(X)}
    states=list(permutations(range(n))); gs={s:grades(s,O,X) for s in states}; idx={s:i for i,s in enumerate(states)}
    d={}
    for s in states:
        v=0
        for t,R in rects(s):
            m,a=gs[s]; mt,at=gs[t]
            assert m-mt==1-2*len(R&marksO),(s,t,R,m,mt)
            assert a-at==len(R&marksX)-len(R&marksO)
            if R&(marksO|marksX): continue
            v^=1<<idx[t]
        d[s]=v
    for s,v in d.items():
        w=0
        while v:
            bit=v&-v; v^=bit;w^=d[states[bit.bit_length()-1]]
        assert w==0
    groups=defaultdict(list)
    for s,g in gs.items(): groups[g].append(s)
    ranks={g:rank([d[s] for s in L]) for g,L in groups.items()}
    hom={g:len(L)-ranks[g]-ranks.get((g[0]+1,g[1]),0) for g,L in groups.items()}
    hom={g:c for g,c in hom.items() if c}
    # from high Alexander levels remove tilde W factors
    hat=Counter(hom)
    h={}
    while any(hat.values()):
        m,a=max((k for k,v in hat.items() if v),key=lambda p:(p[1],p[0]))
        b=hat[m,a]
        assert b>0
        h[m,a]=b
        from math import comb
        for j in range(n):hat[m-j,a-j]-=b*comb(n-1,j)
        assert all(v>=0 for v in hat.values())
    return Counter(gs.values()),ranks,hom,h

def shift_state(s,dx,dy):
    n=len(s); t=[None]*n
    for y,x in enumerate(s):t[(y+dy)%n]=(x+dx)%n
    return tuple(t)

def toggle(out,key):
    if key in out: out.remove(key)
    else: out.add(key)

def compose(first,second,s):
    out=set()
    for t,mon1 in first[s]:
        for u,mon2 in second[t]:
            toggle(out,(u,tuple(a+b for a,b in zip(mon1,mon2))))
    return out

def weighted(O,X,check_homotopy=False):
    n=len(O)
    Oset={(x,y) for y,x in enumerate(O)}
    Xset={(x,y) for y,x in enumerate(X)}
    states=list(permutations(range(n)))
    d=defaultdict(set)
    H={z:defaultdict(set) for z in Xset}
    count=0
    for s in states:
        # Absolute gradings are unchanged by cyclic cuts.
        g=grades(s,O,X)
        for dx,dy in [(1,0),(0,1),(n-1,n-1)]:
            assert grades(shift_state(s,dx,dy),shift_state(O,dx,dy),shift_state(X,dx,dy))==g
        for t,R in rects(s):
            m,a=g; mt,at=grades(t,O,X)
            os=R&Oset; xs=R&Xset
            assert m-mt==1-2*len(os)
            assert a-at==len(xs)-len(os)
            mon=tuple(int((O[i],i) in os) for i in range(n))
            if not xs:toggle(d[s],(t,mon))
            elif len(xs)==1 and check_homotopy:toggle(H[next(iter(xs))][s],(t,mon))
        count+=1
    for s in states:
        assert not compose(d,d,s), (O,X,s,"weighted d^2")
        if check_homotopy:
            for z,h in H.items():
                col,row=z
                # Variables indexed by row, one O on row and one on column.
                j=O.index(col); i=row
                ei=tuple(int(k==i) for k in range(n)); ej=tuple(int(k==j) for k in range(n))
                expected={(s,ei),(s,ej)} if i!=j else set()
                actual=compose(d,h,s)^compose(h,d,s)
                assert actual==expected,(O,X,s,z,actual,expected)
        count+=1
    return count

def knot(O,X):
    n=len(O);r=0;seen=set()
    while r not in seen:
        seen.add(r);r=O.index(X[r])
    return len(seen)==n and r==0

def run():
    nchecks=0
    # Exhaust n=2,3; deterministic spread at n=4 and five knot diagrams at n=5.
    for n in (2,3,4,5):
        ps=list(permutations(range(n)))
        cases=[]
        for O in (ps if n<4 else ps[::max(1,len(ps)//5)]):
            for X in ps:
                if all(a!=b for a,b in zip(O,X)) and knot(O,X):
                    cases.append((O,X))
        if n>=4:
            limit=24 if n==4 else 8
            cases=cases[::max(1,len(cases)//limit)][:limit]
        for O,X in cases:
            nchecks+=weighted(O,X,check_homotopy=n<=4)
    examples=[
        ((0,1),(1,0),{(0,0):1}),
        ((0,1,2),(1,2,0),{(0,0):1}),
        ((0,1,2,3,4),(2,3,4,0,1),{(2,1):1,(1,0):1,(0,-1):1})
    ]
    expected_ranks=[
        {},
        {(0,-1):1},
        {(-2,-3):5,(-1,-3):4,(-1,-2):10,(0,-3):1,(0,-2):6,(0,-1):5,(1,-1):4,(2,-1):1}
    ]
    for (O,X,expected),er in zip(examples,expected_ranks):
        c,r,hom,hat=calc(O,X)
        assert hat==expected
        assert {k:v for k,v in r.items() if v}==er
        assert sum(c.values())==len(list(permutations(range(len(O)))))
        assert sum(hom.values())==2**(len(O)-1)*sum(expected.values())
        euler=Counter()
        for (m,a),v in hat.items():euler[a]+=(-1 if m%2 else 1)*v
        assert dict(euler)==({0:1} if len(O)<5 else {1:1,0:-1,-1:1})
        nchecks+=weighted(O,X,check_homotopy=True)
    print(f"GW62: {nchecks} state-level groups PASS (weighted d^2, grading, cyclic cuts, homotopies, 2/3/5 grids)")
if __name__=="__main__":
    run()
