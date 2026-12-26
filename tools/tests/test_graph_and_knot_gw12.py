"""Finite models for matroid Tutte, basis activities, characteristic and reliability."""
from itertools import product, permutations
from math import comb
from fractions import Fraction
from random import Random
from collections import Counter


def masks(n):
    return range(1<<n)


def rank_gf2(columns,A):
    piv={}
    for i,c in enumerate(columns):
        if not (A>>i&1):continue
        while c:
            j=c.bit_length()-1
            if j in piv:c^=piv[j]
            else:piv[j]=c;break
    return len(piv)


def rank_graph(n,edges,A):
    parent=list(range(n));r=0
    def find(x):
        while parent[x]!=x:x=parent[x]
        return x
    for i,(u,v) in enumerate(edges):
        if A>>i&1:
            a,b=find(u),find(v)
            if a!=b:parent[a]=b;r+=1
    return r


def coeff(rank,n):
    total=(1<<n)-1;R=rank[total];out=Counter()
    for A in masks(n):
        a,b=R-rank[A],A.bit_count()-rank[A]
        for x in range(a+1):
            for y in range(b+1):
                out[x,y]+=(-1)**(a-x+b-y)*comb(a,x)*comb(b,y)
    assert all(v>=0 for v in out.values())
    return +out


def activity(rank,n,order):
    R=rank[-1];bases=[A for A in masks(n) if A.bit_count()==R and rank[A]==R]
    out=Counter();pos={v:i for i,v in enumerate(order)}
    for B in bases:
        internal=external=0
        for e in range(n):
            if (B>>e)&1:
                if not any((not B>>f&1) and pos[f]<pos[e] and rank[(B^(1<<e))|(1<<f)]==R
                           for f in range(n)):
                    internal+=1
            else:
                if not any(B>>b&1 and pos[b]<pos[e] and rank[(B^(1<<b))|(1<<e)]==R
                           for b in range(n)):
                    external+=1
        out[internal,external]+=1
    return out


def evaluate(T,x,y):
    return sum(c*x**a*y**b for (a,b),c in T.items())


def subrank(n,rank,e,contraction):
    order=[j for j in range(n) if j!=e]
    raw=[sum(1<<order[i] for i in range(n-1) if A>>i&1) for A in masks(n-1)]
    return [rank[A|(1<<e)]-rank[1<<e] if contraction else rank[A] for A in raw]


def add(A,B):
    C=Counter(A);C.update(B);return C


def audit_matroids():
    r=Random(120711)
    ranklists=[]
    for n in range(0,8):
        for k in range(n+1):ranklists.append((n,[min(k,A.bit_count()) for A in masks(n)]))
    # Including Fano, parallel columns, zero columns, and full rank families.
    for _ in range(180):
        n=r.randrange(1,9);d=r.randrange(1,6)
        cols=[r.randrange(1<<d) for _ in range(n)]
        ranklists.append((n,[rank_gf2(cols,A) for A in masks(n)]))
    ranklists.append((7,[rank_gf2(list(range(1,8)),A) for A in masks(7)]))
    checked=orders=minor=duals=values=0
    for n,rank in ranklists:
        T=coeff(rank,n)
        for _ in range(3):
            order=list(range(n));r.shuffle(order)
            assert T==activity(rank,n,order);orders+=1
        R=rank[-1];E=(1<<n)-1
        dual=[A.bit_count()-R+rank[E^A] for A in masks(n)]
        Tstar=coeff(dual,n)
        assert Tstar==Counter({(b,a):v for (a,b),v in T.items()});duals+=1
        for q in (-2,0,1,2,4,6):
            char=sum((-1)**A.bit_count()*q**(R-rank[A]) for A in masks(n))
            assert char==(-1)**R*evaluate(T,1-q,0);values+=1
        for e in range(n):
            D=coeff(subrank(n,rank,e,False),n-1)
            C=coeff(subrank(n,rank,e,True),n-1)
            if rank[1<<e]==0:target=Counter({(a,b+1):v for (a,b),v in D.items()})
            elif rank[E^(1<<e)]==R-1:target=Counter({(a+1,b):v for (a,b),v in C.items()})
            else:target=add(D,C)
            assert T==target;minor+=1
        checked+=1
    print(f"matroids {checked}: activity {orders}, duality {duals}, deletion/contraction {minor}, characteristic {values}")


def audit_graphs():
    r=Random(120098);count=spin=reliability=flow=0
    for _ in range(160):
        n=r.randrange(1,6);m=r.randrange(0,8)
        edges=[(r.randrange(n),r.randrange(n)) for _ in range(m)]
        rank=[rank_graph(n,edges,A) for A in masks(m)]
        R=rank[-1];c=n-R;T=coeff(rank,m)
        for p in (Fraction(1,5),Fraction(1,2),Fraction(4,5)):
            brute=sum(p**A.bit_count()*(1-p)**(m-A.bit_count()) for A in masks(m) if rank[A]==R)
            assert brute==p**R*(1-p)**(m-R)*evaluate(T,1,1/(1-p))
            reliability+=1
        for q in (1,2,3):
            for v in (-1,1,2):
                direct=0
                for coloring in product(range(q),repeat=n):
                    term=1
                    for a,b in edges:term*=1+v*(coloring[a]==coloring[b])
                    direct+=term
                Z=sum(q**(n-rank[A])*v**A.bit_count() for A in masks(m))
                assert direct==Z==q**c*v**R*evaluate(T,Fraction(1)+Fraction(q,v),1+v)
                spin+=1
        for q in (2,3,4):
            dual_rank=[A.bit_count()-R+rank[((1<<m)-1)^A] for A in masks(m)]
            char=sum((-1)**A.bit_count()*q**(dual_rank[-1]-dual_rank[A]) for A in masks(m))
            brute=0
            for j in product(range(1,q),repeat=m):
                balance=[0]*n
                for (u,v),x in zip(edges,j):balance[u]-=x;balance[v]+=x
                if all(x%q==0 for x in balance):brute+=1
            assert char==brute;flow+=1
        count+=1
    print(f"graph models {count}, spin expansions {spin}, reliability {reliability}, independent dual characteristic flows {flow}")


if __name__=="__main__":
    audit_matroids()
    audit_graphs()
