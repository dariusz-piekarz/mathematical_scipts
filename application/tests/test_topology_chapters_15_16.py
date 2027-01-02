"""AT-15/16 audit regression: operations, Freudenthal and stable Hopf class.

Checks canonical chapters and labels, explicit numerical cohomology calculations,
self-contained LaTeX figures and the proof-scope caveats for Cartan and Adem.
Run the separate two-pass LaTeX workflow to validate PDF construction.
"""
from __future__ import annotations

from collections import Counter
from math import comb
from functools import lru_cache
from itertools import product
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[2]
AT = ROOT / "chapters" / "pl" / "algebraic_topology"
BOOK = ROOT / "books" / "pl" / "algebraic_topology.tex"


class TopologyChaptersFifteenSixteenAudit(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.files = sorted(AT.glob("0[1-9]-*.tex")) + sorted(
            f for n in range(10, 17) for f in AT.glob(f"{n:02d}-*.tex")
        )
        cls.text = {
            file.name[:2]: file.read_text(encoding="utf-8-sig")
            for file in cls.files
        }

    def test_canonical_book_includes_all_sixteen_chapters(self):
        self.assertEqual(
            set(self.text), {f"{n:02d}" for n in range(1, 17)}
        )
        book = BOOK.read_text(encoding="utf-8-sig")
        for file in self.files:
            with self.subTest(file=file.name):
                self.assertIn(
                    r"\input{../../chapters/pl/algebraic_topology/"
                    + file.name + "}", book
                )

    def test_original_labels_survive_without_duplicates(self):
        required = {
            "15": (
                "ch:operacje-v8", "prop:bockstein-v8",
                "thm:sq1-bock-v8", "thm:cartan-v8",
                "thm:adem-v8", "lem:susp-cupzero-v8",
                "thm:sigma-cp2-v8", "thm:thom-wu-v8",
            ),
            "16": (
                "ch:stabilna-v8", "lem:cone-relative-v8",
                "thm:bm-v8", "thm:freudenthal-v8",
                "thm:stable-range-v8", "lem:sigma-product-v8",
                "thm:stable-eta-v8", "thm:HA-rep-v8",
            ),
        }
        for chapter, labels in required.items():
            for label in labels:
                with self.subTest(chapter=chapter, label=label):
                    self.assertEqual(
                        self.text[chapter].count(r"\label{" + label + "}"),
                        1,
                    )
        all_labels = re.findall(
            r"\\label\s*\{([^}]+)\}", "\n".join(self.text.values())
        )
        self.assertEqual(len(all_labels), len(set(all_labels)))

    def test_every_reference_from_pair_resolves_in_prerequisites(self):
        all_labels = set(re.findall(
            r"\\label\s*\{([^}]+)\}", "\n".join(self.text.values())
        ))
        for chapter in ("15", "16"):
            refs = re.findall(
                r"\\(?:ref|eqref|autoref|pageref|nameref)\s*\{([^}]+)\}",
                self.text[chapter],
            )
            self.assertGreater(len(refs), 0)
            self.assertEqual(set(refs) - all_labels, set())

    def test_all_reference_commands_have_one_line_braced_label(self):
        """Detect a missing closing } before a reference consumes whole sections."""
        for chapter in ("15", "16"):
            source = self.text[chapter]
            names = r"(?:ref|eqref|autoref|pageref|nameref)"
            starts = re.findall(r"\\" + names + r"\s*\{", source)
            matches = re.findall(
                r"\\" + names + r"\s*\{[^{}\n]+\}", source
            )
            self.assertEqual(
                len(starts), len(matches),
                f"Unclosed or multiline reference in TOP-{chapter}",
            )

    def test_no_external_assets_and_balanced_latex_environments(self):
        for chapter, minimum_figures in (("15", 1), ("16", 2)):
            src = self.text[chapter]
            self.assertEqual(
                Counter(re.findall(r"\\begin\{([^}]+)\}", src)),
                Counter(re.findall(r"\\end\{([^}]+)\}", src)),
            )
            self.assertGreaterEqual(
                src.count(r"\begin{tikzpicture}"), minimum_figures
            )
            for cmd in (
                "includegraphics", "input", "include",
                "lstinputlisting", "inputminted",
            ):
                self.assertNotRegex(src, r"\\" + cmd + r"\s*\{")

    def test_polish_terms_and_distinction_between_map_and_chart(self):
        for chapter in ("15", "16"):
            self.assertNotRegex(
                self.text[chapter].lower(),
                r"\btensorowan\w*|\bseskwilini\w*"
                r"|\bsekwencj\w*|\binjekcj\w*",
            )

    def test_bockstein_of_rp2_generator_via_cellular_lift(self):
        src = self.text["15"]
        self.assertIn(r"\label{prz:bockstein-rp2-komorki-v8}", src)
        self.assertIn(r"\label{fig:bockstein-rp2-v8}", src)
        self.assertIn(r"\beta_2(t)=t^2\ne0", src)
        # d_2=2 on Z; lifting the mod-2 1-cocycle by 1 into
        # Z/4 produces coboundary 2 mod 4, then beta=2/2=1 mod 2.
        d2_integral = 2
        lifted = 1
        delta_mod4 = (d2_integral * lifted) % 4
        self.assertEqual(delta_mod4, 2)
        self.assertEqual((delta_mod4 // 2) % 2, 1)

    def test_adem_check_is_local_not_universal(self):
        src = self.text["15"]
        self.assertIn(r"\label{prz:adem-rp-niskie-v8}", src)
        self.assertIn("ale nie dowodzi jej dla dowolnej przestrzeni", src)
        # The check on F_2[t] alone cannot establish a natural
        # operation identity on all spaces; both compositions
        # happen to vanish on every t^m.
        for m in range(101):
            lhs = comb(m, 2) * comb(m+2, 2)
            rhs = m * comb(m+1, 3)
            with self.subTest(m=m):
                self.assertEqual(lhs % 2, rhs % 2)
                self.assertEqual(lhs % 2, 0)
        self.assertIn(r"\ref{thm:steenrod-cartan-v7}", src)
        self.assertIn("Jej dowód korzysta z symetrii potęgi poczwórnej", src)
        self.assertIn("W szczególności nie wyprowadzamy jej tutaj z", src)
        self.assertIn("rachunków na jednym pierścieniu", src)

    def test_klein_bottle_freudenthal_is_abelianization(self):
        src = self.text["16"]
        self.assertIn(r"\label{prz:freudenthal-klein-abel-v8}", src)
        self.assertIn(r"\pi_1(K)_{\mathrm{ab}}", src)
        self.assertIn(r"\pi_2(\Sigma K,*)", src)
        # In abelianization a + b - a = -b -> 2b=0.
        for k in (-3, -1, 0, 1, 3):
            a, b = k, 1
            self.assertEqual((a+b-a) % 2, (-b) % 2)

    def test_first_stable_stem_and_suspension_ranges(self):
        src = self.text["16"]
        self.assertIn(r"\label{prz:eta-stabilizacja-v8}", src)
        self.assertIn(r"\label{fig:eta-stabilizacja-v8}", src)
        self.assertIn(r"\pi_1^{\mathrm s}\cong\Z/2\Z", src)
        # For q=n+1 on S^n, r=n-1; Freudenthal gives
        # iso exactly when n+1 < 2n-1, i.e. n>2.
        for n in range(2, 18):
            with self.subTest(n=n):
                self.assertEqual(n+1 < 2*(n-1)+1, n>2)
        self.assertIn(r"\ker E=2\Z", src)

    def test_rank_zero_thom_and_whitney_formula(self):
        """Rank-zero Thom unit and universal Whitney polynomial identities."""
        chapter = self.text["15"]
        for token in (
            r"$D^0=\{*\}$",
            r"$S^{-1}=\varnothing$",
            r"$U=1_B\in H^0(B;\F_2)$",
            r"$\operatorname{Sq}^i(1_B)=0$",
            r"$w(\xi\oplus\eta)=w(\xi)\smile w(\eta)$",
            r"U_{\xi\oplus\eta}",
            "Iniektywność izomorfizmu Thoma daje wzór Whitneya.",
        ):
            with self.subTest(token=token):
                self.assertIn(token, chapter)

        # For a sum of r+s tautological real lines over RP^infty,
        # (1+t)^r * (1+t)^s = (1+t)^(r+s), including ranks zero.
        for rank_one in range(17):
            for rank_two in range(17):
                for k in range(rank_one + rank_two + 1):
                    coeff = sum(
                        comb(rank_one, j)*comb(rank_two, k-j)
                        for j in range(k+1)
                        if j <= rank_one and k-j <= rank_two
                    )
                    with self.subTest(r=rank_one,s=rank_two,k=k):
                        self.assertEqual(
                            coeff % 2, comb(rank_one+rank_two,k) % 2
                        )
        self.assertEqual(comb(0, 0), 1)

    def test_cellular_bockstein_matches_Sq1_on_RP(self):
        """Bockstein from Z/4 cellular lifts is Sq^1 on RP^N."""
        chapter = self.text["15"]
        self.assertIn(r"\beta_2(t)=t^2\ne0", chapter)
        # On RP^N, integral cellular boundary C_(m+1)->C_m
        # is 2 for m+1 even and 0 for m+1 odd.
        for N in range(1, 24):
            for m in range(N+1):
                boundary = 2 if (m+1) % 2 == 0 and m+1 <= N else 0
                bockstein_coeff = (boundary // 2) % 2
                sq1_coeff = m % 2 if m+1 <= N else 0
                with self.subTest(N=N, m=m):
                    self.assertEqual(bockstein_coeff, sq1_coeff)

    def test_adem_reduction_produces_admissible_words(self):
        """Reduce 775 Steenrod monomials, checking termination and total degree."""
        source = self.text["15"]
        self.assertIn("sumy końcowe", source)
        self.assertIn("leksykograficznie", source)

        @lru_cache(None)
        def reduce_word(word):
            for i in range(len(word)-1):
                a, b = word[i:i+2]
                if a < 2*b:
                    output = set()
                    for j in range(a//2+1):
                        if comb(b-j-1, a-2*j) % 2:
                            replacement = (
                                (a+b,) if j == 0 else (a+b-j, j)
                            )
                            new_word = (
                                word[:i] + replacement + word[i+2:]
                            )
                            output.symmetric_difference_update(
                                reduce_word(new_word)
                            )
                    return frozenset(output)
            return frozenset((word,))

        checked = 0
        for length in (2, 3, 4):
            for word in product(range(1, 6), repeat=length):
                result = reduce_word(word)
                checked += 1
                for admissible in result:
                    self.assertTrue(
                        all(admissible[i] >= 2*admissible[i+1]
                            for i in range(len(admissible)-1)),
                        (word, admissible),
                    )
                    self.assertEqual(sum(word), sum(admissible))
                    self.assertLessEqual(len(admissible), len(word))
        self.assertEqual(checked, 775)

    def test_freudenthal_stability_thresholds_and_bounded_maps(self):
        ch = self.text["16"]
        for expected in (
            r"$r=j-1$",
            r"$j\ge\max(1,2-k,k+2)$",
            r"$k+j\le2j-2<2j-1=2(j-1)+1$",
            r"$n\ge k+2$",
            r"$d+j\le2j<2j+1$",
            r"$j\ge\max(1,d)$",
            r"$\dim W<N$",
            r"$u_j$ jest $(2j+1)$-spójne",
        ):
            self.assertIn(expected, ch)
        # Suspension pi_(n+k)(S^n)->pi_(n+k+1)(S^(n+1))
        # is in the guaranteed isomorphism range precisely
        # when n+k < 2(n-1)+1, hence n >= k+2.
        for k in range(20):
            for n in range(1, 35):
                self.assertEqual(
                    n+k < 2*(n-1)+1,
                    n >= k+2,
                )
        # Finite CW source W_j = Sigma^j X, dim X=d.
        for d in range(21):
            for j in range(1, 42):
                self.assertEqual(d+j < 2*j+1, j >= d)

    def test_stable_groups_and_Eilenberg_MacLane_structure_maps(self):
        ch = self.text["16"]
        for expected in (
            r"j_0=\max(1,2-k)",
            r"\varinjlim_{j\ge j_0}G_j",
            r"$\pi_k(HA)=A$",
            "odwzorowania sprzężone są słabymi równoważnościami",
            "Argument\nEckmanna--Hiltona daje ich zgodność\ni przemienność.",
        ):
            with self.subTest(expected=expected):
                self.assertIn(expected, ch)
        # For pi_k^s(X), k+j >= 2 at the first chosen index (abelian groups).
        for k in range(-40, 41):
            j = max(1, 2-k)
            self.assertGreaterEqual(k+j, 2)
            # All subsequent levels are also abelian homotopy groups.
            self.assertTrue(all(k+i>=2 for i in range(j, j+8)))
        # K(A,n) has one nonzero positive-degree pi group at n.
        for k in range(-9, 10):
            groups_nonzero_at_levels = [
                n for n in range(max(1, 2-k), 30) if n+k == n
            ]
            self.assertEqual(bool(groups_nonzero_at_levels), k == 0)

    def test_HA_zero_level_and_polish_suspension_terminology(self):
        ch = self.text["16"]
        for expected in (
            r"$K(A,n)\to\Omega K(A,n+1)$",
            "indukuje identyczność $A$",
            "daje więc słabą równoważność.",
            r"$\Omega K(A,1)$",
            r"$\pi_n(K(A,n))\cong A$",
            r"dyskretną przestrzeń $K(A,0)=A$",
            "z punktem bazowym $0$.",
            "indukuje zatem bijekcję\nskładowych łukowych.",
            r"w każdej składowej $\Omega K(A,1)$",
            "są zerowe: w składowej pętli stałej",
            r"\section{Spójność przestrzeni i ekscyzja homotopijna}",
        ):
            with self.subTest(fragment=expected):
                self.assertIn(expected, ch)
        self.assertNotRegex(
            ch, r"\bmapa\b|\bmapą\b|\bmapę\b|\bmapy\b"
        )

    def test_deep_dependencies_are_explicit_not_overclaimed(self):
        src = self.text["15"] + self.text["16"]
        self.assertIn("Nie wyprowadzamy tych ostatnich własności z samej relacji brzegowej.", src)
        self.assertIn("nie rozstrzyga jeszcze ich liniowej niezależności", src)
        self.assertIn("względem", src)
        self.assertIn("Stabilność", src)


if __name__ == "__main__":
    unittest.main()
