"""Finite models for ME-03; outer cover, Carathéodory and completion."""
import itertools
import random
import unittest
from math import inf

def parts(X):
    return [frozenset(c) for k in range(len(X)+1) for c in itertools.combinations(X,k)]

def outer(sets,cost):
    covers=parts(sets)
    values={E:inf for E in sets}
    for C in covers:
        union=frozenset().union(*C)
        v=sum(cost[A] for A in C)
        for E in sets:
            if E<=union:values[E]=min(values[E],v)
    return values

def measurable(X,values):
    return [E for E in parts(X) if all(values[T]==values[T&E]+values[T-E] for T in parts(X))]

class TestME03FiniteModels(unittest.TestCase):
    def test_outer_cover_and_caratheodory(self):
        X=frozenset(range(3));sets=parts(X);rng=random.Random(301)
        checks=0
        for sample in range(64):
            cost={A:0 if not A else rng.choice([0,1,2,3,inf]) for A in sets}
            values=outer(sets,cost)
            assert values[frozenset()]==0
            M=measurable(X,values)
            assert X in M and frozenset() in M
            for A,B in itertools.product(sets,repeat=2):
                if A<=B:assert values[A]<=values[B]
                assert values[A|B]<=values[A]+values[B]
                if A in M:
                    assert X-A in M
                    if B in M:
                        assert A|B in M
                        if not A&B:assert values[A|B]==values[A]+values[B]
                    if values[A]==0 and B<=A:assert B in M and values[B]==0
                checks+=1
        self.assertEqual(checks,4096)
    def test_premasure_extension_completion(self):
        X=frozenset({0,1,2});partition=[frozenset({0,1}),frozenset({2})]
        alg=[frozenset().union(*B) for B in parts(partition)]
        checks=0
        for weights in itertools.product((0,1,2,inf),repeat=2):
            c={A:sum(w for block,w in zip(partition,weights) if block<=A) for A in alg}
            V={}
            for E in parts(X):
                V[E]=min(sum(c[A] for A in cover) for cover in parts(alg) if E<=frozenset().union(*cover))
            for A in alg:assert V[A]==c[A]
            M=measurable(X,V)
            assert all(A in M for A in alg)
            if all(w<inf for w in weights):
                expected={E for E in parts(X) if any(A<=E<=B and c[B-A]==0 for A in alg for B in alg)}
                assert set(M)==expected
            for E,T in itertools.product(M,repeat=2):
                assert E|T in M
                if not E&T:assert V[E|T]==V[E]+V[T]
                checks+=1
        print("ME-03 finite extension cases:",checks)
if __name__=="__main__":
    unittest.main()
