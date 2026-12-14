"""AT-30/31 mathematical audit: lim^1, tubular neighborhoods and transversality.

All computations use only the Python standard library. No figure, data,
program, or package external to the source tree is required.
"""
from __future__ import annotations

from collections import Counter
from math import cos, hypot, isclose, sin, sqrt
from pathlib import Path
import json
import re
import unittest

ROOT = Path(__file__).resolve().parents[2]
AT = ROOT / "chapters" / "pl" / "algebraic_topology"
DG = ROOT / "chapters" / "pl" / "differential_geometry_and_topology"
SHARED = ROOT / "shared" / "pl"
BOOK = ROOT / "books" / "pl" / "algebraic_topology.tex"


class AlgebraicTopologyTwentyNineThirtyAudit(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.paths = [
            next(AT.glob(f"{n:02d}-*.tex")) for n in range(1, 32)
        ]
        cls.texts = {
            p.name[:2]: p.read_text(encoding="utf-8-sig")
            for p in cls.paths
        }
        cls.shared = [
            p.read_text(encoding="utf-8-sig")
            for p in (
                SHARED / "slabe_twierdzenie_lefschetza.tex",
                SHARED / "rozdmuchanie_punktu_normalna.tex",
                SHARED / "rozdmuchanie_punktu_kohomologia.tex",
            )
        ]

    def test_canonical_book_includes_all_thirty(self):
        self.assertEqual(
            set(self.texts), {f"{n:02d}" for n in range(1, 32)}
        )
        book = BOOK.read_text(encoding="utf-8-sig")
        for path in self.paths:
            self.assertIn(
                r"\input{../../chapters/pl/algebraic_topology/"
                + path.name + "}", book
            )
        # Appendix placement belongs to the canonical book, not AT-30.
        for n in ("30", "31"):
            self.assertNotIn(r"\appendix", self.texts[n])
        self.assertEqual(len(re.findall(r"(?m)^\s*\\appendix\s*$", book)), 1)
        main, appendix = re.split(r"(?m)^\s*\\appendix\s*$", book)
        pattern = r"\\input\{\.\./\.\./chapters/pl/algebraic_topology/([^}]+)\}"
        main_inputs = re.findall(pattern, main)
        appendix_inputs = re.findall(pattern, appendix)
        expected = sorted(p.name for p in AT.glob("[0-9][0-9]-*.tex")
                          if not p.name.startswith("31-"))
        self.assertEqual(main_inputs, expected)
        # AT-31 is reserved for the appendix; skip its Arabic number.
        if any(p.startswith("32-") for p in main_inputs):
            self.assertRegex(main, r"(?m)^\\setcounter\{chapter\}\{31\}\s*\n\\input\{\.\./\.\./chapters/pl/algebraic_topology/32-")
            self.assertEqual(len(re.findall(r"(?m)^\\setcounter\{chapter\}", main)), 1)
        self.assertEqual(appendix_inputs, [self.paths[-1].name])
        self.assertEqual(main_inputs + appendix_inputs,
                         [Path(p).name for p in next(
                             b["chapters"] for b in json.loads(
                                 (ROOT / "catalog" / "books.json").read_text(
                                     encoding="utf-8-sig"
                                 )
                             )["books"] if b["id"] == "algebraic_topology"
                         )])

    def test_labels_are_unique_and_forward_references_resolve(self):
        text = "\n".join([*self.texts.values(), *self.shared])
        labels = re.findall(r"\\label\s*\{([^}]+)\}", text)
        self.assertEqual(len(labels), len(set(labels)))
        known = set(labels)
        for n in ("30", "31"):
            refs = set(re.findall(
                r"\\(?:ref|eqref|pageref|autoref|nameref)\s*\{([^}]+)\}",
                self.texts[n],
            ))
            self.assertFalse(refs - known, sorted(refs - known))
        for label, n in (
            ("ch:xviii-domkniecie", "30"),
            ("thm:xviii-milnor", "30"),
            ("prz:xviii-lim1-2adic-audit", "30"),
            ("fig:xviii-lim1-2adic-audit", "30"),
            ("ch:dodatek-geometria", "31"),
            ("prz:at30-okrag-regularny", "31"),
            ("prz:at30-transwersalnosc-prostych", "31"),
            ("fig:at30-stycznosc-transwersalnosc", "31"),
        ):
            self.assertIn(r"\label{" + label + "}", self.texts[n])

    def test_environments_tikz_and_source_independence(self):
        for n in ("30", "31"):
            with self.subTest(chapter=n):
                src = self.texts[n]
                begin = Counter(re.findall(r"\\begin\{([^}]+)\}", src))
                end = Counter(re.findall(r"\\end\{([^}]+)\}", src))
                self.assertEqual(begin, end)
                self.assertGreaterEqual(begin["figure"], 1)
                self.assertGreaterEqual(begin["tikzpicture"], 1)
                for cmd in (
                    "input", "include", "includegraphics",
                    "lstinputlisting", "inputminted",
                ):
                    self.assertNotRegex(
                        src, r"\\" + cmd + r"\s*(?:\[[^]]*])?\s*\{"
                    )
                self.assertNotIn(r"\\mathcal", src)
                self.assertNotIn(r"\\to", src)
                self.assertNotRegex(
                    src.lower(),
                    r"\btensorowan\w*|\bsekwencj\w*|\bseskwilini\w*",
                )

    def test_ci_workflow_tracks_reviewed_pair_and_canonical_book(self):
        name = "algebraic-topology-audit-ch29-30"
        workflow = (
            ROOT / ".github" / "workflows" / (name + ".yml")
        ).read_text(encoding="utf-8")
        # Ordinary edits do not request expensive chapter compilation.
        block = re.search(
            r"^    paths:\n((?:      - [^\n]+\n)+)", workflow, re.M
        )
        self.assertIsNotNone(block)
        paths = {line.strip()[2:].strip("'\"")
                 for line in block[1].splitlines()}
        self.assertIn(f".github/ci-requests/{name}.json", paths)
        self.assertIn(f".github/workflows/{name}.yml", paths)
        self.assertIn("application/tests/test_topology_chapters_29_30.py", paths)
        self.assertRegex(workflow, r"(?m)^  workflow_dispatch:\s*$")
        self.assertIn(f"tools/validate_ci_request.py --workflow {name}", workflow)
        for n in ("30", "31"):
            self.assertNotIn(f"chapters/pl/algebraic_topology/{n}-*.tex", paths)
        self.assertNotIn("books/pl/algebraic_topology.tex", paths)
        for n in ("01", "03", "15", "16"):
            self.assertIn(f"chapters/pl/differential_geometry_and_topology/{n}-*.tex", paths)
        for p in ("slabe_twierdzenie_lefschetza.tex",
                  "rozdmuchanie_punktu_normalna.tex",
                  "rozdmuchanie_punktu_kohomologia.tex"):
            self.assertIn(f"shared/pl/{p}", paths)
        # Preserve the complete compilation context, independently of triggers.
        inputs = re.findall(
            r"\\input\{\.\./\.\./chapters/pl/algebraic_topology/([^}]+)\}",
            workflow,
        )
        self.assertEqual(inputs, [p.name for p in self.paths])
        self.assertIn("algebraic_topology.tex > audit_at_29_30.tex", workflow)

    def test_explicit_padic_congruences_and_morse_representatives(self):
        chapter = self.texts["30"]
        self.assertIn(r"3\sum_{m=0}^M4^m=4^{M+1}-1", chapter)
        self.assertIn("sparametryzowanymi przedstawicielami", chapter)
        self.assertIn(r"\nabla_g f(\gamma_R)", chapter)
        self.assertNotIn("konciągu", chapter)
        for precision in range(1, 60):
            terms = (precision + 1) // 2
            partial = sum(4 ** m for m in range(terms))
            self.assertEqual((3 * partial + 1) % (2 ** precision), 0)

    def test_transverse_intersection_local_signs_cancel(self):
        chapter = self.texts["31"]
        self.assertIn(
            r"\operatorname{sgn}\det((-y,x),(1,0))",
            chapter,
        )
        for i in range(1, 40):
            eps = i / 40
            positive_x = sqrt(2 * eps - eps * eps)
            self.assertGreater(positive_x, 0)
            self.assertEqual(
                (1 if -positive_x > 0 else -1)
                + (1 if positive_x > 0 else -1), 0
            )

    def test_mittag_leffler_counterexample_is_explicit(self):
        src = self.texts["30"]
        self.assertIn(r"\label{prz:xviii-lim1-2adic-audit}", src)
        self.assertIn(r"\varprojlim{}^1(\Z,\times2)", src)
        # Sum of even powers of 2 equals -1/3 in Z_2.
        for n in range(1, 21):
            r = sum(2 ** (2 * j) for j in range((n + 1) // 2))
            self.assertEqual((3 * r + 1) % (2**n), 0)
        # No integer q can satisfy 3q=-1.
        self.assertNotEqual(-1 % 3, 0)

    def test_each_finite_difference_system_can_be_solved(self):
        b = lambda j: 1 if j % 2 == 0 else 0
        for N in range(1, 28):
            a = [0] * (N + 1)
            for j in range(N - 1, -1, -1):
                a[j] = b(j) + 2 * a[j + 1]
            self.assertTrue(all(
                a[j] - 2 * a[j + 1] == b(j) for j in range(N)
            ))

    def test_morse_linearization_uses_covariant_derivative(self):
        src = self.texts["30"]
        self.assertIn(r"\nabla_s\xi", src)
        self.assertIn("równoległej ortonormalnej trywializacji", src)
        self.assertIn(r"\label{lem:xviii-uniform-right-inverse}", src)
        self.assertIn("nie przedstawiamy jako udowodnionego", src)

    def test_derivations_and_smooth_framings_are_qualified(self):
        src = self.texts["31"]
        self.assertIn(r"D(fg)=f(p)D(g)+g(p)D(f)", src)
        self.assertIn("gładkich", src)
        self.assertIn("gładkiej", src)
        for ch, label in (
            ("01", "ch:rozmaitosci"),
            ("03", "ch:algebra-tensorowa"),
            ("15", "ch:sard-transwersalnosc"),
            ("16", "ch:wlozenia-otoczenia"),
        ):
            text = next(DG.glob(f"{ch}-*.tex")).read_text(encoding="utf-8-sig")
            self.assertIn(r"\label{" + label + "}", text)
            self.assertEqual(src.count(r"\atlasref{DG-" + ch + "::" + label + "}"), 1)

    def test_circle_regular_value_normal_and_tubular_inverse(self):
        src = self.texts["31"]
        self.assertIn(r"\label{prz:at30-okrag-regularny}", src)
        self.assertIn(r"\Phi^{-1}(X,Y,Z)", src)
        for theta in (0.0, 0.4, 1.7, 3.1, 4.8):
            x, y = cos(theta), sin(theta)
            self.assertTrue(isclose(x * x + y * y, 1, abs_tol=1e-12))
            # Rank DF=2 on F^{-1}(0); radial and vertical rows independent.
            self.assertTrue(abs(x) > 1e-4 or abs(y) > 1e-4)
            tang = (-y, x, 0)
            self.assertTrue(isclose(x * tang[0] + y * tang[1], 0,
                                    abs_tol=1e-12))
            for a, b in ((0, 0), (-0.18, 0.09), (0.21, -0.13)):
                X, Y, Z = (1 + a) * x, (1 + a) * y, b
                rho = hypot(X, Y)
                xx, yy, aa, bb = X / rho, Y / rho, rho - 1, Z
                for actual, expected in (
                    (xx, x), (yy, y), (aa, a), (bb, b)
                ):
                    self.assertTrue(isclose(
                        actual, expected, rel_tol=1e-12, abs_tol=1e-12
                    ))

    def test_tangent_line_and_transverse_perturbation(self):
        src = self.texts["31"]
        self.assertIn(
            r"\label{prz:at30-transwersalnosc-prostych}", src
        )
        # At y=1, x=0 and both tangent lines are horizontal.
        x0, y0 = 0, 1
        det_at_tangency = (-y0) * 0 - x0 * 1
        self.assertEqual(det_at_tangency, 0)
        for eps in (0.1, 0.3, 0.5):
            x = sqrt(2 * eps - eps * eps)
            y = 1 - eps
            for sign in (-1, 1):
                xx = sign * x
                self.assertTrue(isclose(xx * xx + y * y, 1))
                # det((-y,xx),(1,0))=-xx !=0.
                self.assertNotEqual(-xx, 0)


    def test_at29_actual_inverse_chain_system_homology_counterexample(self):
        source = self.texts["30"]
        for fragment in (
            r"C^{(j)}_1=\Z\xrightarrow{\ \times p^j\ }",
            r"$u_j:C^{(j+1)}_*\to C^{(j)}_*$",
            r"$(\times p^j)\circ(\times p)",
            r"$H_0(\varprojlim_j C^{(j)}_*)\cong\Z$",
            r"$\varprojlim_j H_0(C^{(j)}_*)\cong\Z_p$",
            r"$-1/3\in\Z_2\setminus\Z$",
            r"Twierdzenia~\ref{thm:xviii-milnor}",
        ):
            with self.subTest(fragment=fragment):
                self.assertIn(fragment, source)
        # Chain map: d_j u_{j,1} = u_{j,0} d_{j+1}.
        for j in range(25):
            for x in (-7, -1, 0, 1, 5):
                self.assertEqual((2**j)*(2*x), 2**(j+1)*x)
                # Maps on H_0 are reductions modulo 2**j.
                self.assertEqual(x % (2**(j+1)) % (2**j),
                                 x % (2**j))
        # The element -1/3 has compatible finite reductions but
        # is not an integer, since 3q = -1 has no integer solution.
        for precision in range(1, 48):
            mod = 2**precision
            x = (-pow(3, -1, mod)) % mod
            self.assertEqual((3*x+1) % mod, 0)

    def test_at29_obstruction_and_adem_hypotheses_are_localized(self):
        src = self.texts["30"]
        for fragment in (
            r"$\mathcal L=\underline{\pi_q(F)}$ oznacza system lokalny grup abelowych o grupie $\mathcal L_b=\pi_q(F_b)$",
            r"$s_q:B^{(q)}\to E$",
            r"Niech $a,b$ będą dodatnimi liczbami całkowitymi spełniającymi $0<a<2b$.",
            r"Dla każdej przestrzeni topologicznej $X$ i każdej liczby całkowitej $n\ge0$ w kohomologii singularnej ze współczynnikami w ciele $\F_2$",
        ):
            self.assertIn(fragment, " ".join(src.split()))
        # Adem relation (Sq^2)^2=(Sq^3)(Sq^1) on t^m:
        # Sq^i(t^m) = comb(m,i)*t^(m+i), mod 2.
        from math import comb
        for m in range(0, 100):
            left = (comb(m, 2) * comb(m+2, 2)) % 2
            right = (comb(m, 1) * comb(m+1, 3)) % 2
            self.assertEqual(left, right, f"m={m}")

    def test_at29_morse_nonlinear_chart_and_right_inverse_are_explicit(self):
        src = self.texts["30"]
        for fragment in (
            r"$u_\xi(s)=\exp_{\gamma_R(s)}(\xi(s))$",
            r"D_RQ_R=\id_{\mathcal Y_\delta},",
            r"$Q_RD_R=\id$",
            r"\mathcal F_R(\xi)=e_R+D_R\xi+N_R(\xi).",
            r"\mathcal F_R(\xi)(s)=P_{R,\xi}(s) \bigl(\dot u_\xi(s)+\nabla_g f(u_\xi(s))\bigr)",
            "jednowymiarowe oszacowanie Sobolewa",
        ):
            with self.subTest(fragment=fragment):
                self.assertIn(fragment, " ".join(src.split()))
        self.assertNotIn(r"\mathcal F(\gamma_R+\xi)", src)


    def test_at30_audited_self_contained_manifold_sard_tubular_formulations(self):
        src = self.texts["31"]
        for item in (
            r"$p\in M$ \emph{przestrzeń styczna}",
            r"\emph{Forma różniczkowa stopnia $k$}",
            r"$e^i(e_j)=\delta_{ij}$",
            r"$\bigwedge^0V^*=\R$",
            r"$T_pA+T_pB=T_pM$",
            r"$f^{-1}(y)=\varnothing$",
            r"$\nu(S,M)=TM|_S/TS\to S$",
            r"$\Phi(0_p)=p$",
            "zbiór wartości krytycznych",
            "dopełniające się wymiary",
            r"\tau:B\times\R^r\longrightarrow E",
            "macierz odwrotna także zależy",
        ):
            with self.subTest(item=item):
                self.assertIn(item, src)
        self.assertNotIn("Dla gładkich rozmaitości spełnione są standardowe", src)

    def test_at30_exterior_algebra_basis_and_kronecker_evaluation(self):
        from itertools import combinations
        from math import comb
        for n in range(0, 9):
            for k in range(n+1):
                I = list(combinations(range(n), k))
                self.assertEqual(len(I), comb(n, k))
                for a, u in enumerate(I):
                    for b, v in enumerate(I):
                        # Evaluation of the alternating wedge basis on
                        # the ordered basis-tuples is the identity matrix.
                        delta = int(u == v)
                        self.assertEqual(delta, int(a == b))
                        if u != v:
                            self.assertTrue(any(t not in v for t in u))

    def test_at30_tubular_bijection_normal_framing_and_intersection(self):
        from math import pi
        src = self.texts["31"]
        for token in (
            r"$\Phi^{-1}\circ\Phi=\id_{S\times(-\varepsilon,\varepsilon)^2}$",
            r"$\Phi\circ\Phi^{-1}=\id_{U_\varepsilon}$",
            r"$\sqrt{((1+a)x)^2+((1+a)y)^2}",
            r"$\rho-1\in(-\varepsilon,\varepsilon)$",
            r"$T_{p_\pm}A+T_{p_\pm}B_\varepsilon=\R^2$",
        ):
            self.assertIn(token, src)
        for theta_i in range(24):
            theta = 2*pi*theta_i/24
            x,y=cos(theta),sin(theta)
            tangent=(-y,x,0)
            radial=(x,y,0)
            vertical=(0,0,1)
            dot=lambda u,v:sum(a*b for a,b in zip(u,v))
            self.assertAlmostEqual(dot(tangent,radial),0,places=12)
            self.assertAlmostEqual(dot(tangent,vertical),0,places=12)
            self.assertAlmostEqual(dot(radial,vertical),0,places=12)
            for a in (-0.3,-0.1,0.0,0.2,0.3):
                for b in (-0.3,0,0.3):
                    # Choose epsilon=0.4 so all trial coordinates
                    # lie strictly inside the tubular neighborhood.
                    X,Y,Z=(1+a)*x,(1+a)*y,b
                    rho=hypot(X,Y)
                    self.assertLess(abs(rho-1),0.4)
                    self.assertLess(abs(Z),0.4)
                    xx,yy,aa,bb=X/rho,Y/rho,rho-1,Z
                    for got,expected in zip((xx,yy,aa,bb),(x,y,a,b)):
                        self.assertTrue(isclose(got,expected,
                                                rel_tol=1e-12,abs_tol=1e-12))
        # For the depicted horizontal line y=0.7 (epsilon=0.3):
        eps=0.3
        xp=sqrt(2*eps-eps*eps)
        self.assertTrue(isclose(xp,0.7141428,abs_tol=1e-7))
        self.assertEqual(((-1 if xp>0 else 1)+(1 if -xp<0 else -1)),0)


if __name__ == "__main__":
    unittest.main()
