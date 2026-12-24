"""Finite models for rank over finite fields and fundamental cut bases."""
from itertools import combinations
from random import Random

def rank(M,p):
    A=[list(map(lambda x:x%p,r)) for r in M]
    if not A:return 0
    k=0
    for j in range(len(A[0])):
        i=next((i for i in range(k,len(A)) if A[i][j]),None)
        if i is None:continue
        A[i],A[k]=A[k],A[i]
        inv=pow(A[k][j],-1,p);A[k]=[(x*inv)%p for x in A[k]]
        for i in range(k+1,len(A)):
            c=A[i][j]
            if c:A[i]=[(x-c*y)%p for x,y in zip(A[i],A[k])]
        k+=1
        if k==len(A):break
    return k

def comp(n,edges):
    adj=[[] for _ in range(n)]
    for i,(u,v) in enumerate(edges):adj[u].append((v,i));adj[v].append((u,i))
    labels=[-1]*n;forest=[];c=0
    for root in range(n):
        if labels[root]>=0:continue
        labels[root]=c;st=[root]
        while st:
            u=st.pop()
            for v,i in adj[u]:
                if labels[v]<0:labels[v]=c;st.append(v);forest.append(i)
        c+=1
    return c,forest

def check(n,edges):
    c,F=comp(n,edges);m=len(edges)
    B=[[int(v==w)-int(v==u) for u,w in edges] for v in range(n)]
    vectors=[]
    for f in F:
        _,target=edges[f]
        graph=[[] for _ in range(n)]
        for e in F:
            if e==f:continue
            u,v=edges[e];graph[u].append(v);graph[v].append(u)
        S={target};st=[target]
        while st:
            u=st.pop()
            for v in graph[u]:
                if v not in S:S.add(v);st.append(v)
        y=[int(v in S)-int(u in S) for u,v in edges]
        assert all(y[e]==int(e==f) for e in F)
        vectors.append(y)
    for p in (2,3,5,7):
        assert rank(B,p)==n-c and rank(vectors,p)==n-c

if __name__=="__main__":
    rng=Random(601);count=0
    for n in range(1,6):
        E=list(combinations(range(n),2))
        for mask in range(1<<len(E)):
            edges=[e if rng.random()<.5 else e[::-1] for i,e in enumerate(E) if mask>>i&1]
            check(n,edges);count+=1
    for n in range(6,16):
        for _ in range(60):
            edges=[e if rng.random()<.5 else e[::-1] for e in combinations(range(n),2) if rng.random()<.2]
            check(n,edges);count+=1
    print(f"PASS rank GF(2,3,5,7) and fundamental cuts: {count} graphs, {count*4} field cases")
