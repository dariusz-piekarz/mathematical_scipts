"""Finite models: independent chordless-cycle certificates, elimination, subtree representation."""
from itertools import combinations
from random import Random


def make_graph(n,edges):
    A=[set() for _ in range(n)]
    for x,y in edges:A[x].add(y);A[y].add(x)
    return A


def connected(A,S):
    if not S:return False
    q=[next(iter(S))];seen=set(q)
    for x in q:
        for y in A[x]&S:
            if y not in seen:seen.add(y);q.append(y)
    return seen==S


def cycle_induced(A,S):
    return len(S)>=4 and all(len(A[x]&S)==2 for x in S) and connected(A,S)


def all_sets(n):
    for mask in range(1<<n):
        yield {j for j in range(n) if mask>>j&1}


def clique(A,S):
    return all(S-{x}<=A[x] for x in S)


def chordal_oracle(A):
    return not any(cycle_induced(A,S) for S in all_sets(len(A)))


def peo(A):
    R=set(range(len(A)));order=[]
    while R:
        s=next((x for x in sorted(R) if clique(A,A[x]&R)),None)
        if s is None:return None
        order.append(s);R.remove(s)
    return order


def coloring(A,order):
    C={}
    for v in reversed(order):
        used={C[u] for u in A[v] if u in C}
        c=0
        while c in used:c+=1
        C[v]=c
    assert all(C[u]!=C[v] for u in range(len(A)) for v in A[u])
    return len(set(C.values()))


def subtree_repr(A, order):
    T=[set()];bags={}
    for v in reversed(order):
        neighbors=A[v]&set(bags)
        choices=set(range(len(T)))
        for u in neighbors:choices &= bags[u]
        assert choices
        p=min(choices);q=len(T);T.append({p});T[p].add(q)
        bags[v]={q}
        for u in neighbors:bags[u].add(q)
    for v,S in bags.items():
        assert connected(T,S)
        for u,R in bags.items():
            if v!=u:assert bool(S&R)==(u in A[v])
    return T,bags


def chi_omega(A,S):
    if not S:return 0,0
    omega=max(len(Q) for k in range(len(S)+1) for Q in combinations(S,k) if clique(A,set(Q)))
    vs=sorted(S,key=lambda v:-len(A[v]&S));C={}
    def dfs(i,k):
        if i==len(vs):return True
        x=vs[i]
        for c in set(range(k))-{C[y] for y in A[x] if y in C}:
            C[x]=c
            if dfs(i+1,k):return True
            del C[x]
        return False
    for k in range(omega,len(S)+1):
        C.clear()
        if dfs(0,k):return k,omega
    raise AssertionError


def exhaustive():
    count=good=colors=reprs=perfect=0
    for n in range(0,7):
        E=list(combinations(range(n),2))
        for mask in range(1<<len(E)):
            A=make_graph(n,[e for j,e in enumerate(E) if mask>>j&1])
            order=peo(A);actual=chordal_oracle(A)
            assert (order is not None)==actual
            count+=1
            if actual:
                good+=1
                best=max((1+len(A[v]&set(order[i+1:])) for i,v in enumerate(order)),default=0)
                assert coloring(A,order)==best
                # Independent brute force clique and coloring for n<=5.
                if n<=5:
                    assert chi_omega(A,set(range(n)))==(best,best)
                    colors+=1
                    subtree_repr(A,order);reprs+=1
                if n<=5:
                    for S in all_sets(n):
                        c,w=chi_omega(A,S);assert c==w
                        perfect+=1
    print(f"exhaustive: {count} graphs, {good} chordal, {colors} exact optimal colorings, {reprs} subtree representations, {perfect} induced perfect checks")


def random_families():
    r=Random(52039);intervals=comparability=helly=0
    for _ in range(140):
        n=r.randrange(1,9)
        seg=[sorted([r.randrange(15),r.randrange(15)]) for _ in range(n)]
        A=make_graph(n,[(i,j) for i in range(n) for j in range(i) if max(seg[i][0],seg[j][0])<=min(seg[i][1],seg[j][1])])
        order=sorted(range(n),key=lambda x:seg[x][1])
        assert all(clique(A,A[x]&set(order[j+1:])) for j,x in enumerate(order))
        assert chordal_oracle(A)
        subtree_repr(A,order);intervals+=1
        # Reachability closure of an acyclic directed graph gives a partial order.
        R=[{j for j in range(i+1,n) if r.random()<.30} for i in range(n)]
        for i in range(n-1,-1,-1):
            R[i]|=set().union(*(R[j] for j in R[i])) if R[i] else set()
        B=make_graph(n,[(i,j) for i in range(n) for j in R[i]])
        for _ in range(6):
            S={i for i in range(n) if r.random()<.6}
            c,w=chi_omega(B,S);assert c==w
            comparability+=1
        # Generate connected subtrees by paths to a random attachment in a random tree.
        T=make_graph(n,[(i,r.randrange(i)) for i in range(1,n)])
        sets=[]
        for _ in range(5):
            S={r.randrange(n)}
            for _ in range(r.randrange(n)):
                front=set.union(*(T[i] for i in S))-S
                if not front:break
                S.add(r.choice(sorted(front)))
            assert connected(T,S);sets.append(S)
        if all(a&b for a,b in combinations(sets,2)):
            assert set.intersection(*sets);helly+=1
    print(f"intervals {intervals}, comparability induced colorings {comparability}, Helly families {helly}")


def perfect_obstructions():
    r=Random(52084)
    tested=0
    for _ in range(90):
        n=r.randrange(5,9)
        A=make_graph(n,[e for e in combinations(range(n),2) if r.random()<.5])
        complement=[set(range(n))-{x}-A[x] for x in range(n)]
        subsets=list(all_sets(n))
        forbidden=any(len(S)>=5 and len(S)%2 and
                      (cycle_induced(A,S) or cycle_induced(complement,S)) for S in subsets)
        perfect=all((lambda x:x[0]==x[1])(chi_omega(A,S)) for S in subsets)
        assert perfect== (not forbidden)
        tested+=1
    for n in (5,7,9):
        A=make_graph(n,[(i,(i+1)%n) for i in range(n)])
        B=[set(range(n))-{x}-A[x] for x in range(n)]
        assert chi_omega(A,set(range(n)))==(3,2)
        assert chi_omega(B,set(range(n)))==((n+1)//2,(n-1)//2)
    print(f"perfect obstruction: {tested} random graphs; 3 odd holes and 3 odd antiholes")

if __name__=="__main__":
    exhaustive()
    random_families()
    perfect_obstructions()
