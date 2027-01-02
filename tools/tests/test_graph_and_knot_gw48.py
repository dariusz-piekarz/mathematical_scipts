"""Brute-force min-cost flows, potential certificates, SSP and Hungarian algorithm."""
from itertools import product, permutations
from random import Random
from heapq import heappop, heappush
from math import inf
from collections import defaultdict, deque

def balance(n, arcs, f):
    b=[0]*n
    for (u,v,lo,hi,k),x in zip(arcs,f):
        b[u]+=x; b[v]-=x
    return tuple(b)

def cost(arcs,f):
    return sum(a[4]*x for a,x in zip(arcs,f))

def residual(arcs,f):
    r=[]
    for i,((u,v,lo,hi,k),x) in enumerate(zip(arcs,f)):
        if x<hi:r.append((u,v,hi-x,k,i,1))
        if x>lo:r.append((v,u,x-lo,-k,i,-1))
    return r

def cert(n,r):
    # Bellman-Ford from synthetic vertex reaching all vertices at zero cost.
    d=[0]*n; parent=[None]*n
    for _ in range(n):
        changed=None
        for e in r:
            u,v,cap,k,i,sgn=e
            if d[v]>d[u]+k:
                d[v]=d[u]+k; parent[v]=e; changed=v
        if changed is None:
            assert all(k+d[u]-d[v]>=0 for u,v,cap,k,i,sgn in r)
            return d,None
    if n==0:return [],None
    v=changed
    for _ in range(n):v=parent[v][0]
    start=v; cycle=[]
    while True:
        e=parent[v];cycle.append(e);v=e[0]
        if v==start:break
        assert len(cycle)<=n
    assert sum(e[3] for e in cycle)<0
    return None,cycle

def cancel(n,arcs,f):
    f=list(f); steps=0; b=balance(n,arcs,f)
    while True:
        p,C=cert(n,residual(arcs,f))
        if C is None:
            return tuple(f),p,steps
        delta=min(e[2] for e in C);old=cost(arcs,f)
        for u,v,c,k,i,sgn in C:f[i]+=sgn*delta
        assert cost(arcs,f)<old
        assert balance(n,arcs,f)==b
        assert all(a[2]<=x<=a[3] for a,x in zip(arcs,f))
        steps+=1

def all_flows(n,arcs):
    groups=defaultdict(list)
    for f in product(*(range(a[2],a[3]+1) for a in arcs)):
        groups[balance(n,arcs,f)].append(f)
    return groups

def shortest(n,r,s,p):
    adj=[[] for _ in range(n)]
    for e in r:
        u,v,cap,k,i,z=e
        assert k+p[u]-p[v]>=0
        adj[u].append(e)
    dist=[inf]*n;dist[s]=0;prev=[None]*n;heap=[(0,s)]
    while heap:
        val,u=heappop(heap)
        if val!=dist[u]:continue
        for e in adj[u]:
            v=e[1];k=e[3]
            nd=val+k+p[u]-p[v]
            if nd<dist[v]:
                dist[v]=nd;prev[v]=e;heappush(heap,(nd,v))
    return dist,prev

def ssp(n,arcs,f,p,s,t,q):
    f=list(f);p=list(p);value=balance(n,arcs,f)[s];steps=0
    while value<q:
        r=residual(arcs,f);dist,prev=shortest(n,r,s,p)
        if dist[t]==inf:return None,steps
        path=[];v=t
        while v!=s:
            e=prev[v];path.append(e);v=e[0]
            assert len(path)<n
        amount=min(q-value,min(e[2] for e in path))
        for u,v,c,k,i,sgn in path:f[i]+=sgn*amount
        p=[x+min(d,dist[t]) for x,d in zip(p,dist)]
        value+=amount;steps+=1
        assert all(k+p[u]-p[v]>=0 for u,v,cap,k,i,sgn in residual(arcs,f))
        b=[0]*n;b[s]=value;b[t]=-value
        assert balance(n,arcs,f)==tuple(b)
    return tuple(f),steps

def hungarian(C):
    n=len(C);u=list(map(min,C));v=[0]*n
    row=[-1]*n;col=[-1]*n;updates=0
    for root in range(n):
        S={root};T=set()
        slack=[C[root][j]-u[root]-v[j] for j in range(n)];owner=[root]*n
        parent={}
        while True:
            j=min((j for j in range(n) if j not in T),key=lambda j:slack[j])
            delta=slack[j]
            if delta:
                updates+=1
                for i in S:u[i]+=delta
                for jj in T:v[jj]-=delta
                for jj in range(n):
                    if jj not in T:slack[jj]-=delta
            assert slack[j]==0
            parent[j]=owner[j];T.add(j)
            assert all(u[i]+v[jj]<=C[i][jj] for i in range(n) for jj in range(n))
            assert all(u[i]+v[jj]==C[i][jj] for i,jj in enumerate(row) if jj>=0)
            if col[j]<0:
                while j>=0:
                    i=parent[j];previous=row[i]
                    row[i]=j;col[j]=i;j=previous
                break
            i=col[j];S.add(i)
            for jj in range(n):
                if jj not in T:
                    gap=C[i][jj]-u[i]-v[jj]
                    if gap<slack[jj]:slack[jj]=gap;owner[jj]=i
    assert sorted(row)==list(range(n))
    value=sum(C[i][j] for i,j in enumerate(row))
    assert value==sum(u)+sum(v)
    return value,updates

if __name__=="__main__":
    rng=Random(4801);cancel_tests=cycles=ssp_tests=steps=infeasible=0
    for _ in range(650):
        n=rng.randrange(2,5);arcs=[]
        for _ in range(rng.randrange(0,7)):
            a,b=rng.sample(range(n),2);lo=rng.randrange(2)
            arcs.append((a,b,lo,lo+rng.randrange(3),rng.randrange(-5,6)))
        groups=all_flows(n,arcs)
        for b,fs in groups.items():
            f,p,k=cancel(n,arcs,rng.choice(fs));cancel_tests+=1;cycles+=k
            assert cost(arcs,f)==min(cost(arcs,h) for h in fs)
            assert balance(n,arcs,f)==b
            assert all(c+p[u]-p[v]>=0 for u,v,cap,c,i,z in residual(arcs,f))
        # SSP from a known optimal circulation: independently enumerate feasible values.
        if (0,)*n in groups:
            f,p,_=cancel(n,arcs,groups[(0,)*n][0])
            for q in range(1,5):
                b=[0]*n;b[0]=q;b[-1]=-q
                h,k=ssp(n,arcs,f,p,0,n-1,q);ssp_tests+=1;steps+=k
                if tuple(b) not in groups:
                    assert h is None;infeasible+=1
                else:
                    assert h is not None
                    assert cost(arcs,h)==min(cost(arcs,z) for z in groups[tuple(b)])
    # Full assignment matrix, including ties and negative costs.
    ass=updates=0
    for values in product((-1,0,2),repeat=4):
        C=[list(values[:2]),list(values[2:])]
        v,k=hungarian(C);assert v==min(C[0][p[0]]+C[1][p[1]] for p in permutations(range(2)));ass+=1;updates+=k
    for n in range(1,7):
        for _ in range(140):
            C=[[rng.randrange(-9,10) for j in range(n)] for i in range(n)]
            f,k=hungarian(C)
            assert f==min(sum(C[i][p[i]] for i in range(n)) for p in permutations(range(n)))
            ass+=1;updates+=k
    print(f"PASS min-cost: {cancel_tests} balance cases, {cycles} negative cycles")
    print(f"PASS SSP: {ssp_tests} targets, {infeasible} infeasible, {steps} augmentations")
    print(f"PASS Hungarian: {ass} assignments, {updates} label updates")
