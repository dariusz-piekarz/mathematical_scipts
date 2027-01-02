"""Exact finite checks of the Hausdorff and Frostman constructions."""
from fractions import Fraction
from pathlib import Path
from itertools import product
import re
import unittest

SOURCE = Path(__file__).resolve().parents[2] / "chapters/pl/geometric_measure_theory/04-miara-hausdorffa-i-wymiar-hausdorffa.tex"

class TestHausdorffChapter26(unittest.TestCase):
    def test_fat_cantor(self):
        length = Fraction(1)
        for n in range(1,31):
            gap = Fraction(1,4**n)
            self.assertGreater(length,gap)
            length = (length-gap)/2
            self.assertEqual(length,Fraction(1,2**(n+1))*(1+Fraction(1,2**n)))
            self.assertEqual(2**n*length,(1+Fraction(1,2**n))/2)

    def test_tree_capacities(self):
        # binary tree with illustrative rational capacities per level
        for mask in range(1,256):
            leaves = [Fraction(bool(mask & (1<<i)),4) for i in range(8)]
            levels = [leaves]
            for cap in (Fraction(1,2),Fraction(3,4),Fraction(1)):
                prev = levels[-1]
                levels.append([min(cap,prev[i]+prev[i+1]) for i in range(0,len(prev),2)])
            mass = levels[-1]
            for caps in reversed(levels[:-1]):
                nxt = []
                for i,m in enumerate(mass):
                    a = min(m,caps[2*i])
                    b = m-a
                    self.assertLessEqual(b,caps[2*i+1])
                    self.assertGreaterEqual(b,0)
                    nxt.extend([a,b])
                self.assertEqual(sum(nxt),sum(mass))
                mass = nxt
            self.assertGreater(sum(mass),0)

    def test_atomic_bound_requires_tail(self):
        # A fixed approximant with a positive atom cannot obey C*r^s for every r.
        for m,C in product((Fraction(1,8),Fraction(1,2),Fraction(1)),(1,2,4)):
            r = m/(2*C)
            self.assertGreater(m,C*r)

    def test_normalized_frostman_approximants(self):
        # Finite models: separate convergence of positive total mass
        # and of probability measures before reconstructing the measure.
        for weights in product(range(4), repeat=4):
            mass = sum(weights)
            if not mass:
                continue
            prob = [Fraction(w, mass) for w in weights]
            self.assertEqual(sum(prob), 1)
            for mask in range(16):
                p = sum(prob[i] for i in range(4) if mask & (1 << i))
                raw = sum(weights[i] for i in range(4) if mask & (1 << i))
                self.assertEqual(mass*p, raw)
                for n in (1, 2, 8, 32):
                    bn = mass + Fraction(1, n)
                    self.assertLessEqual(abs(bn*p - raw), Fraction(1, n))

    def test_mass_allocation_arbitrary_child_capacities(self):
        for caps in product(range(4), repeat=4):
            for mass in range(sum(caps)+1):
                remainder = mass
                allocated = []
                for i, cap in enumerate(caps):
                    share = min(remainder, cap)
                    allocated.append(share)
                    remainder -= share
                    self.assertEqual(remainder, max(0, mass-sum(caps[:i+1])))
                    self.assertTrue(0 <= share <= cap)
                self.assertEqual(remainder, 0)
                self.assertEqual(sum(allocated), mass)

    def test_capacity_against_exhaustive_covers(self):
        # Binary depth-three tree with rational example costs (in quarters).
        # Independently enumerate all subfamilies of the 15 nodes.
        nodes = [(255,4)]
        for depth,cap in ((1,3),(2,2),(3,1)):
            width = 8//(2**depth)
            nodes.extend((((1<<width)-1) << (i*width),cap)
                         for i in range(2**depth))
        best = [100]*256
        for subset in range(1<<len(nodes)):
            covered = cost = 0
            for i,(bits,cap) in enumerate(nodes):
                if subset & (1<<i):
                    covered |= bits
                    cost += cap
            best[covered] = min(best[covered],cost)
        for mask in range(256):
            leaves = [(mask>>i)&1 for i in range(8)]
            for cap in (2,3,4):
                leaves = [min(cap,leaves[i]+leaves[i+1])
                          for i in range(0,len(leaves),2)]
            self.assertEqual(leaves[0],min(best[m] for m in range(256) if m&mask==mask))

    def test_cantor_cylinder_masses(self):
        for m in range(1,9):
            points = [sum(2*((word>>j)&1)*3**(m-1-j)
                          for j in range(m)) for word in range(2**m)]
            for n in range(m+1):
                for prefix in range(2**n):
                    start = sum(2*((prefix>>j)&1)*3**(m-1-j) for j in range(n))
                    end = start+3**(m-n)
                    count = sum(start<=x<=end for x in points)
                    self.assertEqual(Fraction(count,2**m),Fraction(1,2**n))

    def test_content_and_geometric_normalisation(self):
        # The two unit intervals have positive distance 1/4 and union cost 3/2.
        self.assertEqual(Fraction(9,4),Fraction(3,2)**2)
        self.assertLess(Fraction(3,2),2)
        from math import gamma, pi, isclose
        for d in range(1,13):
            volume=pi**(d/2)/gamma(1+d/2)
            cd=volume/(2**d)
            for radius in (Fraction(1,8),Fraction(1,2),Fraction(2)):
                self.assertTrue(isclose(cd*float(2*radius)**d,volume*float(radius)**d))
        src=SOURCE.read_text()
        self.assertIn(r"\label{lem:gmt04-isodiametric}",src)
        self.assertIn(r"\label{thm:gmt04-geometric-calibration}",src)
        self.assertIn(r"\atlasref{GWY-17::gwy:thm:brunn-minkowski}",src)

    def test_box_and_packing_dimension_models(self):
        # Quantitative check of separated initial reciprocals and tail covering.
        for n in range(2, 70):
            r=Fraction(1, 16*n*n)
            m=2*n
            pts=[Fraction(1,j) for j in range(1,m+1)]
            self.assertTrue(all(pts[j]-pts[j+1] > 2*r for j in range(m-1)))
            k=4*n
            self.assertEqual(len([j for j in range(1,k+1)]),k)
            self.assertLessEqual(Fraction(1,k+1),Fraction(1,k))
            self.assertLessEqual(k + (1/(2*r*k)), 6*n)
        # Exact free-digit count at the ends of alternating blocks.
        a=0
        for j in range(1,10):
            n=2**(2**j);prev=0 if j==1 else 2**(2**(j-1))
            if j%2:
                a+=n-prev
                self.assertGreaterEqual(Fraction(a,n),1-Fraction(prev,n))
            else:
                self.assertLessEqual(Fraction(a,n),Fraction(prev,n))
        # Prefix counting at small scales; zero completions have dyadic spacing.
        for n in range(1,12):
            free=[i for i in range(1,n+1) if i<=4]
            pts={sum(b*Fraction(1,2**i) for i,b in zip(free,word))
                 for word in product((0,1),repeat=len(free))}
            self.assertEqual(len(pts),2**len(free))
            self.assertTrue(all((x-y)*2**n == int((x-y)*2**n)
                                for x in pts for y in pts))
        # Calibration in dimension one: n disjoint intervals of radius 1/(2n)
        # exactly fill the unit interval up to endpoints and have total diameter 1.
        for n in range(1,80):
            r=Fraction(1,2*n)
            centers=[Fraction(2*i+1,2*n) for i in range(n)]
            self.assertEqual(centers[0]-r,0)
            self.assertEqual(centers[-1]+r,1)
            self.assertTrue(all(b-a==2*r for a,b in zip(centers,centers[1:])))
            self.assertEqual(sum(2*r for _ in centers),1)
        src=SOURCE.with_name("05-wymiary-hausdorffa-minkowskiego-i-pakowania.tex").read_text()
        for label in ("thm:gmt05-box-equivalences","thm:gmt05-packing-outer",
                      "thm:gmt05-measure-comparison","thm:gmt05-packing-calibration","thm:gmt05-packing-stabilization",
                      "ex:gmt05-oscillating-dimensions"):
            self.assertIn(r"\label{"+label+"}",src)
        self.assertIn(r"\atlasref{GT-11::thm:topog-baire-metryczne}",src)

    def test_selfsimilar_stopping_covers_and_energy(self):
        scales=(Fraction(1,2),Fraction(1,4),Fraction(1,4))
        for k in range(1,13):
            r=Fraction(1,2**k)
            stopped=[]
            pending=[((),Fraction(1))]
            while pending:
                word,rw=pending.pop()
                if rw<=r:
                    stopped.append((word,rw))
                else:
                    pending.extend((word+(i,),rw*ri) for i,ri in enumerate(scales))
            self.assertEqual(sum(rw for _,rw in stopped),1)
            self.assertTrue(all(r/4<rw<=r for _,rw in stopped))
            words={word for word,_ in stopped}
            self.assertEqual(len(words),len(stopped))
            self.assertTrue(all(word[:j] not in words
                                for word in words for j in range(len(word))))
        # Mass squared bound for finite dyadic partitions.
        for weights in product(range(4),repeat=5):
            m=sum(weights)
            self.assertGreaterEqual(5*sum(w*w for w in weights),m*m)
        # Exact value for uniform probability on [0,1] at t=1/2.
        self.assertEqual(2/((1-Fraction(1,2))*(2-Fraction(1,2))),Fraction(8,3))
        # For t>=d, truncated geometric layer sum diverges.
        for d in range(1,5):
            for t in (d,d+1):
                values=[sum(Fraction(2)**((t-d)*j) for j in range(n)) for n in range(1,9)]
                self.assertTrue(all(b>a for a,b in zip(values,values[1:])))
                self.assertGreaterEqual(values[-1],8)
        src=SOURCE.with_name("06-frostman-energie-i-fraktale.tex").read_text()
        for label in ("thm:gmt06-selfsimilar-existence","thm:gmt06-selfsimilar-dimensions",
                      "thm:gmt06-energy-minimizer","thm:gmt06-energy-ambient",
                      "cor:gmt06-capacity-dimension"):
            self.assertIn(r"\label{"+label+"}",src)
        self.assertIn(r"\label{ex:gmt06-cantor-critical-energy}",src)
        for n in range(1,12):
            # Uniform weights attain the Cauchy-Schwarz lower bound for all
            # 2**n cylinder masses; at critical exponent each scale contributes
            # a positive, scale-independent lower bound.
            mass=Fraction(1,2**n)
            self.assertEqual((2**n)*mass*mass,Fraction(1,2**n))
            self.assertEqual((2**n)*mass*mass * (2**n),1)
        self.assertIn(r"\ref{thm:gmt06-selfsimilar-dimensions}",src)
        self.assertIn(r"\sum_{w\in\mathcal W(r)}r_w^s=1",src)

    def test_source(self):
        s="\n".join(x.read_text(encoding="utf8") for x in [SOURCE, SOURCE.with_name("05-wymiary-hausdorffa-minkowskiego-i-pakowania.tex"), SOURCE.with_name("06-frostman-energie-i-fraktale.tex")])
        labels=re.findall(r"\\label\{([^}]+)\}",s)
        self.assertEqual(len(labels),len(set(labels)))
        for token in (r"n\ge j(r)",r"miary $\mu_n$ są atomowe",r"\lambda_1(F)=1/2",
                      r"c_dd^{d/2}",r"s<t<a",r"\mu(\{x\})=0",r"\mu_n(Q)=m_n(Q)",r"cor:energy-dimension-26",r"\mu(I\cap C)=2^{-n}"):
            self.assertIn(token,s)
        stack=[]
        for m in re.finditer(r"\\(begin|end)\{([^}]+)\}",s):
            if m[1]=="begin":
                stack.append(m[2])
            else:
                self.assertEqual(stack.pop(),m[2])
        self.assertFalse(stack)
        known = set(labels)
        for path in list(SOURCE.parent.glob("[0-9][0-9]-*.tex")) + list((SOURCE.parent.parent / "measure_theory").glob("[0-9][0-9]-*.tex")):
            known.update(re.findall(r"\\label\{([^}]+)\}", path.read_text(encoding="utf-8")))
        refs = set(re.findall(r"\\(?:ref|eqref)\{([^}]+)\}", s))
        self.assertFalse(refs - known, f"Missing references: {sorted(refs - known)}")
        self.assertNotIn(r"\atlasref{CAL-", s)
        self.assertIn(r"\atlasref{ME-22::lem:compact-prob-22}", s)
        self.assertIn(r"\eta_n=\mu_n/b_n", s)


if __name__=="__main__":
    unittest.main()
