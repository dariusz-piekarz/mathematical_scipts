"""Finite models for partial pairings of triangle sides."""
from random import Random
from itertools import product
from collections import defaultdict, Counter
from test_tgrf06_signed_rotations import compatible

class DSU:
    def __init__(self,n):self.parent=list(range(n))
    def root(self,x):
        while self.parent[x]!=x:
            x=self.parent[x]
        return x
    def merge(self,x,y):
        self.parent[self.root(x)]=self.root(y)

def check(n,pairs):
    """Side s goes from corner s%3 to corner (s%3+1)%3.
    flip=1 reverses induced side orientation."""
    v=DSU(3*n);dual=DSU(n);link=DSU(6*n)
    def corner(s,k):return 3*(s//3)+(s%3+k)%3
    used=set()
    for a,b,flip in pairs:
        assert a!=b and a not in used and b not in used
        used.update((a,b))
        dual.merge(a//3,b//3)
        for k in (0,1):
            v.merge(corner(a,k),corner(b,k^flip))
            link.merge(2*a+k,2*b+(k^flip))
    links=defaultdict(list)
    for t in range(n):
        for c in range(3):
            s1=3*t+c;s2=3*t+(c-1)%3
            links[v.root(3*t+c)].append((link.root(2*s1),link.root(2*s2+1)))
    for edges in links.values():
        degree=Counter(x for e in edges for x in e)
        assert set(degree.values()) <= {1,2}
        assert sum(d==1 for d in degree.values()) in (0,2)
        reached={next(iter(degree))}
        while True:
            new=reached|{y for a,b in edges for x,y in [(a,b),(b,a)] if x in reached}
            if new==reached:break
            reached=new
        assert reached==set(degree)
    free=set(range(3*n))-used
    bdry=DSU(3*n);bdeg=Counter()
    for s in free:
        a,b=[v.root(corner(s,k)) for k in (0,1)]
        bdeg[a]+=1;bdeg[b]+=1;bdry.merge(a,b)
    assert set(bdeg.values())<={2}
    assert set(bdeg)=={z for z,e in links.items()
                       if 1 in Counter(x for p in e for x in p).values()}
    components=defaultdict(list)
    for t in range(n):components[dual.root(t)].append(t)
    out=[]
    for ts in components.values():
        ts=set(ts);k=len(ts)
        verts={v.root(t*3+c) for t in ts for c in range(3)}
        pp=[(a,b,f) for a,b,f in pairs if a//3 in ts]
        assert all(b//3 in ts for a,b,f in pp)
        uu=[s for s in free if s//3 in ts]
        chi=len(verts)-len(pp)-len(uu)+k
        assert 3*k==2*len(pp)+len(uu)
        b=len({bdry.root(z) for z in verts if z in bdeg})
        idx={t:i for i,t in enumerate(sorted(ts))}
        edges=[(idx[a//3],idx[d//3]) for a,d,_ in pp]
        signs=[1 if f else -1 for _,_,f in pp]
        o=compatible(k,edges,signs)
        assert o==any(all(x[a]*x[d]==s for (a,d),s in zip(edges,signs))
                      for x in product([-1,1],repeat=k))
        h=2-b-chi
        assert (h>=0 and h%2==0) if o else h>=1
        out.append((chi,b,o))
    return sorted(out)

def test():
    examples=[
       (1,[],[(1,1,True)]),
       (2,[],[(1,1,True),(1,1,True)]),
       (2,[(0,3,0),(1,4,0),(2,5,0)],[(2,0,True)]),
       (2,[(2,3,1),(1,5,1),(0,4,1)],[(0,0,True)]),
       (2,[(2,3,1),(1,5,1),(0,4,0)],[(0,0,False)]),
       (2,[(2,3,1),(1,5,1)],[(0,2,True)]),
       (2,[(2,3,1),(0,4,0)],[(0,1,False)]),
    ]
    for n,p,expected in examples:assert check(n,p)==expected,(n,p,check(n,p),expected)
    rng=Random(801)
    for _ in range(5000):
        n=rng.randrange(1,10)
        sides=list(range(3*n));rng.shuffle(sides)
        p=[(sides[2*i],sides[2*i+1],rng.randrange(2)) for i in range(rng.randrange(len(sides)//2+1))]
        check(n,p)
    print(f"PASS {len(examples)} explicit partial/gluing models, 5000 randomized complexes")
if __name__=='__main__':test()
