"""AT-20/21 rigorous audit regressions: Lefschetz, Morse compactification.

Keep original labels, compare dependency chain and cross-volume references,
check actual matrix and explicit ODE/Green calculations. The independent
LaTeX workflow with reference stabilization validates the PDF and diagrams.
"""
from __future__ import annotations

from collections import Counter
from math import atan, cos, exp, sin, pi, sqrt
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[2]
AT = ROOT / "chapters" / "pl" / "algebraic_topology"
DG = ROOT / "chapters" / "pl" / "differential_geometry_and_topology"
BOOK = ROOT / "books" / "pl" / "algebraic_topology.tex"


class TopologyNineteenTwentyAudit(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.files = sorted(AT.glob("0[1-9]-*.tex")) + sorted(
            f for n in range(10, 22)
            for f in AT.glob(f"{n:02d}-*.tex")
        )
        cls.texts = {
            f.name[:2]: f.read_text(encoding="utf-8-sig")
            for f in cls.files
        }

    def test_canonical_book_loads_all_twenty_chapters(self):
        self.assertEqual(
            set(self.texts), {f"{i:02d}" for i in range(1, 22)}
        )
        book = BOOK.read_text(encoding="utf-8-sig")
        for file in self.files:
            with self.subTest(file=file.name):
                self.assertIn(
                    r"\input{../../chapters/pl/algebraic_topology/"
                    + file.name + "}", book
                )

    def test_historical_labels_survive_with_no_duplicates(self):
        historical = {
            "20": (
                "ch:lefschetz-v10", "lem:hopf-trace-v10",
                "thm:lefschetz-v10", "def:fixed-index-v10",
                "thm:lefschetz-hopf-v10",
            ),
            "21": (
                "ch:morse-analytic-v11",
                "lem:morse-energy-analytic-v11",
                "lem:morse-transit-v11", "def:broken-morse-v11",
                "thm:morse-broken-compact-v11",
                "cor:morse-rigid-finite-v11",
                "lem:morse-exponential-v11",
                "thm:morse-gluing-v11", "prop:morse-d2-analytic-v11",
            ),
        }
        for ch, labels in historical.items():
            for label in labels:
                with self.subTest(ch=ch, label=label):
                    self.assertEqual(
                        self.texts[ch].count(r"\label{" + label + "}"), 1
                    )
        all_labels = re.findall(
            r"\\label\s*\{([^}]+)\}", "\n".join(self.texts.values())
        )
        self.assertEqual(len(all_labels), len(set(all_labels)))

    def test_at20_and_21_references_resolve_with_actual_dependencies(self):
        labels = set(re.findall(
            r"\\label\s*\{([^}]+)\}", "\n".join(self.texts.values())
        ))
        # AT-20 section 7 explicitly points forward to the canonical
        # vector-field treatment in AT-22. Resolve those labels in the
        # actual master, not via a hard-coded exception for missing refs.
        target = AT / "22-indeks-pol-wektorowych-i-twierdzenie-poincarego-hopfa-z-brzegi.tex"
        self.assertIn(
            r"\input{../../chapters/pl/algebraic_topology/" + target.name + "}",
            BOOK.read_text(encoding="utf-8-sig"),
        )
        target_labels = re.findall(
            r"\\label\s*\{([^}]+)\}", target.read_text(encoding="utf-8-sig")
        )
        forward = {"lem:field-fixed-v11", "cor:PH-closed-v11"}
        for label in forward:
            self.assertEqual(target_labels.count(label), 1)
            self.assertNotIn(label, labels)
        for ch in ("20", "21"):
            refs = re.findall(
                r"\\(?:ref|eqref|autoref|pageref|nameref)\s*\{([^}]+)\}",
                self.texts[ch],
            )
            self.assertGreaterEqual(len(refs), 3)
            if ch == "20":
                self.assertTrue(forward.issubset(refs))
            self.assertEqual(set(refs) - (labels | (forward if ch == "20" else set())), set())

    def test_diagrams_and_environments_are_independent(self):
        for ch in ("20", "21"):
            source = self.texts[ch]
            self.assertEqual(
                Counter(re.findall(r"\\begin\{([^}]+)\}", source)),
                Counter(re.findall(r"\\end\{([^}]+)\}", source)),
            )
            self.assertGreaterEqual(
                source.count(r"\begin{tikzpicture}"), 2
            )
            for command in (
                "includegraphics", "input", "include",
                "lstinputlisting", "inputminted",
            ):
                self.assertNotRegex(
                    source, r"\\" + command + r"\s*\{"
                )

    def test_reference_closure_and_environment_nesting(self):
        """Reject dangling refs and mismatched nested LaTeX environments."""
        for ch in ("20", "21"):
            src = self.texts[ch]
            with self.subTest(chapter=ch):
                starts = re.findall(
                    r"\\(?:ref|eqref|autoref|pageref|nameref)\s*\{",
                    src,
                )
                closed = re.findall(
                    r"\\(?:ref|eqref|autoref|pageref|nameref)\s*\{[^{}\n]+\}",
                    src,
                )
                self.assertEqual(len(starts), len(closed))
                self.assertEqual(
                    src.count(r"\begin{"),
                    src.count(r"\end{"),
                )
                stack = []
                for match in re.finditer(
                    r"\\(begin|end)\{([^{}]+)\}", src
                ):
                    kind, name = match.groups()
                    if kind == "begin":
                        stack.append(name)
                    else:
                        self.assertTrue(stack, f"Closing {name} without open")
                        self.assertEqual(stack.pop(), name)
                self.assertFalse(stack, f"Unclosed environments: {stack}")

    def test_correct_polish_mathematical_terms(self):
        for ch in ("20", "21"):
            self.assertNotRegex(
                self.texts[ch].lower(),
                r"\btensorowan\w*|\btensorowali\w*"
                r"|\bsekwencj\w*|\binjekcj\w*",
            )

    def test_real_dg_exterior_power_and_morse_sources(self):
        tensor_source = (
            DG / "03-algebra-tensorowa-i-zewnetrzna.tex"
        ).read_text(encoding="utf-8-sig")
        morse_source = (
            DG / "18-teoria-morse-a-punkty-krytyczne-uchwyty-i-przeplyw.tex"
        ).read_text(encoding="utf-8-sig")
        for label in ("thm:potega-zewn-operatora", "thm:minory-lambda"):
            self.assertIn(r"\label{" + label + "}", tensor_source)
            self.assertIn(label, self.texts["20"])
        self.assertIn(r"\label{ch:teoria-morsea}", morse_source)
        self.assertEqual(self.texts["21"].count(r"\atlasref{DG-18::ch:teoria-morsea}"), 1)

    def test_lefschetz_torus_two_fixed_points_and_indices(self):
        ch = self.texts["20"]
        self.assertIn(r"\label{prz:lefschetz-torus-dwa-indeksy}", ch)
        self.assertIn(r"\label{fig:lefschetz-torus-dwa-indeksy}", ch)
        A = ((2, 1), (1, 0))
        det_A = A[0][0]*A[1][1] - A[0][1]*A[1][0]
        trace_A = A[0][0] + A[1][1]
        det_I_minus_A = (
            (1-A[0][0])*(1-A[1][1]) - A[0][1]*A[1][0]
        )
        self.assertEqual((det_A, trace_A, det_I_minus_A), (-1, 2, -2))
        self.assertEqual(1 - trace_A + det_A, det_I_minus_A)
        fixed = ((0, 0), (0.5, 0.5))
        for x, y in fixed:
            with self.subTest(x=x, y=y):
                self.assertEqual((A[0][0]-1)*x + A[0][1]*y, int(
                    (A[0][0]-1)*x + A[0][1]*y
                ))
                self.assertEqual(A[1][0]*x + (A[1][1]-1)*y, int(
                    A[1][0]*x + (A[1][1]-1)*y
                ))
        # Same parity of (m+n,m-n) means index exactly 2 in Z².
        self.assertEqual(
            {(m+n) % 2 == (m-n) % 2
             for m in range(-4, 5) for n in range(-4, 5)},
            {True},
        )
        self.assertEqual(sum([-1, -1]), det_I_minus_A)

    def test_lefschetz_index_chart_and_self_contained_statements(self):
        """Guard local-index definition, its coordinate domain and proper wording."""
        src = self.texts["20"]
        for fragment in (
            r"Niech $X$ będzie skończonym kompleksem CW.",
            r"$\varphi(p)=0$",
            r"$B=B(0,\varepsilon)\subset\R^n$",
            r"$f(\varphi^{-1}(\overline B))\subseteq U$",
            r"jedynym punktem stałym w $\varphi^{-1}(\overline B)$",
            r"$F=\varphi\circ f\circ\varphi^{-1}|_{\overline B}$",
            r"Niech $M$ będzie gładką rozmaitością bez brzegu",
            r"$\operatorname{ind}_p(f)$ jest niezależny",
            r"Określamy $f_A:T^d\to T^d$ przez $[x]\mapsto[Ax]$",
        ):
            with self.subTest(fragment=fragment):
                self.assertIn(fragment, src)
        self.assertNotIn("Iteracja XI:", src)
        self.assertNotRegex(
            src,
            r"\bdla map między\b|\bbędzie mapą\b",
        )

    def test_morse_gluing_statements_are_self_contained(self):
        """All key assertions explicitly quantify their objects and flow data."""
        source = self.texts["21"]
        for fragment in (
            r"$X=-\operatorname{grad}_g f$",
            r"$a,b\in\R$ z $a<b$",
            r"$U\subseteq M$",
            r"$\operatorname{Crit}(f)$ oraz $K=M\setminus U$",
            r"$p,q\in\operatorname{Crit}(f)$",
            r"$\ell\ge1$",
            r"$\mathcal M(p,q)=(W^u(p)\cap W^s(q))/\R$",
            r"niesparametryzowanych trajektorii",
            r"$p,q,r\in\operatorname{Crit}(f)$",
            r"którego punkty na wszystkich wybranych poziomach zbiegają do punktów pewnej trajektorii łamanej",
            r"normalizację czasu i długości szyjki",
        ):
            with self.subTest(fragment=fragment):
                self.assertIn(fragment, " ".join(source.split()))
        # A chart is "mapa"; an algebraic mapping is "odwzorowanie".
        # Exempt only the verified chart contexts in this chapter.
        chart_contexts = (
            "pochodnych wszystkich rzędów w lokalnych mapach",
            "graniczne leżą w dziedzinach tych map. ponadto wartości $f$ na kolejnych",
            "wybrać skończenie wiele podprzedziałów i map współrzędnych",
            "że metryka jest euklidesowa w mapie morse'a.",
            "jeśli $k=n-\\lambda(q)>0$, wybieramy mapę lokalną",
            "odjęcia od pola w mapie jego części liniowej w zerze.",
            "$b=\\{z\\in\\r^n:\\|z\\|\\le\\rho\\}$ leżała w obrazie mapy.",
            "wybieramy gładką mapę przy $q$ o współrzędnych",
            "się transwersalnie w $q$; różniczkę mapy w $q$",
            "przepływu w mapie na przedziale $[0,t]$ z danymi",
            "wybieramy mapy na sferach wokół $\\theta_0,\\omega_0$,",
            "mapy iloczynowej. oznaczmy przez $f_t:k\\to",
            "w tych mapach. z reguły łańcuchowej i zbieżności",
            "przy sferze $s^0$ lokalna mapa ma wartości w $\\r^0$;",
            "normalizację czasu i długości szyjki oraz lokalną mapę",
            "rozmaitości do wektorów bez wskazania takiej mapy;",
            "załóżmy, że w wybranych mapach szukamy rozwiązania",
        )
        checked = source.lower()
        for context in chart_contexts:
            self.assertEqual(checked.count(context), 1, context)
            checked = checked.replace(context, "", 1)
        self.assertNotRegex(
            checked,
            r"\bmap(?:a|y|ę|ą|ie|ach|ami|om)?\b"
            r"|\bsekwencj\w*|\btensorowan\w*",
        )
        self.assertNotIn(
            "Rozdział do wstawienia do głównego skryptu", source
        )

    def test_scalar_hyperbolic_green_inverse_is_uniform(self):
        ch = self.texts["21"]
        self.assertIn(r"\label{lem:morse-scalar-green}", ch)
        for lam in (-4.0, -1.5, 0.4, 2.0):
            # Unique bounded solution to u' + lam*u = sin(t).
            # Inverse Fourier multiplier: u=(lam sin(t)-cos(t))/(lam²+1).
            def u(t):
                return (lam*sin(t) - cos(t)) / (1+lam*lam)

            def du(t):
                return (lam*cos(t) + sin(t)) / (1+lam*lam)

            for t in (-4.3, -0.4, 0.0, 0.7, 2.5):
                with self.subTest(lam=lam, t=t):
                    self.assertAlmostEqual(
                        du(t) + lam*u(t), sin(t), places=12
                    )
                    self.assertLessEqual(
                        abs(u(t)), 1/abs(lam)+1e-12
                    )

    def test_torus_odes_and_smooth_gluing_parameter(self):
        ch = self.texts["21"]
        self.assertIn(r"\label{prz:morse-torus-gluing-explicit}", ch)
        self.assertIn(r"\label{fig:morse-torus-gluing-explicit}", ch)
        self.assertIn(r"s=b-a", ch)
        self.assertIn(r"\rho_+=e^{-s}", ch)
        self.assertIn(r"\rho_-=e^{s}", ch)

        def angle(t, a, sign):
            return 2*sign*atan(exp(t-a))

        for sign in (-1, 1):
            for a in (-1.0, 0.5):
                for t in (-2.0, 0, 3.0):
                    h = 1e-6
                    numerical_derivative = (
                        angle(t+h, a, sign) -
                        angle(t-h, a, sign)
                    ) / (2*h)
                    with self.subTest(sign=sign, a=a, t=t):
                        self.assertAlmostEqual(
                            numerical_derivative,
                            sin(angle(t, a, sign)),
                            places=8,
                        )
        for s in (5.0, 10.0):
            rho = exp(-s)
            u = 0.2
            # On the theta-transition window, the second angle
            # is given exactly by 2*atan(rho*e^u).
            self.assertAlmostEqual(
                angle(-s/2+u, s/2, 1),
                2*atan(rho*exp(u)),
                places=12,
            )

    def test_general_gluing_gap_is_still_explicit(self):
        ch = self.texts["21"]
        self.assertIn(r"o prawym odwrotnym", ch)
        self.assertIn("nie zastępuje ogólnego lematu", ch)
        normalized = " ".join(ch.split())
        for fragment in (
            r"\mathcal D_\gamma\xi=\nabla_t\xi-\nabla_\xi X",
            r"D_T Q_T=\id_{F_T}",
            r"ograniczony operator liniowy $Q_T:F_T\to E_T$",
            "Powyższy rachunek jest warunkowy. Nie wykazaliśmy",
            "jednostajnych oszacowań $Q_T$ wzdłuż sklejonych krzywych",
            "Dowód twierdzenia powyżej nie zależy od tego warunkowego schematu",
        ):
            with self.subTest(fragment=fragment):
                self.assertIn(fragment, normalized)


if __name__ == "__main__":
    unittest.main()
