"""Static and exact arithmetic regressions for active OP28."""
from fractions import Fraction as F
from pathlib import Path
import re
import json
import unittest

ROOT = Path(__file__).resolve().parents[2]
PATH = ROOT / "chapters/pl/operator_theory/28-nierownosci-na-kuli-i-polidysku-dla-macierzy.tex"

class OP28Active(unittest.TestCase):
    def test_catalog_and_master(self):
        catalog = json.loads((ROOT / "catalog/books.json").read_text(encoding="utf-8"))
        book = next(b for b in catalog["books"] if b["id"] == "operator_theory")
        master = (ROOT / book["entrypoint"]).read_text(encoding="utf-8")
        inputs = re.findall(r"\\input\{\.\./\.\./(chapters/pl/operator_theory/[^}]+)\}", master)
        self.assertEqual(inputs, book["chapters"])
        self.assertEqual(len(inputs), len(set(inputs)))
        self.assertIn(PATH.relative_to(ROOT).as_posix(), inputs)
        self.assertFalse((ROOT / "sources/pl/operator_theory_candidate/28-nierownosci-na-kuli-i-polidysku-dla-macierzy.tex").exists())

    def test_inventory(self):
        s = PATH.read_text(encoding="utf-8")
        labels = re.findall(r"\\label\{([^}]+)\}", s)
        self.assertEqual(len(labels), len(set(labels)))
        required = {
            "ch:op28", "thm:op28-two-by-two",
            "lem:op28-three-density", "thm:op28-three-reduction",
            "ex:op28-three-point-counterexample", "thm:op28-hrs",
            "thm:op28-knese", "thm:op28-polydisk-finiteness",
            "thm:op28-finite-pick",
        }
        self.assertLessEqual(required, set(labels))
        known = set(labels)
        for path in (ROOT / "chapters/pl/operator_theory").glob("*.tex"):
            known.update(re.findall(r"\\label\{([^}]+)\}", path.read_text(encoding="utf-8")))
        self.assertLessEqual(set(re.findall(r"\\ref\{([^}]+)\}", s)), known)
        stack = []
        for op, env in re.findall(r"\\(begin|end)\{([^}]+)\}", s):
            if op == "begin":
                stack.append(env)
            else:
                self.assertTrue(stack)
                self.assertEqual(stack.pop(), env)
        self.assertEqual(stack, [])

    def test_three_point_exact(self):
        z = [(F(4,5),F(1,5)),(F(1,5),F(4,5)),(F(2,5),F(2,5))]
        dot = lambda u,v: sum(a*b for a,b in zip(u,v))
        p = [dot(u,u) for u in z]
        K = [[1/(1-dot(u,v)) for v in z] for u in z]
        G = [[(1-p[i]*p[j])*K[i][j] for j in range(3)] for i in range(3)]
        self.assertEqual(K, [[F(25,8),F(25,17),F(5,3)],
                             [F(25,17),F(25,8),F(5,3)],
                             [F(5,3),F(5,3),F(25,17)]])
        self.assertEqual(G, [[F(42,25),F(336,425),F(163,125)],
                             [F(336,425),F(42,25),F(163,125)],
                             [F(163,125),F(163,125),F(33,25)]])
        x = [1,1,-2]
        form = lambda A: sum(x[i]*A[i][j]*x[j] for i in range(3) for j in range(3))
        self.assertEqual(form(K), F(355,204))
        self.assertEqual(form(G), -F(448,2125))
        self.assertEqual(1-form(G)/form(K), F(49751,44375))
        self.assertGreater(1-form(G)/form(K), 1)

    def test_commuting_perturbations(self):
        # E12 + eps E22 and E13 + eps E33: exact, non-numerical.
        mul = lambda A,B: [[sum(A[i][k]*B[k][j] for k in range(3))
                            for j in range(3)] for i in range(3)]
        for e in [F(1), F(1,10), F(1,1000)]:
            A = [[0,1,0],[0,e,0],[0,0,0]]
            B = [[0,0,1],[0,0,0],[0,0,e]]
            zero = [[0]*3 for _ in range(3)]
            self.assertEqual(mul(A,B), zero)
            self.assertEqual(mul(B,A), zero)
            self.assertEqual(mul(A,A), [[e*x for x in row] for row in A])
            self.assertEqual(mul(B,B), [[e*x for x in row] for row in B])


    def test_interpolants_and_orthogonal_basis(self):
        points = [F(4,5), F(1,5), F(2,5)]
        polynomials = [
            lambda z: F(25,6)*(z-F(1,5))*(z-F(2,5)),
            lambda z: F(25,3)*(z-F(4,5))*(z-F(2,5)),
            lambda z: -F(25,2)*(z-F(4,5))*(z-F(1,5)),
        ]
        self.assertEqual([[p(z) for z in points] for p in polynomials],
                         [[1,0,0],[0,1,0],[0,0,1]])
        K = [[F(25,8),F(25,17),F(5,3)],
             [F(25,17),F(25,8),F(5,3)],
             [F(5,3),F(5,3),F(25,17)]]
        a = F(34,15)
        basis = [[0,0,1],[1,-1,0],[1,1,-a]]
        def gram(u,v):
            return sum(u[i]*K[i][j]*v[j] for i in range(3) for j in range(3))
        self.assertEqual([[gram(u,v) for v in basis] for u in basis],
                         [[F(25,17),0,0],[0,F(225,68),0],[0,0,F(1001,612)]])
        for eps, diag in [(1,[F(4,5),F(1,5),F(2,5)]),
                          (-1,[F(1,5),F(4,5),F(2,5)])]:
            # Matrices of the adjoints before normalizing the basis.
            M = [[F(2,5),eps*3*a/10,a/10],
                 [0,F(1,2),F(eps*3,10)],
                 [0,F(eps*3,10),F(1,2)]]
            for j in range(3):
                self.assertEqual([diag[i]*basis[j][i] for i in range(3)],
                                 [sum(basis[k][i]*M[k][j] for k in range(3))
                                  for i in range(3)])

if __name__ == "__main__":
    unittest.main()
