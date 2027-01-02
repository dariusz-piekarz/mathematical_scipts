"""Finite semantic checks for the modal syntax audit."""
import itertools
import unittest


def subsets(xs):
    xs = tuple(xs)
    for mask in range(1 << len(xs)):
        yield frozenset(x for i,x in enumerate(xs) if mask >> i & 1)


def box(r, x):
    return frozenset(i for i,succ in enumerate(r) if set(succ)<=x)


def dia(r, x):
    return frozenset(i for i,succ in enumerate(r) if set(succ)&x)


class ModalAudit(unittest.TestCase):
    def test_s5_type_algebra(self):
        for n in range(3):
            ts = tuple(itertools.product((0,1), repeat=n))
            p = [(t,s) for s in subsets(ts) for t in s]
            self.assertEqual(len(p), len(ts)*2**(len(ts)-1))
            idx = {x:i for i,x in enumerate(p)}
            r = [set(idx[u,s] for u in s) for t,s in p]
            full = frozenset(range(len(p)))
            # Exhaustive for n<=1; for n=2 check each one-bit omission,
            # each individual type, and Boolean cells from all blocks.
            es = list(subsets(full)) if n<=1 else (
                [frozenset(),full]+[frozenset({i}) for i in full]+
                [full-{i} for i in full]+[frozenset(x) for x in r])
            for e in es:
                b = box(r,e)
                self.assertEqual(b,frozenset(i for i,(t,s) in enumerate(p)
                                             if all(idx[u,s] in e for u in s)))
                self.assertEqual(box(r,b),b)
                self.assertTrue(b<=e)
                self.assertEqual(dia(r,e),full-box(r,full-e))
                self.assertEqual(box(r,dia(r,e)),dia(r,e))

    def test_sharp_bound(self):
        for n in range(4):
            ts = tuple(itertools.product((0,1), repeat=n))
            for s in subsets(ts):
                if not s:
                    continue
                # Possibility of each type in a full cluster means that
                # each type occurs, so exactly the full cluster falsifies A_n.
                result = all(t in s for t in ts)
                self.assertEqual(result,len(s)==2**n)

    def test_all_reflexive_transitive_small_frames_modal_filters(self):
        for n in range(1,4):
            points = frozenset(range(n))
            edges = [(i,j) for i in points for j in points if i!=j]
            for es in subsets(edges):
                le = set(es)|{(i,i) for i in points}
                if not all((i,k) in le for i,j in le for j2,k in le if j==j2):
                    continue
                r = [set(j for a,j in le if a==i) for i in points]
                allsets = list(subsets(points))
                for u in allsets:
                    f = [a for a in allsets if u<=a]
                    self.assertEqual(all(box(r,a) in f for a in f),box(r,u)==u)
