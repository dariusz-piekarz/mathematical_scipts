"""Finite models for bounded Lipschitz nets and Prokhorov mass pullback."""
from fractions import Fraction
import itertools
import unittest


class TestME22Audit(unittest.TestCase):
    def test_bounded_lipschitz_finite_net_estimate(self):
        points=range(5)
        step=Fraction(1,4)
        vals=[Fraction(j,4) for j in range(-4,5)]
        candidates=[f for f in itertools.product(vals,repeat=5)
                    if all(abs(f[i]-f[i+1])<=step for i in range(4))]
        groups={}
        # K = {0, 1/4, 1/2}; the larger neighborhood includes 3/4.
        for f in candidates:
            signature=(f[0],f[1],f[2])
            groups.setdefault(signature,f)
        for f in candidates:
            g=groups[(f[0],f[1],f[2])]
            self.assertTrue(all(f[i]==g[i] for i in (0,1,2)))
            self.assertLessEqual(abs(f[3]-g[3]),2*step)
            self.assertTrue(all(abs(f[i]-g[i])<=2 for i in points))

    def test_pullback_of_supported_mass_in_finite_model(self):
        for weights in itertools.product(range(1,4),repeat=4):
            total=sum(weights)
            nu=[Fraction(w,total) for w in weights]+[Fraction(0)]
            embedding={0:2,1:0,2:3,3:1}
            mu={i:nu[j] for i,j in embedding.items()}
            for bits in range(32):
                B={j for j in range(5) if bits>>j&1}
                self.assertEqual(sum(m for i,m in mu.items() if embedding[i] in B),
                                 sum(nu[j] for j in B))
