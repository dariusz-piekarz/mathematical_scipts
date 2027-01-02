"""Finite models for measurable-space structure in ME-05."""
import itertools
import random
import unittest

def parts(items):
    items=list(items)
    return [frozenset(c) for k in range(len(items)+1) for c in itertools.combinations(items,k)]

def sigma(X,C):
    return X in C and all(X-A in C for A in C) and all(A|B in C for A in C for B in C)

def generated(X,gen):
    atoms={}
    for x in X:
        key=tuple(x in A for A in gen)
        atoms.setdefault(key,set()).add(x)
    return frozenset(frozenset().union(*C) for C in parts([frozenset(a) for a in atoms.values()]))

class TestME05FiniteModels(unittest.TestCase):
    def test_trace_and_initial_sigma(self):
        X=frozenset(range(3));all_sets=parts(X);checks=0
        for gen in parts(all_sets):
            F=generated(X,gen);assert sigma(X,F)
            for A in all_sets:
                assert {B&A for B in F}==set(generated(A,[B&A for B in gen]));checks+=1
        Y=frozenset({0,1})
        G=frozenset(parts(Y))
        for values in itertools.product(Y,repeat=len(X)):
            f=dict(enumerate(values))
            inverse=lambda A:frozenset(x for x in X if f[x] in A)
            H=frozenset(inverse(B) for B in G)
            assert sigma(X,H)
            for gen in parts(all_sets):
                F=generated(X,gen)
                assert (H<=F)==all(inverse(B) in F for B in G);checks+=1
        self.assertEqual(checks,4096)
    def test_product_and_pushforward(self):
        X=frozenset({0,1});Y=frozenset({2,3})
        P=frozenset(itertools.product(X,Y))
        checks=0
        for F in (frozenset({frozenset(),X}),frozenset(parts(X))):
            for G in (frozenset({frozenset(),Y}),frozenset(parts(Y))):
                R=generated(P,[frozenset(itertools.product(A,B)) for A in F for B in G])
                projections=generated(P,[frozenset(itertools.product(A,Y)) for A in F]+[frozenset(itertools.product(X,B)) for B in G])
                assert R==projections
                for vals in itertools.product(P,repeat=2):
                    h=dict(enumerate(vals))
                    for H in (frozenset({frozenset(),X}),frozenset(parts(X))):
                        assert all(frozenset(x for x in X if h[x] in B) in H for B in R)==(
                            all(frozenset(x for x in X if h[x][0] in A) in H for A in F) and
                            all(frozenset(x for x in X if h[x][1] in B) in H for B in G))
                        checks+=1
        rng=random.Random(505)
        for _ in range(100):
            weights={x:rng.randrange(5) for x in X}
            f={x:rng.choice(tuple(Y)) for x in X}
            g={y:rng.randrange(2) for y in Y}
            for C in parts(X):
                left=sum(weights[x] for x in X if g[f[x]] in C)
                right=sum(sum(weights[x] for x in X if f[x]==y) for y in Y if g[y] in C)
                assert left==right
                checks+=1
        self.assertEqual(checks,528)
if __name__=="__main__":
    unittest.main()
