"""AT-28/29 mathematical regressions, preserved labels, dependencies and TeX.

These tests intentionally keep the three historical shared mathematical modules
used by AT-29 rather than copying their old labels into a second source.
"""
from __future__ import annotations

from collections import Counter
from pathlib import Path
from math import comb
import re
import unittest

ROOT = Path(__file__).resolve().parents[2]
AT = ROOT / "chapters" / "pl" / "algebraic_topology"
BOOK = ROOT / "books" / "pl" / "algebraic_topology.tex"
SHARED = ROOT / "shared" / "pl"
SHARED_FILES = (
    "slabe_twierdzenie_lefschetza.tex",
    "rozdmuchanie_punktu_normalna.tex",
    "rozdmuchanie_punktu_kohomologia.tex",
)


class AlgebraicTopologyTwentySevenTwentyEightAudit(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.paths = sorted(
            path for n in range(1, 30)
            for path in AT.glob(f"{n:02d}-*.tex")
        )
        cls.texts = {
            p.name[:2]: p.read_text(encoding="utf-8-sig")
            for p in cls.paths
        }
        cls.shared = {
            name: (SHARED / name).read_text(encoding="utf-8-sig")
            for name in SHARED_FILES
        }

    def test_book_includes_twenty_eight_canonical_chapters(self):
        self.assertEqual(
            set(self.texts), {f"{n:02d}" for n in range(1, 30)}
        )
        book = BOOK.read_text(encoding="utf-8-sig")
        for p in self.paths:
            with self.subTest(chapter=p.name[:2]):
                self.assertIn(
                    r"\input{../../chapters/pl/algebraic_topology/" +
                    p.name + "}", book
                )

    def test_preserve_labels_and_all_links_resolve(self):
        complete = "\n".join([*self.texts.values(), *self.shared.values()])
        labels = re.findall(r"\\label\s*\{([^}]+)\}", complete)
        self.assertEqual(
            len(labels), len(set(labels)), "label collision in current volume"
        )
        for key in ("28", "29"):
            with self.subTest(chapter=key):
                refs = set(re.findall(
                    r"\\(?:ref|eqref|pageref|autoref|nameref)\s*\{([^}]+)\}",
                    self.texts[key],
                ))
                self.assertFalse(refs - set(labels), refs - set(labels))
        for key, label in (
            ("28", "ch:xvi-szesc-operacji"),
            ("28", "thm:xvi-localization"),
            ("29", "ch:xvii-topologia-odmian"),
            ("29", "thm:xvii-blowup-general"),
        ):
            self.assertIn(r"\label{" + label + "}", self.texts[key])

    def test_shared_modules_are_canonical_and_guarded(self):
        chapter = self.texts["29"]
        for name in SHARED_FILES:
            self.assertIn(r"\input{../../shared/pl/" + name + "}", chapter)
            self.assertIn(r"\ifcsname ", self.shared[name])
            self.assertIn(r"\fi", self.shared[name])
        self.assertIn(
            r"\label{thm:xvii-weak-lefschetz}",
            self.shared["slabe_twierdzenie_lefschetza.tex"],
        )
        self.assertIn(
            r"\label{lem:xvii-exceptional}",
            self.shared["rozdmuchanie_punktu_normalna.tex"],
        )
        self.assertIn(
            r"\label{thm:xvii-blowup}",
            self.shared["rozdmuchanie_punktu_kohomologia.tex"],
        )

    def test_balanced_environments_in_chapters_and_shared(self):
        for name, source in (
            *[(f"AT-{k}", self.texts[k]) for k in ("28", "29")],
            *list(self.shared.items()),
        ):
            with self.subTest(file=name):
                opens = Counter(re.findall(r"\\begin\{([^}]+)\}", source))
                closes = Counter(re.findall(r"\\end\{([^}]+)\}", source))
                self.assertEqual(opens, closes)
                self.assertGreaterEqual(opens["proof"] + opens["przyklad"], 1)
        for k in ("28", "29"):
            self.assertGreaterEqual(
                len(re.findall(r"\\begin\{tikzpicture\}", self.texts[k])), 2
            )
            for command in ("includegraphics", "inputminted", "lstinputlisting"):
                self.assertNotRegex(
                    self.texts[k], r"\\" + command + r"\s*\{"
                )

    def test_ci_workflow_tracks_reviewed_pair_and_canonical_book(self):
        """Explicit requests replace routine chapter triggers, not audit scope."""
        name = "algebraic-topology-audit-ch27-28"
        workflow = (
            ROOT / ".github" / "workflows" / (name + ".yml")
        ).read_text(encoding="utf-8")
        block = re.search(
            r"^    paths:\n((?:      - [^\n]+\n)+)", workflow, re.M
        )
        self.assertIsNotNone(block)
        paths = {line.strip()[2:].strip("'\"")
                 for line in block[1].splitlines()}
        self.assertIn(f".github/ci-requests/{name}.json", paths)
        self.assertIn(f".github/workflows/{name}.yml", paths)
        self.assertIn("application/tests/test_topology_chapters_27_28.py", paths)
        self.assertRegex(workflow, r"(?m)^  workflow_dispatch:\s*$")
        self.assertIn(f"tools/validate_ci_request.py --workflow {name}", workflow)
        for number in ("28", "29"):
            self.assertNotIn(f"chapters/pl/algebraic_topology/{number}-*.tex", paths)
        self.assertNotIn("books/pl/algebraic_topology.tex", paths)
        for shared_file in SHARED_FILES:
            self.assertIn(f"shared/pl/{shared_file}", paths)
        inputs = re.findall(
            r"\\input\{\.\./\.\./chapters/pl/algebraic_topology/([^}]+)\}",
            workflow,
        )
        self.assertEqual(inputs, [p.name for p in self.paths])
        self.assertIn("algebraic_topology.tex > audit_at_27_28.tex", workflow)

    def test_derived_nearby_cycles_are_notated_as_cohomology_sheaves(self):
        """Rpsi is a derived functor, not a sheaf to derive again."""
        source = self.texts["28"]
        self.assertIn(r"(\mathcal H^q(R\psi_fk_X))_x", source)
        for obsolete in (
            r"R^q\psi_f", r"R^0\psi_f", r"R^1\psi_f",
            r"R^0\phi_f", r"R^1\phi_f",
        ):
            self.assertNotIn(obsolete, source)

    def test_polish_compound_words_are_preserved(self):
        """A global terminology replacement must not corrupt 'konsekwencje'."""
        self.assertIn("konsekwencje elementarnych rachunków",
                      self.texts["28"])
        self.assertIn("komórek wyprowadziliśmy konsekwencje kohomologiczne i homotopijne",
                      " ".join(self.texts["29"].split()))
        for chapter in ("28", "29"):
            self.assertNotIn("konciągi", self.texts[chapter])
            self.assertNotRegex(self.texts[chapter].lower(),
                                r"\binjektywn\w*")

    def test_fixed_math_commands_and_approved_polish(self):
        for k in ("28", "29"):
            src = self.texts[k]
            self.assertNotIn(r"\\mathcal", src)
            self.assertNotIn(r"f:X\\to Y", src)
            self.assertNotRegex(
                src.lower(),
                r"\btensorowan\w*|\bsekwencj\w*|\bseskwilini\w*",
            )

    def test_punctured_disk_derived_pushforward(self):
        chapter = self.texts["28"]
        self.assertIn(r"\label{prz:xvi-punctured-disc-audit}", chapter)
        self.assertIn(r"\label{fig:xvi-punctured-disc-audit}", chapter)
        # H^0(D)=k -> H^0(D*)=k is identity.
        # Therefore H^1(D,D*)=0, H^2(D,D*)=H^1(D*)=k.
        h0_disc = 1
        h0_punctured = 1
        restriction_rank = 1
        h1_punctured = 1
        self.assertEqual(h0_disc - restriction_rank, 0)
        self.assertEqual(h0_punctured - restriction_rank, 0)
        self.assertEqual(h1_punctured, 1)
        self.assertIn(r"i^!k_X\simeq k_Z[-2]", chapter)
        self.assertIn(r"(R^1j_*k_U)_0\cong k", chapter)

    def test_elliptic_blowup_betti_hodge_and_euler(self):
        chapter = self.texts["29"]
        self.assertIn(r"\label{prz:xvii-blowup-elliptic-audit}", chapter)
        self.assertIn(r"\label{fig:xvii-elliptic-blowup-audit}", chapter)
        # Genus of a smooth degree-3 plane curve.
        genus = (3 - 1) * (3 - 2) // 2
        self.assertEqual(genus, 1)
        # P^3 has one class in each even cohomological degree.
        base_b = [1, 0, 1, 0, 1, 0, 1]
        elliptic_b = [1, 2 * genus, 1]
        blow_b = [
            base_b[k] + (elliptic_b[k - 2] if 2 <= k <= 4 else 0)
            for k in range(7)
        ]
        self.assertEqual(blow_b, [1, 0, 2, 2, 2, 0, 1])
        self.assertEqual(sum((-1)**k * b for k, b in enumerate(blow_b)), 4)
        self.assertEqual(blow_b[3], 2)
        self.assertIn(r"h^{2,1}(\widetilde X)", chapter)
        self.assertIn(r"h^{1,2}(\widetilde X)", chapter)

    def test_integral_blowup_proof_has_all_four_steps(self):
        chapter = self.texts["29"]
        for phrase in (
            r"\pi_!\pi^*\alpha",
            r"\pi_*[\widetilde X]=[X]",
            r"j^*j_*\beta",
            r"\delta_E(p^*b)",
            r"\pi_{\mathrm{rel}}^*c=c'",
        ):
            self.assertIn(phrase, chapter)


    def test_at27_audited_functor_hypotheses_and_polish_terms(self):
        chapter = self.texts["28"]
        for fragment in (
            r"$f_*$ i $f_!$ są lewostronnie dokładne",
            "zachowują trójkąty wyróżnione",
            r"$X'=X\times_Y Y'$",
            r"$H^{n-q}(M;\operatorname{or}_M)$",
            r"$A\in D^b_c(X;k)$",
            r"R\psi_f A=i^*R\widetilde j_*\widetilde j^*A\in D^+(X_0;k).",
            r"Zakładamy, że $f$ ma w $x$ izolowany punkt krytyczny i $f(x)=0$.",
            "obiekt dualny w sensie Verdiera",
        ):
            with self.subTest(fragment=fragment):
                self.assertIn(fragment, " ".join(chapter.split()))
        self.assertNotRegex(chapter, r"\brezolwent\w*")
        self.assertNotIn("naturalną mapą", chapter)
        self.assertNotIn("nie muszą zachowywać krótkich ciągów dokładnych bez", chapter)

    def test_at27_stalk_localization_and_properness_regressions(self):
        # At U: 0 -> k -> k -> 0; at Z: 0 -> 0 -> k -> k -> 0.
        for site in ("open", "closed"):
            j = 1 if site == "open" else 0
            middle = 1
            quotient = 0 if site == "open" else 1
            self.assertEqual(j + quotient, middle)
        # Proper f: R -> R, x |-> x^2, finite fibres of ranks 0,1,2.
        fibre_ranks = {y: (0 if y < 0 else 1 if y == 0 else 2)
                       for y in (-3, -1, 0, 1, 3)}
        self.assertEqual(list(fibre_ranks.values()), [0, 0, 1, 2, 2])
        # Nonproper open j: (0,1) -> R: empty fibre at 0, but (j_*k)_0=k.
        fibre_at_boundary = 0
        direct_image_stalk = 1
        self.assertNotEqual(fibre_at_boundary, direct_image_stalk)
        # Poincare: H_c^1(R;k)=k dual to H^0(R;k)=k,
        # whereas H_c^0(R;k)=0 and H^1(R;k)=0.
        compact_support = {0: 0, 1: 1}
        ordinary = {0: 1, 1: 0}
        for q in (0, 1):
            self.assertEqual(compact_support[q], ordinary[1-q])
        self.assertIn(r"i^!k_X\simeq k_Z[-2]", self.texts["28"])


    def test_at28_self_contained_lefschetz_hodge_and_canonical_hypotheses(self):
        source = self.texts["29"]
        for snippet in (
            r"w którym składniki różnych stopni są ortogonalne",
            r"$[\Lambda,L]|_{V^k}=(n-k)\id_{V^k}$ dla każdego $k\in\Z$",
            r"$V^j=0$ dla $j\notin\{0,\ldots,2n\}$",
            r"Jeżeli wzór zachodzi dla $r$",
            r"Niech $X$ będzie niepustą zwartą zespoloną rozmaitością Kählerowską bez brzegu",
            r"P^k(X;\C)=\ker\bigl(L^{n-k+1}:H^k(X;\C) \to H^{2n-k+2}(X;\C)\bigr).",
            r"$b_{2j+1}(X)=\dim_\Q H^{2j+1}(X;\Q)$",
            r"$h^{p,q}(S)=\dim_\C H^{p,q}(S)$",
            r"Twierdzenie~\ref{thm:xvii-blowup} dla zwartej, spójnej zespolonej powierzchni $S$",
            r"$\pi$ ma stopień $+1$: dowolny punkt $X\setminus Z$ jest wartością regularną z jednym przeciwobrazem",
            r"Dla każdego $k\in\Z$ istnieje addytywny izomorfizm",
            r"niech $f:X\to Y$ będzie rzutowym morfizmem zespolonych odmian algebraicznych skończonego typu z niepustym, gładkim, czystowymiarowym źródłem $X$ wymiaru zespolonego $n\in\Z_{\ge0}$",
            r"Niech $f:X\to Y$ będzie rzutowym morfizmem zespolonych odmian algebraicznych skończonego typu, przy czym $X$ jest niepusta, gładka i czystowymiarowa wymiaru zespolonego $n\in\Z_{\ge0}$",
            r"Po zastosowaniu funktora kohomologii perwersyjnej \({}^p\!H^{-\ell}\) otrzymujemy izomorfizmy snopów perwersyjnych na $Y$:",
        ):
            with self.subTest(snippet=snippet):
                self.assertIn(snippet, " ".join(source.split()))
        self.assertNotIn("Obracając go działaniem", source)
        self.assertNotIn("dla właściwych map algebraicznych", source)


    def test_shared_module_completeness_regressions(self):
        # Structural regression checks only; mathematical validation is separate.
        weak = " ".join(self.shared["slabe_twierdzenie_lefschetza.tex"].split())
        for snippet in (
            "przecinającą $X$ transwersalnie",
            "niepustym przekrojem schematowym",
            r"$i_*\colon\pi_j(Y^{\mathrm{an}},y_0)\to\pi_j(X^{\mathrm{an}},i(y_0))$",
            r"para $(X^{\mathrm{an}},Y^{\mathrm{an}})$",
            "zbioru z punktem wyróżnionym",
        ):
            self.assertIn(snippet, weak)
        self.assertLess(weak.index("składowej drogowej:"), weak.index("Ustalmy $y_0"))
        normal = " ".join(self.shared["rozdmuchanie_punktu_normalna.tex"].split())
        for snippet in (
            r"$N_{E/\widetilde S}=(T\widetilde S)|_E/TE$",
            r"$\mathcal I_E/\mathcal I_E^2$",
            r"$\partial/\partial x=v\,\partial/\partial y$",
            r"$[y]=v[x]$",
            r"$\langle c_1(N_{E/\widetilde S}),[E]\rangle",
        ):
            self.assertIn(snippet, normal)
        cohom = " ".join(self.shared["rozdmuchanie_punktu_kohomologia.tex"].split())
        for snippet in (
            "otwarte pokrycia uzyskane przez pogrubienie",
            r"$H^2(\widetilde S,\widetilde S\setminus E;\mathbb Z)$",
            r"$(0,-\eta)$",
            r"$\deg\pi=+1$",
            r"$\langle e\smile e,[\widetilde S]\rangle",
            r"$Q_{\widetilde S}\cong Q_S\oplus(-1)$",
        ):
            self.assertIn(snippet, cohom)

    def test_at29_no_literal_newline_artifacts_in_prose(self):
        source = self.texts["29"]
        self.assertNotIn(r"na\nprzecięciach", source)
        self.assertNotIn(r"której\niloczyn", source)
        self.assertIn("na przecięciach potrójnych", " ".join(source.split()))
        self.assertIn("której iloczyn kapowy", " ".join(source.split()))

    def test_at28_sl2_lefschetz_chain_commutators(self):
        # In an orthonormal primitive chain of length s+1 (s=n-m),
        # L(e_r) = sqrt((r+1)(s-r)) e_(r+1), Lambda=L*.
        # This independently checks [Lambda,L]=(n-k)I on degree k=m+2r.
        for n in range(0, 13):
            for m in range(0, n+1):
                length = n - m
                for r in range(length+1):
                    raise_square = (r+1)*(length-r) if r < length else 0
                    lower_square = r*(length-r+1) if r else 0
                    self.assertEqual(raise_square-lower_square, n-(m+2*r))
                    k = m + 2*r
                    if k <= n:
                        target_r = r + n - k
                        self.assertEqual(target_r, length-r)
                        self.assertTrue(0 <= target_r <= length)

    def test_at28_intersection_signatures_and_elliptic_blowup(self):
        # P2 has positive pairing (1), its blowup has diag(1,-1).
        H = (1, 0)
        E = (0, 1)
        q_blowup = ((1, 0), (0, -1))
        def pairing(matrix, u, v):
            return sum(u[i] * matrix[i][j] * v[j]
                       for i in range(len(u)) for j in range(len(v)))
        self.assertEqual(pairing(q_blowup, H, H), 1)
        self.assertEqual(pairing(q_blowup, E, E), -1)
        self.assertEqual(pairing(q_blowup, H, E), 0)
        # P1xP1 has hyperbolic form Q=[[0,1],[1,0]]:
        # (1,1) and (1,-1) are orthogonal with signs +,-.
        hyperbolic = ((0, 1), (1, 0))
        u, v = (1, 1), (1, -1)
        self.assertGreater(pairing(hyperbolic, u, u), 0)
        self.assertLess(pairing(hyperbolic, v, v), 0)
        self.assertEqual(pairing(hyperbolic, u, v), 0)
        for g in range(0, 8):
            b = [1, 0, 2, 2*g, 2, 0, 1]
            euler = sum((-1)**j * bj for j,bj in enumerate(b))
            self.assertEqual(euler, 6-2*g)
        self.assertEqual(6-2*1,4)


if __name__ == "__main__":
    unittest.main()
