"""Finite regressions for the Church reduction and relational translation."""
import unittest
from itertools import product
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]

class ChurchTests(unittest.TestCase):
    def test_graph_translation_of_atom(self):
        for size in (1,2,3):
            M=range(size)
            for f in product(M,repeat=size):
                graph={(a,f[a]) for a in M}
                for c,x in product(M,repeat=2):
                    g0={c}
                    translated=any(u in g0 and (u,v) in graph and v==x for u,v in product(M,repeat=2))
                    self.assertEqual(translated,f[c]==x)
    def test_total_single_valued_graph(self):
        M=range(2)
        for mask in product((False,True),repeat=4):
            graph={p for p,flag in zip(product(M,repeat=2),mask) if flag}
            total=all(any((a,b) in graph for b in M) for a in M)
            functional=all(sum((a,b) in graph for b in M)<=1 for a in M)
            recovered=[f for f in product(M,repeat=2) if graph=={(a,f[a]) for a in M}]
            self.assertEqual(len(recovered),int(total and functional))
    def test_countermodel_negation(self):
        for size in range(1,5):
            M=range(size)
            for f in product(M,repeat=size):
                injective=len(set(f))==size
                for c in M:
                    self.assertFalse(injective and c not in f)
    def test_finite_entailment_universal_closure(self):
        for g1,g2,p in product(product((False,True),repeat=2),repeat=3):
            model=all(not(a and b) or c for a,b,c in zip(g1,g2,p))
            self.assertEqual(model,not any(a and b and not c for a,b,c in zip(g1,g2,p)))
    def test_example_program(self):
        for x in range(9):
            c=(1,0) if x==0 else (2,x-1)
            if x==0:self.assertEqual(c,(1,0))
            else:
                for j in range(20):
                    self.assertEqual(c,(2,x-1+j))
                    c=(2,c[1]+1)
    def test_actual_chapter(self):
        s=(ROOT/'chapters/pl/metamathematics/27-twierdzenie-churcha-o-nierozstrzygalnosci.tex').read_text()
        for label in ('thm:mmt-church-undecidability','thm:mmt-church-relational','cor:mmt-fol-sat','cor:mmt-church-finite-entailment'):
            self.assertEqual(s.count(r'\label{'+label+'}'),1)
        self.assertIn('Kod',s.replace('kod','Kod'))
if __name__=="__main__":unittest.main()
