"""Finite models for Perron--Frobenius, bipartite mixing and spectral sweep."""
from itertools import combinations
from math import sqrt, copysign
from random import Random
from test_graph_and_knot_expanders import adjacency, components

def eigensystem(A):
    n=len(A);a=[list(map(float,row)) for row in A]
    V=[[float(i==j) for j in range(n)] for i in range(n)]
    for _ in range(100*n*n):
        p,q=max(combinations(range(n),2),key=lambda ij:abs(a[ij[0]][ij[1]]))
        apq=a[p][q]
        if abs(apq)<1e-12:break
        app,aqq=a[p][p],a[q][q]
        tau=(aqq-app)/(2*apq);t=copysign(1.,tau)/(abs(tau)+sqrt(1+tau*tau))
        c=1/sqrt(1+t*t);s=t*c
        for k in range(n):
            if k not in (p,q):
                x,y=a[k][p],a[k][q]
                a[k][p]=a[p][k]=c*x-s*y
                a[k][q]=a[q][k]=s*x+c*y
            x,y=V[k][p],V[k][q];V[k][p]=c*x-s*y;V[k][q]=s*x+c*y
        a[p][p]=app-t*apq;a[q][q]=aqq+t*apq;a[p][q]=a[q][p]=0
    else:raise AssertionError("Jacobi not converged")
    eig=sorted((a[i][i],[V[j][i] for j in range(n)]) for i in range(n))
    for lam,v in eig:
        err=max(abs(sum(A[i][j]*v[j] for j in range(n))-lam*v[i]) for i in range(n))
        assert err<1e-8
    return eig

def bipartite(adj):
    n=len(adj);col=[-1]*n
    for v in range(n):
        if col[v]>=0:continue
        col[v]=0;st=[v]
        while st:
            u=st.pop()
            for w in adj[u]:
                if col[w]<0:col[w]=1-col[u];st.append(w)
                elif col[w]==col[u]:return None
    return col

def check(n,edges):
    adj=adjacency(n,edges)
    if components(adj)!=1:return False
    deg=list(map(len,adj));W=sum(deg)
    A=[[int(j in adj[i]) for j in range(n)] for i in range(n)]
    eig=eigensystem(A);r,z=eig[-1]
    assert r>0 and r-eig[-2][0]>1e-8 and min(abs(v) for v in z)>1e-8
    assert all(v*z[0]>0 for v in z)
    assert all(abs(lam)<=r+1e-8 for lam,v in eig)
    col=bipartite(adj)
    assert (abs(eig[0][0]+r)<1e-8)==(col is not None)
    if col is not None:
        assert all(abs(eig[i][0]+eig[-1-i][0])<1e-8 for i in range(n))
    B=[[A[i][j]/sqrt(deg[i]*deg[j]) for j in range(n)] for i in range(n)]
    eb=eigensystem(B);assert abs(eb[-1][0]-1)<1e-8
    assert (abs(eb[0][0]+1)<1e-8)==(col is not None)
    lam=1-eb[-2][0];x=eb[-2][1];f=[x[i]/sqrt(deg[i]) for i in range(n)]
    assert abs(sum(deg[i]*f[i] for i in range(n)))<1e-8
    if sum(deg[i] for i in range(n) if f[i]>0)>W/2:f=[-v for v in f]
    order=sorted([i for i in range(n) if f[i]>0],key=lambda i:f[i],reverse=True)
    S=set();phi=100.;cut=vol=0
    for k,i in enumerate(order):
        cut+=deg[i]-2*len(adj[i]&S);vol+=deg[i];S.add(i)
        assert cut==sum(len(adj[v]-S) for v in S)
        if k+1==len(order) or f[order[k+1]]<f[i]-1e-11:
            assert vol<=W/2+1e-8
            phi=min(phi,cut/vol)
    assert phi<=sqrt(2*max(lam,0))+1e-8
    pi=[d/W for d in deg];mu=[1.]+[0.]*(n-1)
    beta=max(abs(l) for l,_ in eb[:-1]);pref=.5*sqrt(1/pi[0]-1)
    for t in range(10):
        tv=.5*sum(abs(a-b) for a,b in zip(mu,pi))
        if col is None:assert tv<=pref*beta**t+1e-8
        else:assert tv>=.5-1e-9
        mu=[sum(mu[i]*A[i][j]/deg[i] for i in range(n)) for j in range(n)]
    return True

def bipartite_mix(m,shifts):
    n=2*m;edges=[(i,m+(i+d)%m) for i in range(m) for d in shifts]
    adj=adjacency(n,edges)
    if components(adj)!=1:return 0
    d=len(shifts);A=[[int(j in adj[i]) for j in range(n)] for i in range(n)]
    E=eigensystem(A);Lam=max((abs(x) for x,_ in E[1:-1]),default=0)
    count=0
    for mask1 in range(1<<m):
        S={i for i in range(m) if mask1>>i&1}
        for mask2 in range(1<<m):
            T={m+i for i in range(m) if mask2>>i&1}
            x,y=len(S),len(T);e=sum(len(adj[i]&T) for i in S)
            assert abs(e-d*x*y/m)<=Lam*sqrt(x*(1-x/m)*y*(1-y/m))+1e-8
            count+=1
    return count

if __name__=="__main__":
    rng=Random(4301);total=connected=0
    for n in range(2,6):
        pairs=list(combinations(range(n),2))
        for mask in range(1<<len(pairs)):
            edges=[e for j,e in enumerate(pairs) if mask>>j&1]
            connected+=check(n,edges);total+=1
    for n in range(6,13):
        for _ in range(70):
            edges=[e for e in combinations(range(n),2) if rng.random()<.30]
            connected+=check(n,edges);total+=1
    mix=0
    for m in range(1,6):
        for k in range(1,m+1):
            for shifts in combinations(range(m),k):mix+=bipartite_mix(m,shifts)
    print(f"PASS PF/periodicity/sweep: {connected} connected of {total} graphs")
    print(f"PASS bipartite mixing: {mix} pairs of subsets")
