"""Finite checks for consistency operators, relevant matrix and residuals."""
import itertools
import unittest


def subsets(n):
    return [frozenset(i for i in range(n) if m>>i&1) for m in range(1<<n)]


class RelevantAudit(unittest.TestCase):
    def test_consistency_operator_and_independent_atoms(self):
        four=list(itertools.product((0,1), repeat=2))
        t,f,b,n=(1,0),(0,1),(1,1),(0,0)
        con=lambda a:f if a==b else t
        self.assertEqual(con(f),t)
        self.assertEqual(con(b),f)
        self.assertTrue(all(x<=y for x,y in zip(f,b)))
        self.assertFalse(all(x<=y for x,y in zip(con(f),con(b))))
        self.assertEqual({a for a in four if con(a)==t and max(a)==1},{f,t})

    def test_belnap_subalgebras(self):
        # The table is stored by columns, with the published signed zero
        # retained as a distinct symbol. Maddux (2010), Table 1.
        labels=['-3','-2','-1','-0','+0','+1','+2','+3']
        cols=[
            '+3 -3 -3 -3 -3 -3 -3 -3',
            '+3 +2 -3 -3 -2 -3 -2 -3',
            '+3 -3 +1 -3 -1 -1 -3 -3',
            '+3 +2 +1 +0 -0 -1 -2 -3',
            '+3 -3 -3 -3 +0 -3 -3 -3',
            '+3 -3 +1 -3 +1 +1 -3 -3',
            '+3 +2 -3 -3 +2 -3 +2 -3',
            '+3 +3 +3 +3 +3 +3 +3 +3',
        ]
        imp=lambda a,b:cols[labels.index(b)].split()[labels.index(a)]
        for i in ('1','2'):
            mi,pi='-'+i,'+'+i
            self.assertEqual([imp(mi,mi),imp(mi,pi),imp(pi,mi),imp(pi,pi)],[pi,pi,mi,pi])
        for a,b in itertools.product(('-1','+1'),('-2','+2')):
            self.assertEqual(imp(a,b),'-3')

    def test_relational_residuation_and_adjunction(self):
        for n in (1,2):
            allsets=subsets(n)
            triples=list(itertools.product(range(n),repeat=3))
            for mask in range(1<<len(triples)):
                r=[v for i,v in enumerate(triples) if mask>>i&1]
                fusion=lambda x,y:frozenset(c for a,b,c in r if a in x and b in y)
                res=lambda z,y:frozenset(a for a in range(n)
                                         if all(b not in y or c in z for aa,b,c in r if aa==a))
                for x,y,z in itertools.product(allsets,repeat=3):
                    self.assertEqual(fusion(x,y)<=z,x<=res(z,y))
                    self.assertEqual(fusion(x|z,y),fusion(x,y)|fusion(z,y))
                    self.assertEqual(res(x&z,y),res(x,y)&res(z,y))
