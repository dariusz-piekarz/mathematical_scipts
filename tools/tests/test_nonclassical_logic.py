"""Focused structural and finite-model regressions for NCL."""
import json
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[2]
CATALOG = json.loads((ROOT / "catalog/books.json").read_text(encoding="utf-8"))
BOOKS = {book["id"]: book for book in CATALOG["books"]}
NCL = BOOKS["nonclassical_logic"]
LABEL = re.compile(r"\\label\{([^}]+)\}")
REF = re.compile(r"\\(?:ref|eqref|autoref)\{([^}]+)\}")
INPUT = re.compile(r"\\input\{\.\./\.\./([^}]+)\}")


def read(path):
    return (ROOT / path).read_text(encoding="utf-8")


def matmul(a, b):
    return tuple(tuple(sum(a[i][k] * b[k][j] for k in range(len(b)))
                       for j in range(len(b[0]))) for i in range(len(a)))


def kron(a, b):
    return tuple(tuple(a[i][j] * b[k][l]
                       for j in range(len(a[0])) for l in range(len(b[0])))
                 for i in range(len(a)) for k in range(len(b)))


class NonclassicalLogicTests(unittest.TestCase):
    def test_book_catalog_and_preamble(self):
        main = read(NCL["entrypoint"])
        self.assertEqual(INPUT.findall(main), NCL["chapters"])
        self.assertEqual(len(set(NCL["chapters"])), len(NCL["chapters"]))
        actual = sorted(str(p.relative_to(ROOT))
                        for p in (ROOT / "chapters/pl/nonclassical_logic").glob("*.tex"))
        self.assertEqual(sorted(NCL["chapters"]), actual)
        self.assertIn("chapters/pl/nonclassical_logic/09-logika-liniowa-i-semantyka-kategorialna.tex",
                      NCL["chapters"])
        self.assertIn("chapters/pl/nonclassical_logic/10-logika-kwantowa.tex",
                      NCL["chapters"])
        preamble = main.split(r"\begin{document}", 1)[0]
        preamble = re.sub(r"(?m)^\\externaldocument\{[^}]+\}\n", "", preamble)
        self.assertEqual(preamble, read("application/config/preambles/NCL.tex"))

    def test_labels_references_and_environments(self):
        sources = [read(p) for p in NCL["chapters"]]
        local = [name for source in sources for name in LABEL.findall(source)]
        self.assertEqual(len(local), len(set(local)))
        external = []
        main = read(NCL["entrypoint"])
        imports = re.findall(r"\\externaldocument\{([^}]+)\}", main)
        for book in BOOKS.values():
            if Path(book["entrypoint"]).stem in imports:
                external.extend(name for p in book["chapters"]
                                for name in LABEL.findall(read(p)))
                external.extend(LABEL.findall(read(book["entrypoint"])))
        allowed = set(local) | set(external)
        for path, source in zip(NCL["chapters"], sources):
            with self.subTest(path=path):
                self.assertFalse(set(REF.findall(source)) - allowed)
                stack = []
                for action, env in re.findall(r"\\(begin|end)\{([^}]+)\}", source):
                    if action == "begin":
                        stack.append(env)
                    else:
                        self.assertTrue(stack, (path, env))
                        self.assertEqual(stack.pop(), env)
                self.assertFalse(stack)
                # A line break with optional spacing (\\[2pt]) is not
                # a display-math opener. Tokenize odd backslash runs.
                delimiters = re.findall(r"(?<!\\)\\(?:\\\\)*([\[\]])", source)
                self.assertEqual(delimiters, ["[", "]"] * (len(delimiters) // 2))

    def test_core_theorem_anchors(self):
        linear, quantum = (read(next(p for p in NCL["chapters"]
                                     if Path(p).name.startswith(prefix)))
                           for prefix in ("09-", "10-"))
        for label in (
            "thm:ncl-linear-mll-cut-elimination",
            "thm:ncl-linear-mall-cut-elimination",
            "thm:ncl-linear-full-cut-elimination",
            "thm:ncl-linear-imll-categorical-completeness",
            "thm:ncl-linear-net-sequentialization",
        ):
            self.assertIn(label, LABEL.findall(linear))
        for label in (
            "thm:ncl-quantum-orthologic-completeness",
            "thm:ncl-quantum-oml-completeness",
            "thm:ncl-quantum-gleason",
            "thm:ncl-quantum-peres-mermin",
            "thm:ncl-quantum-piron",
            "thm:ncl-quantum-soler",
            "thm:ncl-quantum-vn-complete",
        ):
            self.assertIn(label, LABEL.findall(quantum))

    def test_hexagonal_ortholattice_is_not_orthomodular(self):
        elements = ("0", "a", "b", "bp", "ap", "1")
        chains = (("0", "a", "b", "1"), ("0", "bp", "ap", "1"))
        comp = dict(zip(elements, ("1", "ap", "bp", "b", "a", "0")))

        def le(x, y):
            return any(x in chain and y in chain
                       and chain.index(x) <= chain.index(y) for chain in chains)

        def meet(x, y):
            return next(z for z in elements
                        if le(z, x) and le(z, y)
                        and all(le(w, z) for w in elements if le(w, x) and le(w, y)))

        def join(x, y):
            return next(z for z in elements
                        if le(x, z) and le(y, z)
                        and all(le(z, w) for w in elements if le(x, w) and le(y, w)))

        for x in elements:
            self.assertEqual(comp[comp[x]], x)
            self.assertEqual(meet(x, comp[x]), "0")
            self.assertEqual(join(x, comp[x]), "1")
            for y in elements:
                self.assertEqual(le(x, y), le(comp[y], comp[x]))
                self.assertEqual(comp[join(x, y)], meet(comp[x], comp[y]))
        self.assertTrue(le("a", "b"))
        self.assertEqual(join("a", meet("b", comp["a"])), "a")
        self.assertNotEqual(join("a", meet("b", comp["a"])), "b")

    def test_proof_net_switchings(self):
        # Vertices: two binary connectives and four literal occurrences.
        fixed = ((5, 3), (5, 4), (1, 3), (2, 4))
        for edge in ((0, 1), (0, 2)):
            edges = fixed + (edge,)
            visited = {0}
            while True:
                enlarged = visited | {v for u, v in edges if u in visited}
                enlarged |= {u for u, v in edges if v in visited}
                if enlarged == visited:
                    break
                visited = enlarged
            self.assertEqual(visited, set(range(6)))
            self.assertEqual(len(edges), len(visited) - 1)

    def test_peres_mermin_square(self):
        identity = ((1, 0), (0, 1))
        x = ((0, 1), (1, 0))
        y = ((0, -1j), (1j, 0))
        z = ((1, 0), (0, -1))
        square = ((kron(x, identity), kron(identity, x), kron(x, x)),
                  (kron(identity, y), kron(y, identity), kron(y, y)),
                  (kron(x, y), kron(y, x), kron(z, z)))
        i4 = kron(identity, identity)
        minus_i4 = tuple(tuple(-v for v in row) for row in i4)
        contexts = list(square) + list(zip(*square))
        for k, context in enumerate(contexts):
            for a in context:
                self.assertEqual(matmul(a, a), i4)
                for b in context:
                    self.assertEqual(matmul(a, b), matmul(b, a))
            self.assertEqual(matmul(matmul(*context[:2]), context[2]),
                             minus_i4 if k == 5 else i4)


if __name__ == "__main__":
    unittest.main()
