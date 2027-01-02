"""Finite witness checks supporting, but not replacing, proof audits."""
import itertools
import unittest


def subsets(xs):
    xs=tuple(xs)
    for mask in range(1<<len(xs)):
        yield frozenset(x for i,x in enumerate(xs) if mask>>i&1)


def box(r,a):
    return frozenset(i for i,s in enumerate(r) if s<=a)


def dia(r,a):
    return frozenset(i for i,s in enumerate(r) if s&a)


def euclidean(r):
    return all(r[x]<=r[y] for x in range(len(r)) for y in r[x])


class KripkeAudit(unittest.TestCase):
    def test_euclidean_sharp_bound(self):
        for m in (1,2,3):
            typ=list(itertools.product((0,1), repeat=m))
            n=len(typ)
            r=[frozenset({1})]+[frozenset(range(1,n+1))]*n
            self.assertTrue(euclidean(r))
            truth=[frozenset({i+1}) for i,t in enumerate(typ)]
            self.assertTrue(all(0 in dia(r,dia(r,v)) for v in truth))
            self.assertNotIn(0,dia(r,truth[1]))
        # Every labelled finite Euclidean relation on up to 3 states:
        # for one variable the witness needs all three states.
        for n in range(1,4):
            for r in itertools.product(subsets(range(n)), repeat=n):
                if not euclidean(r):
                    continue
                full=frozenset(range(n))
                for p in subsets(full):
                    hits=(dia(r,dia(r,p)) & dia(r,dia(r,full-p))) - dia(r,p)
                    if hits:
                        self.assertGreaterEqual(n,3)

    def test_euclidean_reduction_all_three_state_frames(self):
        for n in range(1,4):
            for r in itertools.product(subsets(range(n)), repeat=n):
                if not euclidean(r):
                    continue
                for w in range(n):
                    if not r[w]:
                        continue
                    d=next(iter(r[w]))
                    c=r[d]
                    self.assertTrue(r[w]<=c)
                    self.assertTrue(all(r[v]==c for v in c))
                    for p in subsets(range(n)):
                        rep={}
                        for v in sorted(c, key=lambda x:(x!=w,x not in r[w],x)):
                            rep.setdefault(v in p,v)
                        e=set(rep.values())
                        f={v:rep[v in p] for v in c}
                        f[w]=w
                        u=e|{w}
                        self.assertEqual(set(f.values()),u)
                        for v in c|{w}:
                            self.assertEqual({f[y] for y in r[v]},r[f[v]]&u)
                            self.assertEqual(v in p,f[v] in p)

    def test_sahlqvist_confluence_minimal_valuation(self):
        for n in range(1,4):
            for r in itertools.product(subsets(range(n)), repeat=n):
                full=frozenset(range(n))
                for x in range(n):
                    correspondence=all(r[y]&r[z] for y in r[x] for z in r[x])
                    validity=all(x not in dia(r,box(r,p)) or x in box(r,dia(r,p)) for p in subsets(full))
                    self.assertEqual(correspondence,validity)
