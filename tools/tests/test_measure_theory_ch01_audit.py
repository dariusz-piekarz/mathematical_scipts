"""Finite models for ME-01; not a substitute for the mathematical audit."""
from itertools import product, combinations

def powerset(X):
    return [frozenset(c) for n in range(len(X)+1) for c in combinations(X,n)]

def sigma(X,C):
    return X in C and all(X-A in C for A in C) and all(A|B in C for A in C for B in C)

def dynkin(X,C):
    return X in C and all(B-A in C for A in C for B in C if A<=B) and all(A|B in C for A in C for B in C if not A&B)

def pi(C):
    return bool(C) and all(A&B in C for A in C for B in C)

def close(base, universe, predicate):
    candidates=[C for C in powerset(universe) if base<=C and predicate(C)]
    assert candidates
    return frozenset.intersection(*candidates)

import unittest

def finite_model_audit():
    count=0
    for n in range(4):
        X=frozenset(range(n));universe=powerset(X);families=powerset(universe)
        sigmas=[C for C in families if sigma(X,C)]
        dynkins=[C for C in families if dynkin(X,C)]
        for C in families:
            assert sigma(X,C)==(dynkin(X,C) and pi(C));count+=1
            if pi(C):
                generated=close(C,universe,lambda D:sigma(X,D))
                assert all(generated<=D for D in dynkins if C<=D);count+=1
            generated=close(C,universe,lambda D:sigma(X,D))
            assert sigma(X,generated) and C<=generated;count+=1
            for E in universe:
                if sigma(X,C):
                    trace=frozenset(A&E for A in C)
                    assert sigma(E,trace);count+=1
        for A in universe:
            generated=close(frozenset({A}),universe,lambda D:sigma(X,D))
            assert generated==frozenset({frozenset(),A,X-A,X});count+=1
        for domain in sigmas:
            Y=frozenset({0,1})
            U=powerset(Y)
            for values in product(Y,repeat=n):
                f=dict(enumerate(values))
                def inverse(B):return frozenset(x for x in X if f[x] in B)
                for gen in powerset(U):
                    target=close(gen,U,lambda C:sigma(Y,C))
                    assert all(inverse(E) in domain for E in gen)==all(inverse(B) in domain for B in target)
                    count+=1
    X=frozenset({1,2,3,4})
    D=frozenset(map(frozenset,[[],X,[1,2],[3,4],[1,3],[2,4]]))
    assert dynkin(X,D) and not pi(D) and not sigma(X,D)
    count+=1
    print(f"ME-01 finite-model assertions: {count} PASS")
    return count

class TestME01FiniteModels(unittest.TestCase):
    def test_finite_models(self):
        self.assertEqual(finite_model_audit(),1577)

if __name__=="__main__":
    unittest.main()
