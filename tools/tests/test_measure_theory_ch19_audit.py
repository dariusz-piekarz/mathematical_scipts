"""Finite models for exact-level NP tests and entropy including null atoms."""
from fractions import Fraction
import itertools
import math
import unittest


class TestME19Audit(unittest.TestCase):
    def test_exact_level_threshold_with_singular_mass(self):
        for P0,Q0 in itertools.product(itertools.product(range(3),repeat=3),repeat=2):
            if not sum(P0) or not sum(Q0):
                continue
            P=[Fraction(x,sum(P0)) for x in P0]
            Q=[Fraction(x,sum(Q0)) for x in Q0]
            levels=sorted({Q[i]/P[i] for i in range(3) if P[i]},reverse=True)
            for alpha in [Fraction(0),Fraction(1,4),Fraction(1,2),Fraction(3,4),Fraction(1)]:
                star=[Fraction(int(P[i]==0 and Q[i]>0)) for i in range(3)]
                remaining=alpha
                for c in levels:
                    group=[i for i in range(3) if P[i] and Q[i]/P[i]==c]
                    mass=sum(P[i] for i in group)
                    gamma=min(Fraction(1),remaining/mass)
                    for i in group: star[i]=gamma
                    remaining-=gamma*mass
                self.assertEqual(sum(p*z for p,z in zip(P,star)),alpha)
                for phi in itertools.product([Fraction(0),Fraction(1,2),Fraction(1)],repeat=3):
                    if sum(p*z for p,z in zip(P,phi))<=alpha:
                        self.assertLessEqual(sum(q*z for q,z in zip(Q,phi)),
                                             sum(q*z for q,z in zip(Q,star)))

    def test_entropy_tangent_at_zero_and_positive_rational(self):
        for a in range(1,51):
            a=Fraction(a,10)
            for t in range(0,51):
                t=Fraction(t,10)
                psi=float(t)*math.log(t)-float(t)+1 if t else 1.0
                tangent=float(t)*math.log(a)-float(a)+1
                self.assertLessEqual(tangent,psi+1e-12)
        for t in [Fraction(0), Fraction(1,7), Fraction(2,3), Fraction(2)]:
            psi=float(t)*math.log(t)-float(t)+1 if t else 1.0
            a=t if t else Fraction(1,10**6)
            tangent=float(t)*math.log(a)-float(a)+1
            self.assertLessEqual(abs(psi-tangent),1.1e-6)
