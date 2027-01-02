"""Finite models: independent-set axioms, ranks, bases, duals, minors and greedy."""
from itertools import product, combinations
from random import Random
from test_graph_and_knot_mst import connected_components

def subsets(n):
    return tuple(range(1<<n))
def sub(a,b):
    return a&b==a
def bits(a):
    while a:
        x=a&-a
        yield x.bit_length()-1
        a-=x
def greedy(n,family,w):
    result=0
    for j in sorted(range(n),key=lambda j:(-w[j],j)):
        if result|1<<j in family:
            result|=1<<j
    return result
def score(a,w):
    return sum(w[j] for j in bits(a))
def rank(fam,a):
    return max(b.bit_count() for b in fam if sub(b,a))
def augmentation(fam):
    return all(any(a|1<<j in fam for j in bits(b&~a))
               for a in fam for b in fam if a.bit_count()<b.bit_count())
def bases(fam):
    return {a for a in fam if all(not sub(a,b) or a==b for b in fam)}
def circuits(n,fam):
    return {a for a in subsets(n) if a not in fam and all(a^(1<<j) in fam for j in bits(a))}
def check(n,fam):
    full=(1<<n)-1; sz=subsets(n)
    B=bases(fam)
    Bstar={full^a for a in B}
    dual={a for a in sz if any(sub(a,b) for b in Bstar)}
    assert augmentation(dual)
    assert bases(dual)==Bstar
    assert {full^b for b in bases(dual)}==B
    ranks={a:rank(fam,a) for a in sz}
    assert len({b.bit_count() for b in B})==1
    for a in sz:
        assert rank(dual,a)==a.bit_count()-ranks[full]+ranks[full^a]
        assert (ranks[a]==a.bit_count())==(a in fam)
        for b in sz:
            assert ranks[a|b]+ranks[a&b]<=ranks[a]+ranks[b]
        cl=sum(1<<i for i in range(n) if ranks[a|1<<i]==ranks[a])
        assert sub(a,cl) and ranks[cl]==ranks[a]
        assert cl==sum(1<<i for i in range(n) if ranks[cl|1<<i]==ranks[cl])
        candidates=[d for d in fam if sub(d,a) and d.bit_count()==ranks[a]]
        remaining=[z for z in sz if not z&a]
        for d in candidates:
            contracted={z for z in remaining if d|z in fam}
            assert augmentation(contracted)
            for z in remaining:
                assert rank(contracted,z)==ranks[a|z]-ranks[a]
    C=circuits(n,fam)
    for c,d in combinations(C,2):
        for j in bits(c&d):
            assert (c|d)^(1<<j) not in fam
    for b in B:
        for i in bits(full^b):
            cs=[c for c in C if sub(c,b|1<<i)]
            assert len(cs)==1 and cs[0]&1<<i
            for j in bits(b):
                assert ((b^(1<<j))|1<<i in B)==bool(cs[0]&1<<j)
    for w in product((-2,0,1),repeat=n):
        assert score(greedy(n,fam,w),w)==max(score(b,w) for b in B)

def hereditary_families(n):
    sz=subsets(n)
    for x in range(1,1<<len(sz),2):
        fam={a for a in sz if x>>a&1}
        if all(a^(1<<j) in fam for a in fam for j in bits(a)):
            yield fam

def rank_binary(cols):
    pivot={}
    for col in cols:
        while col:
            k=col.bit_length()-1
            if k not in pivot:
                pivot[k]=col
                break
            col^=pivot[k]
    return len(pivot)

if __name__=='__main__':
    hereditary=matroids=counterexamples=0
    for n in range(5):
        for fam in hereditary_families(n):
            hereditary+=1
            ismatroid=augmentation(fam)
            good=all(score(greedy(n,fam,w),w)==max(score(b,w) for b in fam)
                     for w in product((0,2,3), repeat=n))
            # The small integer weights witness all nonmatroids up through n=4.
            assert good==ismatroid
            if ismatroid:
                check(n,fam); matroids+=1
            else:
                counterexamples+=1
                a,b=next((a,b) for a in fam for b in fam if a.bit_count()<b.bit_count()
                         and not any(a|1<<j in fam for j in bits(b&~a)))
                k=a.bit_count()+1
                w=[k+1 if a>>j&1 else k if b>>j&1 else 0 for j in range(n)]
                assert score(greedy(n,fam,w),w)<score(b,w)
    rng=Random(4701); checks=0
    for n in range(1,12):
        all_edges=list(combinations(range(n),2))
        for _ in range(150):
            edges=[(u,v,0) for u,v in all_edges if rng.random()<.30]
            _,c=connected_components(n,edges)
            assert rank_binary([(1<<u)^(1<<v) for u,v,_ in edges])==n-c
            checks+=1
    print(f"PASS hereditary families {hereditary}; matroids {matroids}; greedy failures {counterexamples}; graph incidence {checks}")
