"""Finite models for signed Stieltjes variation and complex integration."""
import itertools
import unittest


class TestME16Audit(unittest.TestCase):
    def test_signed_stieltjes_variation_at_all_intervals(self):
        for increments in itertools.product(range(-2, 3), repeat=4):
            g = [7]
            for d in increments:
                g.append(g[-1] + d)
            for s in range(4):
                for t in range(s + 1, 5):
                    candidates = []
                    for mask in range(1 << (t - s - 1)):
                        nodes = [s] + [j for j in range(s+1, t)
                                       if mask & (1 << (j-s-1))] + [t]
                        candidates.append(sum(abs(g[y]-g[x])
                                              for x, y in zip(nodes, nodes[1:])))
                    self.assertEqual(max(candidates), sum(abs(d) for d in increments[s:t]))
                    self.assertEqual(g[t] - g[s], sum(increments[s:t]))

    def test_complex_integral_four_jordan_parts(self):
        vals = [0, 1, -1, 1j, -1j, 1+1j]
        for a,b,f,h in itertools.product(vals, repeat=4):
            mass, integrand = [a,b], [f,h]
            jordan = sum(v*max(z.real,0) for z,v in zip(mass,integrand)) \
                -sum(v*max(-z.real,0) for z,v in zip(mass,integrand)) \
                +1j*sum(v*max(z.imag,0) for z,v in zip(mass,integrand)) \
                -1j*sum(v*max(-z.imag,0) for z,v in zip(mass,integrand))
            self.assertEqual(jordan, a*f+b*h)
            self.assertLessEqual(abs(jordan), abs(a)*abs(f)+abs(b)*abs(h)+1e-12)
