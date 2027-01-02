"""Finite models of the syntactic transformations in MMT-26."""
import unittest
from itertools import product
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]

class HierarchyTests(unittest.TestCase):
    def test_merge_blocks(self):
        for p,q in product(product([False,True],repeat=3),repeat=2):
            self.assertEqual(all(p) or all(q),all(a or b for a,b in product(p,q)))
            self.assertEqual(all(p) and all(q),all(a and b for a,b in product(p,q)))
            self.assertEqual(any(p) or any(q),any(a or b for a,b in product(p,q)))
            self.assertEqual(any(p) and any(q),any(a and b for a,b in product(p,q)))
    def test_collection_witnesses_including_empty(self):
        for b in range(4):
            for flat in product([False,True],repeat=b*2):
                r=[flat[2*i:2*i+2] for i in range(b)]
                self.assertEqual(all(any(row) for row in r),
                    any(all(r[i][x] for i,x in enumerate(z)) for z in product(range(2),repeat=b)))
    def test_fin_estimator_with_true_witness(self):
        def c(s, r):
            return next((u for u in range(s+1) if all(r(u,v) for v in range(s+1))),s+1)
        for u0 in range(8):
            r=lambda u,v:u==u0 or v<u
            self.assertTrue(all(c(s,r)<=u0 for s in range(20)))
            self.assertEqual(c(20,r),u0)
    def test_fin_estimator_no_witness(self):
        def c(s):
            return next((u for u in range(s+1) if all(v<u+2 for v in range(s+1))),s+1)
        for b in range(20):self.assertTrue(all(c(s)>b for s in range(b+2,b+9)))
    def test_even_odd_acceptance(self):
        for value in (0,1):
            # For a total binary-output program, at least one terminating trace exists.
            traces=[None,None,value,None,value]
            positive=any(v==1 for v in traces)
            no_negative=all(v!=0 for v in traces)
            self.assertEqual(positive,value==1)
            self.assertEqual(no_negative,value==1)
    def test_graph_inclusion(self):
        funcs=list(product((None,0,1),repeat=3))
        for f,g in product(funcs,repeat=2):
            inc=all(a is None or a==b for a,b in zip(f,g))
            eq=inc and all(b is None or b==a for a,b in zip(f,g))
            self.assertEqual(eq,f==g)
    def test_actual_chapter(self):
        s=(ROOT/'chapters/pl/metamathematics/26-hierarchia-arytmetyczna.tex').read_text()
        for label in ('thm:mmt-arith-bounded','thm:mmt-arith-universal','thm:mmt-arith-strict','thm:mmt-arith-fin','thm:mmt-arith-eq'):
            self.assertEqual(s.count(r'\label{'+label+'}'),1)
        self.assertIn('pusta koniunkcja',s)

if __name__=="__main__":unittest.main()
