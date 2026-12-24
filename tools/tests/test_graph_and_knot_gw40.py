"""Independent integer lower-bound feasibility oracle against flow reduction and cut criterion."""
from itertools import product
from random import Random
from test_graph_and_knot_flow import edmonds_karp, dinic

def balance(n, arcs, values):
    b=[0]*n
    for (u,v,_,_),x in zip(arcs,values):
        b[u]+=x; b[v]-=x
    return tuple(b)

def oracle(n,arcs,b):
    return any(balance(n,arcs,f)==tuple(b) for f in product(*(range(l,u+1) for _,_,l,u in arcs)))

def cut_criterion(n,arcs,b):
    for mask in range(1<<n):
        S={v for v in range(n) if mask>>v&1}
        out=sum(u for i,j,_,u in arcs if i in S and j not in S)
        inc=sum(l for i,j,l,_ in arcs if i not in S and j in S)
        if sum(b[v] for v in S)>out-inc:
            return False
    return True

def check(n,arcs,b):
    assert sum(b)==0
    d=[x-y for x,y in zip(b,balance(n,arcs,[l for _,_,l,_ in arcs]))]
    aux=[(i,j,u-l) for i,j,l,u in arcs]
    aux += [(n,v,x) for v,x in enumerate(d) if x>0]
    aux += [(v,n+1,-x) for v,x in enumerate(d) if x<0]
    Q=sum(x for x in d if x>0)
    ans=oracle(n,arcs,b)
    assert (edmonds_karp(n+2,aux,n,n+1)[0]==Q)==ans
    assert (dinic(n+2,aux,n,n+1)[0]==Q)==ans
    assert cut_criterion(n,arcs,b)==ans
    return ans

def check_residual_pairs():
    rng=Random(4012); checks=0
    for _ in range(500):
        n=rng.randrange(2,5)
        arcs=[]
        for _ in range(rng.randrange(1,7)):
            a,b=rng.sample(range(n),2); l=rng.randrange(2)
            arcs.append((a,b,l,l+rng.randrange(3)))
        groups={}
        for f in product(*(range(l,u+1) for _,_,l,u in arcs)):
            groups.setdefault(balance(n,arcs,f),[]).append(f)
        for group in groups.values():
            if len(group)<2: continue
            for _ in range(min(5,len(group))):
                f,h=rng.sample(group,2); g=[]; residual=[]
                for (i,j,l,u),x,y in zip(arcs,f,h):
                    residual.extend(((i,j,0,u-x),(j,i,0,x-l)))
                    g.extend((max(y-x,0),max(x-y,0)))
                assert all(0<=z<=a[3] for z,a in zip(g,residual))
                assert balance(n,residual,g)==(0,)*n
                reconstructed=[x+g[2*k]-g[2*k+1] for k,x in enumerate(f)]
                assert tuple(reconstructed)==h
                checks+=1
    assert checks>0
    return checks

if __name__=="__main__":
    total=feasible=0
    for a in product(((0,0),(0,1),(1,1),(0,2),(1,2),(2,2)),repeat=3):
        arcs=[(i,j,*v) for (i,j),v in zip(((0,1),(1,2),(2,0)),a)]
        for x,y in product(range(-2,3),repeat=2):
            feasible+=check(3,arcs,(x,y,-x-y)); total+=1
    rng=Random(4001)
    for _ in range(1200):
        n=rng.randrange(1,6)
        arcs=[]
        for _ in range(rng.randrange(7)):
            if n==1: break
            a,b=rng.sample(range(n),2); l=rng.randrange(3)
            arcs.append((a,b,l,l+rng.randrange(3)))
        if rng.random()<.5:
            b=balance(n,arcs,[rng.randint(l,u) for _,_,l,u in arcs])
        else:
            b=[rng.randrange(-3,4) for _ in range(n-1)]; b.append(-sum(b))
        feasible+=check(n,arcs,b); total+=1
    print(f"PASS lower bounds: {total} cases, {feasible} feasible, {total-feasible} infeasible")
    print(f"PASS residual differences: {check_residual_pairs()} feasible pairs")
