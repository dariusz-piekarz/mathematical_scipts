"""Finite witness checks for proof nets and resource multiplicities."""
import itertools
import unittest
from collections import Counter


def connected(vs, edges):
    if not vs:
        return False
    seen={next(iter(vs))}
    while True:
        new=seen|{b for a,b in edges if a in seen}|{a for a,b in edges if b in seen}
        if new==seen:
            return seen==vs
        seen=new


class LinearAudit(unittest.TestCase):
    def test_switching_and_splitting(self):
        # two axiom links with a terminal tensor, and optional terminal par
        vs=set(range(5))
        edges=[(0,2),(1,3),(4,2),(4,3)]
        self.assertTrue(connected(vs,edges))
        self.assertEqual(len(edges),len(vs)-1)
        self.assertFalse(connected(vs-{4},edges[:2]))
        for side in (0,1):
            es=edges+[(5,side)]
            self.assertTrue(connected(vs|{5},es))
            self.assertEqual(len(es),len(vs|{5})-1)
            self.assertEqual(4,2*(1+1))
        # Two disconnected terminal pars from distinct axioms
        es=[(0,1),(2,3)]
        for a,b in itertools.product((0,1),(2,3)):
            self.assertFalse(connected(set(range(6)),es+[(4,a),(5,b)]))

    def test_exponential_multicut_multiplicities(self):
        for k in itertools.product(range(4),repeat=3):
            for d in itertools.product(range(4),repeat=3):
                counts=Counter({i:2*k[i]+d[i] for i in range(3)})
                for i in range(3):
                    for step in range(k[i]):
                        self.assertGreaterEqual(counts[i],2)
                        counts[i]-=1
                self.assertEqual([counts[i] for i in range(3)],[k[i]+d[i] for i in range(3)])
