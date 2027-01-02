"""Finite regression of the tree unravelling for intuitionistic Kripke models."""
from itertools import combinations, product
from functools import lru_cache
import unittest


def rooted_posets(n):
    edges = list(combinations(range(n), 2))
    for mask in range(1 << len(edges)):
        le = {(i,i) for i in range(n)}
        le |= {e for i,e in enumerate(edges) if mask & (1<<i)}
        if not all((0,j) in le for j in range(n)):
            continue
        if not all((i,k) in le for i,j in le for jj,k in le if j==jj):
            continue
        yield le


def ups(n, le):
    for mask in range(1<<n):
        U = {i for i in range(n) if mask & (1<<i)}
        if all(i not in U or j in U for i,j in le):
            yield U


class NCL03Regression(unittest.TestCase):
    def test_tree_morphism_preserves_implication(self):
        p,q,bot='p','q','bot'
        forms=[p,q,bot,('imp',p,q),('imp',p,bot),('imp',('imp',p,bot),bot),
               ('imp',('imp',p,q),p),
               ('and',('imp',p,q),('or',q,('imp',q,bot))),
               ('imp',('or',p,q),('or',('imp',p,q),('imp',q,p)))]
        checked=0
        for n in range(1,5):
            for le in rooted_posets(n):
                tree=[(0,)]
                for chain in tree:
                    tree.extend(chain+(j,) for j in range(n)
                                if j != chain[-1] and (chain[-1],j) in le)
                t_le={(x,y) for x,y in product(tree,repeat=2) if y[:len(x)]==x}
                for x in tree:
                    for y in range(n):
                        if (x[-1],y) in le:
                            self.assertTrue(any((x,z) in t_le and z[-1]==y for z in tree))
                for P,Q in product(list(ups(n,le)),repeat=2):
                    def evaluator(worlds,rel,val):
                        @lru_cache(None)
                        def ev(w,f):
                            if f == bot: return False
                            if isinstance(f,str): return w in val[f]
                            op,a,b=f
                            if op=='and':return ev(w,a) and ev(w,b)
                            if op=='or':return ev(w,a) or ev(w,b)
                            return all(not ev(v,a) or ev(v,b)
                                       for v in worlds if (w,v) in rel)
                        return ev
                    old=evaluator(range(n),le,{p:P,q:Q})
                    new=evaluator(tree,t_le,{p:{x for x in tree if x[-1] in P},
                                            q:{x for x in tree if x[-1] in Q}})
                    for x,f in product(tree,forms):
                        self.assertEqual(new(x,f),old(x[-1],f))
                    checked+=1
        self.assertGreater(checked,100)
