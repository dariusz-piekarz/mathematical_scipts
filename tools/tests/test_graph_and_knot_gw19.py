"""Exact Laurent state sums, reduced alternating breadth and signed dual data."""
from itertools import product, combinations


def components(v,edges):
    parent=list(range(v))
    def root(a):
        while parent[a]!=a:a=parent[a]
        return a
    for a,b in edges:
        x,y=root(a),root(b)
        if x!=y:parent[x]=y
    return len({root(a) for a in range(v)})


def add(a,b):
    c=dict(a)
    for k,x in b.items():c[k]=c.get(k,0)+x
    return {k:x for k,x in c.items() if x}


def mul(a,b):
    c={}
    for i,x in a.items():
        for j,y in b.items():c[i+j]=c.get(i+j,0)+x*y
    return {k:x for k,x in c.items() if x}


D={2:-1,-2:-1}


def power(a,n):
    r={0:1}
    for _ in range(n):r=mul(r,a)
    return r


def weighted_states(v,edges,signs):
    e=len(edges);P={};Z={}
    for flags in product((False,True),repeat=e):
        F=[edges[i] for i,t in enumerate(flags) if t]
        k=components(v,F);b=2*k-v+len(F)
        assert b>=1
        g=sum(signs[i] for i,t in enumerate(flags) if t)
        P=add(P,mul({-sum(signs)+2*g:1},power(D,b-1)))
        # Independently build weighted partition function: substitute
        # q=delta^2 and z_e=delta A^(2 eta_e).
        term=power(D,2*k)
        for i,t in enumerate(flags):
            if t:term=mul(term,mul(D,{2*signs[i]:1}))
        Z=add(Z,term)
    assert mul(power(D,v+1),P)==mul({-sum(signs):1},Z)
    return P



def eval_zeta(P):
    value=[0]*4
    for degree,coeff in P.items():
        r=degree%8
        value[r%4]+=coeff if r<4 else -coeff
    return tuple(value)


def tree_sum(v,E,signs):
    total=0
    for S in combinations(range(len(E)),v-1):
        if components(v,[E[i] for i in S])==1:
            w=1
            for i in S:w*=signs[i]
            total+=w
    return total

def test_span():
    graphs=[]
    for n in range(2,7):
        cycle=[(i,(i+1)%n) for i in range(n)]
        graphs.extend([(n,cycle),(n,cycle+[(0,1)]),(n,cycle+[(0,0)]),
                       (n,cycle[:-1])])
    graphs += [(1,[(0,0)]*k) for k in range(1,5)]
    graphs += [(2,[(0,1)]*k) for k in range(2,7)]
    tested=0
    for v,E in graphs:
        n=len(E)
        assert components(v,E)==1
        reduced=all(a!=b for a,b in E) and all(components(v,E[:i]+E[i+1:])==1 for i in range(n))
        for signs in product((-1,1),repeat=n):
            F=[e for e,w in zip(E,signs) if w==1]
            H=[e for e,w in zip(E,signs) if w==-1]
            bA=2*components(v,F)-v+len(F)
            bB=2*components(v,H)-v+len(H)
            assert bA+bB<=n+2
            P=weighted_states(v,E,signs)
            assert eval_zeta(P)==eval_zeta({-sum(signs)+2*(v-1):tree_sum(v,E,signs)})
            if P:
                assert min(P)>=-n-2*(bB-1) and max(P)<=n+2*(bA-1)
                assert max(P)-min(P)<=4*n
            if reduced and len(set(signs))==1:
                assert P and max(P)-min(P)==4*n
                assert abs(P[min(P)])==abs(P[max(P)])==1
            tested+=1
    return tested


def test_small_examples():
    tri=[(0,1),(1,2),(2,0)]
    P=weighted_states(3,tri,(1,1,1))
    assert P=={-7:1,-3:-1,5:-1}
    eight=tri+[(0,1)]
    assert sum(components(3,[eight[i] for i in F])==1
               for F in combinations(range(4),2))==5
    P=weighted_states(3,eight,(1,1,1,1))
    assert max(P)-min(P)==16
    return 3


if __name__=='__main__':
    print(f'GW19: {test_span()} signed plane-graph models, {test_small_examples()} explicit knot examples')
