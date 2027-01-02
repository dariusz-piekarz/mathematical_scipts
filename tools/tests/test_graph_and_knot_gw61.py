"""Small exact Khovanov cube models for closures of signed braids."""
from collections import defaultdict, Counter
from itertools import product
from fractions import Fraction
from test_graph_and_knot_gw60 import bracket_states, P


def circles(word, bits, strands=2):
    n = len(word)
    p = list(range(strands*(n+1)))
    def root(x):
        while p[x] != x:
            x = p[x]
        return x
    def merge(x, y):
        p[root(x)] = root(y)
    for k, (s, bit) in enumerate(zip(word, bits)):
        first=abs(s)-1
        assert 0<=first<strands-1
        top=strands*k
        bot=strands*(k+1)
        u,v,w,x=top+first,top+first+1,bot+first,bot+first+1
        horizontal = bit if s>0 else 1-bit
        for j in range(strands):
            if j not in (first,first+1):
                merge(top+j,bot+j)
        if horizontal:
            merge(u,v); merge(w,x)
        else:
            merge(u,w); merge(v,x)
    for j in range(strands):
        merge(j,strands*n+j)
    groups=defaultdict(set)
    for v in range(len(p)):
        groups[root(v)].add(v)
    return tuple(sorted(map(frozenset,groups.values()),key=min))


def edge(c,d,labels,lee=False):
    source=[{j for j,z in enumerate(d) if y&z} for y in c]
    target=[{i for i,y in enumerate(c) if y&z} for z in d]
    fixed={j:labels[next(iter(i))] for j,i in enumerate(target)
           if len(i)==1 and len(source[next(iter(i))])==1}
    if len(c)==len(d)+1:
        j=next(j for j,i in enumerate(target) if len(i)==2)
        a,b=map(labels.__getitem__,target[j])
        if a+b==2 and not lee:
            return []
        fixed[j]=(a+b)%2 if lee else a+b
        return [tuple(fixed[j] for j in range(len(d)))]
    assert len(d)==len(c)+1
    i=next(i for i,j in enumerate(source) if len(j)==2)
    a,b=sorted(source[i])
    terms=([(1,1),(0,0)] if lee else [(1,1)]) if labels[i] else [(0,1),(1,0)]
    ans=[]
    for x,y in terms:
        fixed[a],fixed[b]=x,y
        ans.append(tuple(fixed[j] for j in range(len(d))))
    return ans


def model(word,lee=False,strands=2):
    n=len(word); neg=sum(s<0 for s in word); pos=n-neg
    states={bits:circles(word,bits,strands) for bits in product((0,1),repeat=n)}
    basis=defaultdict(list)
    degree={}
    for bits,cs in states.items():
        r=sum(bits)
        for labels in product((0,1),repeat=len(cs)):
            key=(bits,labels)
            deg=(r-neg,len(cs)-2*sum(labels)+r+pos-2*neg)
            basis[deg].append(key); degree[key]=deg
    ds={}
    for key,deg in degree.items():
        bits,labels=key
        ans=Counter()
        for k,b in enumerate(bits):
            if b: continue
            nxt=bits[:k]+(1,)+bits[k+1:]
            for dest in edge(states[bits],states[nxt],labels,lee):
                key2=(nxt,dest)
                assert degree[key2] in ([(deg[0]+1,deg[1]),(deg[0]+1,deg[1]+4)] if lee else [(deg[0]+1,deg[1])])
                ans[key2]+=(-1)**sum(bits[:k])
        ds[key]=ans
    for x,dx in ds.items():
        d2=Counter()
        for y,c in dx.items():
            for z,e in ds[y].items():
                d2[z]+=c*e
        assert all(v==0 for v in d2.values()), (word,x,d2)
    return basis,ds


def matrix(basis,ds,i,j):
    a=basis.get((i,j),[])
    b=basis.get((i+1,j),[])
    return [[ds[x][y] for x in a] for y in b]


def rank(mat,prime=0):
    if not mat: return 0
    x=[[v%prime if prime else Fraction(v) for v in row] for row in mat]
    r=0
    for j in range(len(x[0])):
        pivot=next((k for k in range(r,len(x)) if x[k][j]),None)
        if pivot is None: continue
        x[r],x[pivot]=x[pivot],x[r]
        v=x[r][j]
        x[r]=[(a*pow(v,-1,prime))%prime if prime else a/v for a in x[r]]
        for k in range(r+1,len(x)):
            v=x[k][j]
            x[k]=[(a-v*b)%prime if prime else a-v*b for a,b in zip(x[k],x[r])]
        r+=1
        if r==len(x):break
    return r


def homology(basis,ds,p=0):
    h={}
    for i,j in basis:
        dim=len(basis[i,j])-rank(matrix(basis,ds,i,j),p)-rank(matrix(basis,ds,i-1,j),p)
        assert dim>=0
        if dim: h[i,j]=dim
    return h


def lee_ranks(basis,ds,p=3):
    combined=defaultdict(list)
    for (i,j),v in basis.items():
        combined[i].extend(v)
    h={}
    for i,bb in combined.items():
        prev=combined.get(i-1,[])
        nxt=combined.get(i+1,[])
        dim=len(bb)-rank([[ds[x][y] for x in bb] for y in nxt],p)-rank([[ds[x][y] for x in prev] for y in bb],p)
        if dim: h[i]=dim
    return h


def main():
    checks=0
    lee_checks=0
    canonical={}
    for n in range(7):
        for word in product((1,-1),repeat=n):
            b,d=model(word)
            for A in (2,3,7):
                q=-pow(A,-2,P)%P
                ch=sum((-1 if i%2 else 1)*pow(q,j,P)*len(v) for (i,j),v in b.items())%P
                expected=(q+pow(q,-1,P))*pow(-A**3,-sum(word),P)*bracket_states(A,word)%P
                assert ch==expected
            if n<=4:
                h=homology(b,d)
                assert all(i>=-n and i<=n for i,j in h)
                w=sum(word)
                if w not in canonical:
                    bc,dc=model((1 if w>=0 else -1,)*abs(w))
                    canonical[w]=[homology(bc,dc,p) for p in (0,2,3)]
                assert h==canonical[w][0]
                for p in (2,3):
                    hp=homology(b,d,p)
                    assert hp==canonical[w][1 if p==2 else 2]
                    e,e2=Counter(),Counter()
                    for (i,j),v in h.items():e[j]+=(-1 if i%2 else 1)*v
                    for (i,j),v in hp.items():e2[j]+=(-1 if i%2 else 1)*v
                    assert all(e[k]==e2[k] for k in set(e)|set(e2))
            if n<=4:
                bl,dl=model(word,lee=True)
                assert sum(lee_ranks(bl,dl).values())==(2 if n%2 else 4)
                lee_checks+=1
            checks+=1
    b,d=model((1,1))
    assert homology(b,d)=={(0,0):1,(0,2):1,(2,4):1,(2,6):1}
    b,d=model((1,1,1))
    assert homology(b,d)=={(0,1):1,(0,3):1,(2,5):1,(3,9):1}
    assert homology(b,d,2)=={(0,1):1,(0,3):1,(2,5):1,(2,7):1,(3,7):1,(3,9):1}
    assert matrix(b,d,2,7)==[[0,-1,1],[1,-1,0],[1,0,1]]
    bl,dl=model((1,1,1),lee=True)
    assert lee_ranks(bl,dl,0)=={0:2}
    relations=[((1,2,1),(2,1,2)),((-1,-2,-1),(-2,-1,-2)),
               ((1,2,1,-2),(2,1,2,-2)),((1,2,-2),(1,))]
    for left,right in relations:
        b,d=model(left,strands=3)
        c,e=model(right,strands=3)
        for p in (0,2,3):
            assert homology(b,d,p)==homology(c,e,p)
    print(f"GW61 {checks} exact signed two-braid cubes, {lee_checks} Lee cubes, {len(relations)} three-braid R-II/R-III comparisons, graded ranks PASS")


if __name__=="__main__":
    main()
