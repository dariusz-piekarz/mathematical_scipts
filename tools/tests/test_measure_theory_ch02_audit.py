"""Finite models for ME-02: extended measures, completion and atoms."""
import itertools
import math
import unittest

def parts(X):
    return [frozenset(c) for k in range(len(X)+1) for c in itertools.combinations(X,k)]

class TestME02FiniteModels(unittest.TestCase):
    def test_measure_operations_and_limits(self):
        X=frozenset(range(3));sets=parts(X);checks=0
        for weights in itertools.product((0,1,2,math.inf),repeat=3):
            def m(A):return sum(weights[i] for i in A)
            assert m(frozenset())==0
            for A,B in itertools.product(sets,repeat=2):
                if A<=B:
                    assert m(A)<=m(B)
                    if m(A)<math.inf:assert m(B-A)==m(B)-m(A)
                assert m(A|B)<=m(A)+m(B)
                if A.isdisjoint(B):assert m(A|B)==m(A)+m(B)
                # Constant zero scaling is a measure even at infinite mass.
                z=lambda C: 0 if not C or m(C)==math.inf else 0*m(C)
                assert z(A|B)==0
                checks+=1
            for A in sets:
                if not A:continue
                atom=m(A)>0 and all(m(B)==0 or m(A-B)==0 for B in sets if B<=A)
                assert atom==(sum(weights[i]>0 for i in A)==1)
                checks+=1
        self.assertEqual(checks,4544)
    def test_completion_and_pushforward(self):
        X=frozenset({0,1,2});sets=parts(X);atom1=frozenset({0,1});atom2=frozenset({2})
        F=[frozenset(),atom1,atom2,X];checks=0
        for w in itertools.product((0,1,2,math.inf),repeat=2):
            def m(A):return sum(k for k,block in zip(w,[atom1,atom2]) if block<=A)
            completed={}
            for E in sets:
                values={m(A) for A in F for B in F if A<=E<=B and m(B-A)==0}
                assert len(values)<=1
                if values:completed[E]=values.pop()
            assert len(completed)==(8 if w[0]==0 else 4)
            assert completed[frozenset()]==0
            for E in completed:
                assert X-E in completed
                for T in completed:
                    assert E|T in completed
                    if E.isdisjoint(T):assert completed[E|T]==completed[E]+completed[T]
                    if completed[E]==0 and T<=E:assert completed[T]==0
                    checks+=1
        for f in itertools.product((0,1),repeat=3):
            for weights in itertools.product((0,1,math.inf),repeat=3):
                vals={i:sum(weights[j] for j in X if f[j]==i) for i in (0,1)}
                for B in parts(frozenset({0,1})):
                    assert sum(vals[i] for i in B)==sum(weights[j] for j in X if f[j] in B)
                    checks+=1
        print("ME-02 completion/pushforward checks:",checks)
if __name__=="__main__":
    unittest.main()
