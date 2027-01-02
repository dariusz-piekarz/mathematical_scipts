"""Finite witness checks for downset completions and structural rules."""
import itertools
import unittest


def subsets(n):
    return [frozenset(i for i in range(n) if k>>i&1) for k in range(1<<n)]


class SubstructuralAudit(unittest.TestCase):
    def test_downset_completion_finite_chains(self):
        for n in (1,2,3):
            vals=range(n)
            # All binary operation tables, with a preselected unit, on a
            # finite chain; check monotonicity and residual existence.
            for table in itertools.product(vals, repeat=n*n):
                mult=lambda a,b:table[a*n+b]
                for e in vals:
                    if not all(mult(e,a)==a==mult(a,e) for a in vals):
                        continue
                    if any(mult(mult(a,b),c)!=mult(a,mult(b,c))
                           for a,b,c in itertools.product(vals,repeat=3)):
                        continue
                    if any(mult(a,b)>mult(a2,b2)
                           for a,b,a2,b2 in itertools.product(vals,repeat=4)
                           if a<=a2 and b<=b2):
                        continue
                    if any(not any(mult(a,b)<=c for b in vals) or
                           not any(mult(b,a)<=c for b in vals)
                           for a,c in itertools.product(vals,repeat=2)):
                        continue
                    ds=[frozenset(range(k)) for k in range(n+1)]
                    down=lambda a:frozenset(range(a+1))
                    mul=lambda x,y:frozenset(c for a in x for b in y
                                            for c in vals if c<=mult(a,b))
                    lres=lambda x,z:frozenset(u for u in vals if all(mult(a,u) in z for a in x))
                    rres=lambda z,y:frozenset(u for u in vals if all(mult(u,b) in z for b in y))
                    for a,b in itertools.product(vals,repeat=2):
                        self.assertEqual(mul(down(a),down(b)),down(mult(a,b)))
                        self.assertEqual(lres(down(a),down(b)),down(max(u for u in vals if mult(a,u)<=b)))
                        self.assertEqual(rres(down(b),down(a)),down(max(u for u in vals if mult(u,a)<=b)))
                    for x,y,z in itertools.product(ds,repeat=3):
                        self.assertEqual(mul(mul(x,y),z),mul(x,mul(y,z)))
                        self.assertEqual(mul(x,y)<=z,y<=lres(x,z))
                        self.assertEqual(mul(x,y)<=z,x<=rres(z,y))
                    if all(a<=e for a in vals):
                        self.assertEqual(down(e),frozenset(vals))
                    if all(a<=mult(a,a) for a in vals):
                        self.assertTrue(all(x<=mul(x,x) for x in ds))

    def test_wc_implies_exchange_for_meet_monoids(self):
        # Finite powerset lattice with meet as its carefully typed product.
        for n in range(1,4):
            h=subsets(n)
            for a,b,c in itertools.product(h,repeat=3):
                self.assertEqual(a&b,b&a)
                self.assertEqual(c<=a&b,c<=a and c<=b)
