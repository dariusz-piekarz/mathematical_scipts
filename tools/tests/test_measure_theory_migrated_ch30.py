"""Historical TM-30 regressions against canonical RTPC sources and finite models; not formal proof certification."""
from fractions import Fraction as Q
from itertools import product
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[2]
RTPC = ROOT / "chapters/pl/extended_differentiation_integration"
TARGETS = {
    22: RTPC / "22-calki-bochnera-pettisa-dunforda-i-gelfanda-oraz-miary-wektorowe.tex",
    23: RTPC / "23-birkhoff.tex",
    27: RTPC / "27-miary-i-porownanie-calek.tex",
    28: RTPC / "28-rozniczkowanie-calek-wektorowych.tex",
}


def canonical_source():
    return "\n".join(TARGETS[n].read_text(encoding="utf-8") for n in sorted(TARGETS))


def rtpc_block(path, label):
    text = (ROOT / path).read_text(encoding="utf-8")
    marker = r"\label{" + label + "}"
    if text.count(marker) != 1:
        raise AssertionError(f"Nonunique canonical target: {label}")
    start = text.index(marker)
    # Result plus its immediately following proof, or a single example.
    rest = text[start:]
    end = rest.index(r"\end{proof}") + len(r"\end{proof}") if r"\begin{proof}" in rest and (r"\end{przyklad}" not in rest or rest.index(r"\begin{proof}") < rest.index(r"\end{przyklad}")) else rest.index(r"\end{przyklad}") + len(r"\end{przyklad}")
    return " ".join(rest[:end].split())

class Chapter30(unittest.TestCase):
    def test_mt30_001_measurable_representative_and_completeness(self):
        s = " ".join(canonical_source().split())
        for step in ("mierzalnego reprezentanta", "Zbiór punktów zbieżności w normie $X$ tego ciągu jest mierzalny"):
            self.assertIn(step, s)
        self.assertIn(r"\label{rtpc:thm:bochner-arbitrary-measure}", s)
        proof = rtpc_block('chapters/pl/extended_differentiation_integration/22-calki-bochnera-pettisa-dunforda-i-gelfanda-oraz-miary-wektorowe.tex', "rtpc:thm:bochner-arbitrary-measure")
        for step in ("będzie ciągiem Cauchy'ego", "szereg norm różnic jest skończony prawie wszędzie",
                     r"czyli $f\in L^1(\mu;X)$", r"\|f_n-f\|_1\le\|f_n-f_{n_k}\|_1+\|f_{n_k}-f\|_1<\varepsilon"):
            self.assertIn(step, proof)

    def test_mt30_002_disjoint_approximation(self):
        sets = [{i for i,b in enumerate(bits) if b} for bits in product((0,1), repeat=3)]
        weights = [Q(0), Q(2,7), Q(5,7)]
        mass = lambda A: sum((weights[i] for i in A), Q(0))
        for A,B,P,T in product(sets, repeat=4):
            if not A & B:
                self.assertLessEqual(mass((T-P)^B), mass(T^B)+mass(P^A))
                self.assertFalse(P & (T-P))
        s = canonical_source()
        self.assertIn(r"\label{thm:ac-curve-representation15b}", s)
        proof = rtpc_block('chapters/pl/extended_differentiation_integration/28-rozniczkowanie-calek-wektorowych.tex', "thm:ac-curve-representation15b")
        self.assertIn(r"m_0(\{a\})=0", proof)
        self.assertIn("Zbiory przybliżające możemy rozłącznić", proof)
        self.assertIn(r"\nu(A_n\cap B_n)\le\nu(A_n\triangle A)+\nu(B_n\triangle B)", proof)
        self.assertIn(r"m(A\cup B)=m(A)+m(B)", proof)
        self.assertIn(r"m(A)-\sum_{j=1}^N m(A_j)=m(R_N)", proof)
        self.assertIn("więc $m$ jest miarą wektorową.", proof)

    def test_mt30_003_change_of_measure(self):
        mu0 = [Q(1,2), Q(1,3), Q(1,6)]
        w = [Q(2), Q(0), Q(3)]
        g = [Q(-2), Q(999), Q(4)]
        mu = [a*b for a,b in zip(mu0,w)]
        for bits in product((0,1), repeat=3):
            self.assertEqual(sum(a*b*c for a,b,c in zip(mu0,[v*x for v,x in zip(w,g)],bits)),
                             sum(a*b*c for a,b,c in zip(mu,g,bits)))
        self.assertEqual(sum(a*abs(b*c) for a,b,c in zip(mu0,w,g)),
                         sum(a*abs(b) for a,b in zip(mu,g)))
        self.assertIn(r"\|s_jw-gw\|", canonical_source())

    def test_mt30_004_l1_counterexample_dyadic_averages(self):
        for n in range(1,9):
            parent = Q(1,2**n)
            child = parent/2
            jump = child*abs(1/child-1/parent)+child/parent
            self.assertEqual(jump,1)
            self.assertEqual(2**(n+1)*child*jump,1)

    def test_mt30_005_labels_and_notation(self):
        s = canonical_source()
        labels = re.findall(r"\\label\{([^}]+)\}",s)
        self.assertEqual(len(labels),len(set(labels)))
        self.assertIn("thm:rnp-lipschitz15b",labels)
        self.assertNotRegex(s,r"\\(?:mathbf|mathbb)\{1\}_")


    def test_mt30_006_atomic_decomposition(self):
        weights = [Q(1,6), Q(0), Q(1,3), Q(1,2)]
        nu = [Q(-1,6), Q(0), Q(1,6), Q(1,4)]
        density = [v/w if w else Q(0) for v,w in zip(nu,weights)]
        for bits in product((0,1), repeat=4):
            self.assertEqual(sum(b*v for b,v in zip(bits,nu)),
                             sum(b*w*d for b,w,d in zip(bits,weights,density)))
        self.assertEqual(sum(w*abs(d) for w,d in zip(weights,density)),sum(map(abs,nu)))

    def test_mt30_007_interval_coding_nonuniform_and_null_cells(self):
        weights = [Q(1,8), Q(0), Q(3,8), Q(1,6), Q(1,3)]
        values = [Q(1), Q(0), Q(-1), Q(1,2), Q(-1,2)]
        groups = [[0,1,2], [3,4]]
        parent = {i: sum(weights[j]*values[j] for j in group)/sum(weights[j] for j in group)
                  for group in groups for i in group}
        ends = [Q(0)]
        for w in weights:
            ends.append(ends[-1]+w)
        jump = sum(w*abs(v-parent[i]) for i,(w,v) in enumerate(zip(weights,values)))
        coded = sum((ends[i+1]-ends[i])*abs(v-parent[i]) for i,v in enumerate(values))
        self.assertEqual(jump,coded)
        self.assertEqual(ends[-1],1)
        for a in range(len(weights)+1):
            for b in range(a,len(weights)+1):
                self.assertLessEqual(abs(sum(weights[i]*values[i] for i in range(a,b))),ends[b]-ends[a])

    def test_mt30_008_maximal_and_partition_proof_steps(self):
        s = " ".join(canonical_source().split())
        for step in (
                     "antysymetryczna na klasach", "Jest to więc porządek częściowy", "rzeczywiście rosnące zbiory",
                     "zbieżności całej sieci", "atomem dla", "niezależną od wyboru ciągu"):
            self.assertIn(step,s)
        self.assertIn(r"2\delta+M\omega_\phi(m_n)",s)
        self.assertIn(r"\label{rtpc:cor:bochner-arbitrary-variation}", s)
        proof = rtpc_block('chapters/pl/extended_differentiation_integration/22-calki-bochnera-pettisa-dunforda-i-gelfanda-oraz-miary-wektorowe.tex', "rtpc:cor:bochner-arbitrary-variation")
        self.assertIn(r"\le\int_{R_N}\|f(s)\|\,\mathrm d\mu(s)", proof)
        self.assertIn("prawa strona dąży do zera", proof)
        self.assertIn(r"\label{thm:bochner-lebesgue-differentiation15b}", s)
        diff = rtpc_block('chapters/pl/extended_differentiation_integration/28-rozniczkowanie-calek-wektorowych.tex', "thm:bochner-lebesgue-differentiation15b")
        self.assertIn("Jest to przeliczalna rodzina funkcji całkowalnych", diff)
        self.assertIn("Usuwamy sumę ich zbiorów wyjątkowych", diff)
        self.assertIn(r"niż $2\|f(t)-f_n(t)\|$ dla każdego $n$", diff)



    def test_mt30_009_variation_and_uniqueness(self):
        w = [Q(1,6), Q(0), Q(1,3), Q(1,2)]
        g = [Q(3), Q(999), Q(-2), Q(4)]
        h = [Q(-1), Q(-999), Q(5), Q(4)]
        for bits in product((0,1), repeat=4):
            vg = sum(b*m*abs(x) for b,m,x in zip(bits,w,g))
            vh = sum(b*m*abs(x) for b,m,x in zip(bits,w,h))
            vd = sum(b*m*abs(x-y) for b,m,x,y in zip(bits,w,g,h))
            self.assertLessEqual(abs(vg-vh),vd)
        same = [g[0], Q(-5), g[2], g[3]]
        self.assertEqual(sum(m*abs(x-y) for m,x,y in zip(w,g,same)),0)

    def test_mt30_010_hilbert_partition_energy(self):
        w = [Q(1,6), Q(0), Q(1,3), Q(1,2)]
        g = [(Q(1), Q(2)), (Q(99), Q(99)), (Q(-2), Q(1)), (Q(3), Q(-1))]
        norm2 = lambda v: sum(x*x for x in v)
        mean = lambda group: tuple(sum(w[i]*g[i][k] for i in group)/sum(w[i] for i in group) for k in range(2))
        for groups in ([[0,1,2,3]], [[0,1],[2,3]], [[0,1],[2],[3]]):
            coarse = sum(sum(w[i] for i in group)*norm2(mean(group)) for group in groups)
            fine = sum(m*norm2(v) for m,v in zip(w,g))
            diff = sum(w[i]*norm2(tuple(g[i][k]-mean(group)[k] for k in range(2))) for group in groups for i in group)
            self.assertEqual(fine-coarse,diff)
            self.assertLessEqual(coarse,fine)

    def test_mt30_011_complex_curve_and_source_steps(self):
        # F(t)=(2+3i)t: both real and imaginary scalar identities are needed.
        for a,b in [(Q(0),Q(1)),(Q(1,7),Q(5,6)),(Q(1,3),Q(1,3))]:
            self.assertEqual((2*b-2*a,3*b-3*a),(2*(b-a),3*(b-a)))
        s = " ".join(canonical_source().split())
        for step in ("części rzeczywistej i urojonej",
                     "własności podsieci", "bez założenia ośrodkowości $H$", 
                     ):
            self.assertIn(step,s)
        self.assertIn(r"\label{rtpc:cor:bochner-arbitrary-variation}", s)
        proof = rtpc_block('chapters/pl/extended_differentiation_integration/22-calki-bochnera-pettisa-dunforda-i-gelfanda-oraz-miary-wektorowe.tex', "rtpc:cor:bochner-arbitrary-variation")
        self.assertIn(r"|\nu_f|(A)=\int_A\|f(s)\|\,\mathrm d\mu(s)", proof)
        self.assertIn(r"\|f-s\|_1<\varepsilon", proof)
        self.assertIn(r"\int_A\|f(s)\|\,\mathrm d\mu(s)-2\varepsilon", proof)
        self.assertIn(r"dowolność $\varepsilon>0$ daje dolne oszacowanie", proof)


    def test_mt30_012_l1_difference_quotients(self):
        for h in (Q(1,2), Q(1,17), Q(1,1000)):
            self.assertEqual((h/2)*abs(2/h-1/h)+(h/2)*abs(0-1/h),1)
        s = " ".join(canonical_source().split())
        self.assertIn(r"\|q_{h/2}-q_h\|_{L^1}",s)
        self.assertIn(r"co daje równość $|\nu|=\lambda_1$ na $\Sigma$",s)

    def test_mt30_013_absolute_continuity_without_finite_variation(self):
        s = " ".join(canonical_source().split())
        proof = rtpc_block('chapters/pl/extended_differentiation_integration/27-miary-i-porownanie-calek.tex', "rtpc:lem:vector-variation-ac")
        self.assertIn(r"to $|m|\ll\mu$ w sensie", proof)
        self.assertIn(r"$\mu(A)=0$ implikuje $|m|(A)=0$", proof)
        self.assertIn(r"krzywą Lipschitza ze stałą $L\ge0$",s)
        self.assertIn(r"\|g\|_{L^\infty}\le L",s)
        for a,b in ((Q(-2),Q(3)),(Q(1,7),Q(2,7)),(Q(-1),Q(0))):
            for slope in (Q(-3),Q(0),Q(5,3)):
                self.assertEqual((b-a)*slope/(b-a),slope)



    def test_mt30_014_birkhoff_source_and_atomic_variation(self):
        s = canonical_source()
        for label in ("def:birkhoff15b", "thm:birkhoff-basic15b",
                      "thm:birkhoff-vector-measure15b", "thm:bochner-implies-birkhoff15b",
                      "thm:birkhoff-hierarchy15b", "ex:birkhoff-not-bochner15b"):
            self.assertIn(r"\label{" + label + "}", s)
        self.assertLess(s.index(r"\label{rtpc:sec:bochner-arbitrary-measure}"),
                        s.index(r"\label{sec:birkhoff15b}"))
        self.assertLess(s.index(r"\label{sec:birkhoff15b}"),
                        s.index(r"\label{rtpc:sec:rnp}"))
        for n in range(2, 20):
            for m in range(n, 30):
                tail = sum((Q(1, k*k) for k in range(n, m+1)), Q(0))
                self.assertLessEqual(tail, Q(1, n-1)-Q(1, m))
        for j in range(1, 10):
            block = sum((Q(1, k) for k in range(2**j, 2**(j+1))), Q(0))
            self.assertGreaterEqual(block, Q(1, 2))
        for n in range(1, 25):
            self.assertEqual(Q(1, 2**n)*Q(2**n, n), Q(1, n))


    def test_mt30_015_birkhoff_orthogonal_tagged_sums(self):
        # A finite analogue of disjoint tagged cells, including null cells.
        for m in range(1, 13):
            weights = [Q(1, 3*m), Q(2, 3*m), Q(0)] * m
            self.assertEqual(sum(weights), 1)
            for k in range(len(weights)+1):
                tail = weights[k:]
                self.assertLessEqual(sum(w*w for w in tail),
                                     Q(1, m)*sum(tail))
            self.assertLessEqual(sum(w*w for w in weights), Q(1, m))
        s = canonical_source()
        self.assertIn(r"\label{rtpc:ex:birkhoff-not-strong}", s)
        self.assertIn(r"\label{ex:birkhoff-not-strong15b}", s)
        proof = rtpc_block('chapters/pl/extended_differentiation_integration/27-miary-i-porownanie-calek.tex', "ex:birkhoff-not-strong15b")
        self.assertIn("wektory $e_{t_j}$ są ortonormalne, bo komórki są parami rozłączne", proof)
        self.assertIn(r"\sum_{j\in J}\mu(A_j)^2 \le\delta\sum_{j\in J}\mu(A_j)=\delta", proof)
        self.assertIn(r"\delta=1/N<\varepsilon^2", proof)
        self.assertIn("mimo braku silnej mierzalności", proof)


    def test_mt30_016_birkhoff_convex_refinement_and_majorants(self):
        for a,b,c in product(range(-2,3), repeat=3):
            values = [Q(a), Q(b), Q(c)]
            weights = [Q(1,6), Q(1,3), Q(1,2)]
            refined = sum(w*v for w,v in zip(weights,values))
            self.assertLessEqual(min(values), refined)
            self.assertLessEqual(refined, max(values))
            for n in range(1,8):
                majorants = [abs(v)/n for v in values]
                for mask in product((0,1), repeat=3):
                    err = abs(sum(w*v*m/n for w,v,m in zip(weights,values,mask)))
                    self.assertLessEqual(err, sum(w*q for w,q in zip(weights,majorants)))
        s = canonical_source()
        for label in ("lem:birkhoff-refinement15b", "thm:birkhoff-convex15b",
                      "thm:birkhoff-limit15b", "cor:birkhoff-dct15b"):
            self.assertIn(r"\label{" + label + "}", s)


    def test_mt30_017_birkhoff_scalar_multipliers(self):
        for v in product(range(-2,3), repeat=3):
            d = max(abs(sum(x*m for x,m in zip(v,mask)))
                    for mask in product((0,1), repeat=3))
            for a in product((Q(-1), Q(-1,2), Q(0), Q(1,2), Q(1)), repeat=3):
                self.assertLessEqual(abs(sum(x*y for x,y in zip(v,a))), 2*d)
            a = (Q(1,3), Q(1,2), Q(2,3))
            weights = [(mask, __import__("math").prod(x if m else 1-x
                        for x,m in zip(a,mask))) for mask in product((0,1), repeat=3)]
            self.assertEqual(sum(w for _,w in weights),1)
            self.assertEqual(sum(w*sum(x*m for x,m in zip(v,mask))
                                 for mask,w in weights),sum(x*y for x,y in zip(v,a)))
        s = canonical_source()
        for label in ("cor:birkhoff-strong-pettis15b", "thm:birkhoff-multipliers15b"):
            self.assertIn(r"\label{" + label + "}", s)


    def test_mt30_018_birkhoff_rademacher_and_seminorm(self):
        for m in range(1,8):
            signs = [[(-1)**(j//2**(m-k)) for j in range(2**m)]
                     for k in range(1,m+1)]
            for k,l in product(range(m), repeat=2):
                self.assertEqual(Q(sum(x*y for x,y in zip(signs[k],signs[l])),2**m),
                                 Q(int(k==l)))
            for n in range(m):
                a = [Q(1,m)]*m
                self.assertLessEqual(sum(a[k]**2/Q(k+1) for k in range(n,m)),
                                     sum(x*x for x in a)/Q(n+1))
        s = canonical_source()
        for label in ("ex:pettis-not-birkhoff15b", "prop:birkhoff-seminorm15b",
                      "ex:birkhoff-q-incomplete15b"):
            self.assertIn(r"\label{" + label + "}", s)


    def test_mt30_019_birkhoff_dependency_order(self):
        s = canonical_source()
        self.assertLess(s.index(r"\label{thm:birkhoff-hierarchy15b}"),
                        s.index(r"\label{thm:birkhoff-multipliers15b}"))
        self.assertLess(s.index(r"\label{thm:pettis-vector-measure15b}"),
                        s.index(r"\label{thm:birkhoff-hierarchy15b}"))
        self.assertIn(r"\label{rtpc:cor:bochner-arbitrary-variation}", s)
        self.assertIn(r"\label{sec:birkhoff15b}", s)

    def test_mt30_020_all_historical_labels_have_canonical_targets(self):
        # Explicit source-to-target mapping remains valid after removal of TM-30.
        targets = (
            ("ch:vector-measures-30", 27, "rtpc:ch:vector-measures-comparison"),
            ("sec:vector-intro-30", 27, "rtpc:sec:vector-intro"),
            ("def:vector-measure-30", 27, "def:vector-measure15b"),
            ("ex:basic-vector-measures-30", 27, "rtpc:ex:constant-direction-vector-measure"),
            ("sec:vector-variation-30", 27, "rtpc:sec:vector-variation"),
            ("def:vector-variation-30", 27, "def:vector-variation15b"),
            ("thm:vector-variation-measure-30", 27, "prop:variation-measure15b"),
            ("ex:semivariation-not-variation-30", 27, "rtpc:ex:ell2-exact-semivariation"),
            ("lem:vector-variation-ac-30", 27, "rtpc:lem:vector-variation-ac"),
            ("sec:bochner-30", 22, "rtpc:sec:bochner-arbitrary-measure"),
            ("def:bochner-30", 22, "rtpc:def:bochner-arbitrary-measure"),
            ("thm:bochner-basic-30", 22, "rtpc:thm:bochner-arbitrary-measure"),
            ("thm:variation-density-30", 22, "rtpc:cor:bochner-arbitrary-variation"),
            ("lem:bochner-differentiation-30", 28, "thm:bochner-lebesgue-differentiation15b"),
            ("sec:birkhoff-30", 23, "sec:birkhoff15b"),
            ("def:birkhoff-30", 23, "def:birkhoff15b"),
            ("thm:birkhoff-basic-30", 23, "thm:birkhoff-basic15b"),
            ("thm:birkhoff-measure-30", 27, "thm:birkhoff-vector-measure15b"),
            ("thm:bochner-birkhoff-30", 23, "thm:bochner-implies-birkhoff15b"),
            ("thm:birkhoff-pettis-30", 27, "thm:birkhoff-hierarchy15b"),
            ("ex:birkhoff-infinite-variation-30", 23, "ex:birkhoff-not-bochner15b"),
            ("ex:birkhoff-not-strong-30", 23, "rtpc:ex:birkhoff-not-strong"),
            ("def:birkhoff-sum-set-30", 23, "def:birkhoff-sum-set15b"),
            ("lem:birkhoff-refinement-30", 23, "lem:birkhoff-refinement15b"),
            ("eq:birkhoff-uniform-tail-30", 23, "eq:birkhoff-uniform-tail15b"),
            ("thm:birkhoff-convex-30", 23, "thm:birkhoff-convex15b"),
            ("thm:birkhoff-limit-30", 23, "thm:birkhoff-limit15b"),
            ("cor:birkhoff-dct-30", 23, "cor:birkhoff-dct15b"),
            ("thm:birkhoff-strong-pettis-30", 27, "cor:birkhoff-strong-pettis15b"),
            ("thm:birkhoff-seminorm-30", 27, "prop:birkhoff-seminorm15b"),
            ("thm:birkhoff-multipliers-30", 27, "thm:birkhoff-multipliers15b"),
            ("ex:pettis-not-birkhoff-30", 27, "ex:pettis-not-birkhoff15b"),
            ("ex:birkhoff-q-incomplete-30", 27, "ex:birkhoff-q-incomplete15b"),
            ("sec:rnp-30", 28, "rtpc:sec:rnp"),
            ("def:RNP-30", 28, "def:rnp15b"),
            ("eq:RNP-30", 28, "rtpc:eq:rnp-density"),
            ("lem:rnp-partition-30", 28, "rtpc:lem:rnp-partition"),
            ("lem:FTC-Banach-30", 28, "rtpc:lem:FTC-Lipschitz-Banach"),
            ("lem:nonatomic-divisibility-30", 28, "rtpc:lem:nonatomic-divisibility"),
            ("thm:rnp-lipschitz-equiv-30", 28, "thm:rnp-lipschitz15b"),
            ("eq:rnp-partition-jumps-30", 28, "rtpc:eq:rnp-partition-jumps"),
            ("eq:rnp-interval-average-30", 28, "rtpc:eq:rnp-interval-average"),
            ("sec:rnp-examples-30", 28, "rtpc:sec:rnp-examples"),
            ("thm:hilbert-rnp-30", 28, "thm:rnp-hilbert15b"),
            ("ex:L1-no-RNP-30", 28, "rtpc:ex:L1-no-RNP"),
            ("sec:vector-applications-30", 28, "rtpc:sec:vector-applications"),
            ("idx:30:wniosek:15", 28, "rtpc:cor:rnp-lipschitz-representation"),
        )
        self.assertEqual(len(targets), 47)
        self.assertEqual(len({old for old, _, _ in targets}), 47)
        for old, chapter, label in targets:
            with self.subTest(old=old, chapter=chapter):
                source = TARGETS[chapter].read_text(encoding="utf-8")
                self.assertEqual(source.count(r"\label{" + label + "}"), 1)


if __name__ == "__main__":
    unittest.main()
