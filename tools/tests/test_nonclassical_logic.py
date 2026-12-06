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

    def test_triangular_positive_cuts(self):
        from fractions import Fraction as Q

        a, b, c = Q(-2), Q(1), Q(5)
        grid = [Q(i, 12) for i in range(-48, 85)]
        for alpha in (Q(1, 4), Q(1, 2), Q(3, 4), Q(1)):
            for x in grid:
                membership = max(Q(0), min((x-a)/(b-a), (c-x)/(c-b)))
                self.assertEqual(membership >= alpha,
                                 a+alpha*(b-a) <= x <= c-alpha*(c-b))
        self.assertEqual(max(Q(0), min(Q(-1), Q(2))), Q(0))

    def test_finite_mv_noncompactness_witness(self):
        from fractions import Fraction as Q

        for n_max in range(1, 33):
            p, q = Q(1, 2), 1-Q(1, 2*n_max)
            for n in range(1, n_max+1):
                power = max(Q(0), 1-n*(1-q))
                self.assertEqual(min(Q(1), 1-p+power), 1)
            self.assertLess(max(q, 1-p), 1)
            for k in range(2*n_max+1):
                x = Q(k, 2*n_max)
                m = 2*n_max
                self.assertEqual(max(Q(0), 1-m*(1-x)),
                                 max(Q(0), 1-(m+1)*(1-x)))

    def test_signed_sequent_rule_boundary_cases(self):
        from itertools import product

        values = (0, 1, 2)
        operations = (
            (0, lambda args: 1),
            (1, lambda args: 2-args[0]),
            (2, lambda args: min(args)),
            (2, lambda args: max(args)),
        )
        for arity, operation in operations:
            tuples = list(product(values, repeat=arity))
            for sign, actual, context in product(values, tuples, (False, True)):
                conclusion = context or operation(actual) == sign
                premises = [
                    context or any(x != y for x, y in zip(actual, forbidden))
                    for forbidden in tuples if operation(forbidden) != sign
                ]
                self.assertEqual(conclusion, all(premises))

    def test_ipc_finite_noncompactness_witness(self):
        for n in range(1, 21):
            worlds = set(range(n+2))
            leaves = worlds - {0}
            successors = {x: ({x} if x else worlds) for x in worlds}

            def imp(a, b):
                return {x for x in worlds if not (successors[x] & (a-b))}

            q = leaves
            for i in range(1, n+1):
                p_i = set(range(1, i+1))
                p_next = set(range(1, i+2))
                self.assertIn(0, imp(p_i, p_next))
                self.assertNotIn(0, imp(p_next, p_i))
                self.assertIn(0, imp(imp(p_next, p_i), q))
            self.assertNotIn(0, q)

    def test_rieger_nishimura_normal_forms(self):
        # The initial segment is upward closed in the infinite frame,
        # so restricting forcing to it preserves all formulas there.
        worlds = set(range(1, 31))
        successors = {n: {n} | set(range(1, n-1)) for n in worlds}

        def imp(a, b):
            return {x for x in worlds if not (successors[x] & (a-b))}

        psi = {1}
        phi = imp(psi, set())
        for n in range(1, 25):
            self.assertEqual(psi, set(range(1, n+1)))
            self.assertEqual(phi, set(range(1, n)) | {n+1})
            phi, psi = imp(phi, psi), phi | psi

    def test_modal_frame_correspondence(self):
        from itertools import product

        worlds = set(range(3))
        pairs = list(product(worlds, repeat=2))
        subsets = [{x for x in worlds if mask & (1 << x)}
                   for mask in range(8)]
        for mask in range(1 << len(pairs)):
            rel = {pair for i, pair in enumerate(pairs) if mask & (1 << i)}
            succ = {x: {y for y in worlds if (x, y) in rel} for x in worlds}

            def box(a):
                return {x for x in worlds if succ[x] <= a}

            def dia(a):
                return {x for x in worlds if succ[x] & a}

            validity = (
                all(box(p) <= dia(p) for p in subsets),
                all(box(p) <= p for p in subsets),
                all(p <= box(dia(p)) for p in subsets),
                all(box(p) <= box(box(p)) for p in subsets),
                all(dia(p) <= box(dia(p)) for p in subsets),
            )
            properties = (
                all(succ.values()),
                all(x in succ[x] for x in worlds),
                all((y, x) in rel for x, y in rel),
                all(succ[y] <= succ[x] for x, y in rel),
                all(succ[x] <= succ[y] for x, y in rel),
            )
            self.assertEqual(validity, properties)

    def test_s4_seven_operators(self):
        models = [
            ({0: {0, 1}, 1: {1}}, {0}),
            ({0: {0, 1}, 1: {1}}, {1}),
            ({0: {0, 1}, 1: {0, 1}}, {0}),
            ({0: {0, 1, 2}, 1: {1}, 2: {2}}, {1}),
        ]
        words = ("", "b", "d", "bd", "db", "bdb", "dbd")
        signatures = []
        for word in words:
            signature = []
            for succ, p in models:
                a = p
                for op in reversed(word):
                    a = {x for x in succ if
                         (succ[x] <= a if op == "b" else bool(succ[x] & a))}
                signature.append(frozenset(a))
            signatures.append(tuple(signature))
        self.assertEqual(len(set(signatures)), 7)
        expected = (
            ({0}, {1}, {0}, {1}),
            (set(), {1}, set(), {1}),
            ({0}, {0, 1}, {0, 1}, {0, 1}),
            (set(), {0, 1}, {0, 1}, {1}),
            (set(), {0, 1}, set(), {0, 1}),
            (set(), {0, 1}, set(), {1}),
            (set(), {0, 1}, {0, 1}, {0, 1}),
        )
        self.assertEqual(signatures, [tuple(map(frozenset, row)) for row in expected])

    def test_minimal_filtration_can_lose_euclidean_property(self):
        classes = (0, 1, 1, 2)
        relation = {(x, y) for block in ({0, 1}, {2, 3})
                    for x in block for y in block}
        self.assertTrue(all((y, z) in relation for x, y in relation
                            for u, z in relation if u == x))
        quotient = {(classes[x], classes[y]) for x, y in relation}
        self.assertIn((1, 0), quotient)
        self.assertIn((1, 2), quotient)
        self.assertNotIn((0, 2), quotient)

    def test_paraconsistent_classical_recovery(self):
        from itertools import product

        fde = tuple(product((0, 1), repeat=2))
        lp = tuple(v for v in fde if v != (0, 0))

        def neg(v):
            return v[::-1]

        def consistent(v):
            return v != (1, 1)

        for values in (fde, lp):
            for p, q in product(values, repeat=2):
                implication_designated = not p[0] or bool(q[0])
                self.assertEqual(implication_designated,
                                 not (p[0] and not q[0]))
                if p[0] and implication_designated:
                    self.assertEqual(q[0], 1)
                if consistent(p) and (values == lp or any(p)):
                    self.assertIn(p, ((1, 0), (0, 1)))
                    self.assertFalse(p[0] and neg(p)[0])
            self.assertIn((1, 1), values)
            self.assertIn((0, 1), values)
            self.assertTrue(consistent((0, 1)))
            self.assertFalse(consistent((1, 1)))

    def test_relational_residuation(self):
        from itertools import product

        points = (0, 1)
        triples = list(product(points, repeat=3))
        subsets = [set(), {0}, {1}, {0, 1}]
        for mask in range(1 << len(triples)):
            relation = {t for i, t in enumerate(triples) if mask & (1 << i)}
            for x, y, z in product(subsets, repeat=3):
                fusion = {c for a, b, c in relation if a in x and b in y}
                right = {a for a in points
                         if all(c in z for u, b, c in relation if u == a and b in y)}
                left = {b for b in points
                        if all(c in z for a, v, c in relation if a in x and v == b)}
                self.assertEqual(fusion <= z, x <= right)
                self.assertEqual(fusion <= z, y <= left)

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
