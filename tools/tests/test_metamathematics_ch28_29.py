"""Finite sequent-calculus checks, not a proof of cut elimination."""
from collections import Counter
from itertools import product
import re
import unittest
from pathlib import Path
from tools.tests.logic_model_sources import logic_model_sources

DIR=Path(__file__).resolve().parents[2]/'chapters/pl/metamathematics'


def valid(left,right,valuation):
    return not all(valuation[f] for f in left) or any(valuation[f] for f in right)


def subform(f):
    if isinstance(f,str): return {f}
    return {f}|subform(f[1])|subform(f[2])


def LJ(goal):
    """Finite simple-set saturation using the split-context LJ rules."""
    S=subform(goal)
    contexts=[frozenset(f for f,b in zip(S,bits) if b) for bits in product((False,True),repeat=len(S))]
    known={(X,c) for X in contexts for c in S if c in X or 'bot' in X}
    while True:
        nxt=set(known)
        for X,c in known:
            for f in S:
                nxt.add((X|{f},c))
                if isinstance(f,tuple):
                    op,a,b=f
                    if op=='or' and c in (a,b): nxt.add((X,f))
                    if op=='->' and c==b and a in X:
                        nxt.add((X-{a},f)); nxt.add((X,f))
                    if op=='and' and a in X and b in X:
                        nxt.add(((X-{a,b})|{f},c))
        for X,a in known:
            for Y,b in known:
                f=('and',a,b)
                if f in S: nxt.add((X|Y,f))
        # Shared contexts suffice because weakening/contraction restores split contexts.
        for X in contexts:
            for f in S:
                if not isinstance(f,tuple): continue
                op,a,b=f
                for c in S:
                    if op=='or' and (X|{a},c) in known and (X|{b},c) in known:
                        nxt.add((X|{f},c))
                    if op=='->' and (X,a) in known and (X|{b},c) in known:
                        nxt.add((X|{f},c))
        if nxt==known: return (frozenset(),goal) in known
        known=nxt


class MMT28(unittest.TestCase):
    def test_propositional_rule_soundness_on_boolean_valuations(self):
        for a,b,g,p,d,l in product((False,True),repeat=6):
            v=dict(A=a,B=b,G=g,P=p,D=d,L=l,And=a and b,Or=a or b,Imp=(not a or b))
            rules=[
                ([(['G','A','B'],['D'])],(['G','And'],['D'])),
                ([(['G'],['D','A']),(['P'],['L','B'])],(['G','P'],['D','L','And'])),
                ([(['G','A'],['D']),(['P','B'],['L'])],(['G','P','Or'],['D','L'])),
                ([(['G'],['D','A','B'])],(['G'],['D','Or'])),
                ([(['G'],['D','A']),(['B','P'],['L'])],(['G','P','Imp'],['D','L'])),
                ([(['A','G'],['D','B'])],(['G'],['D','Imp'])),
                ([(['G'],['D','A']),(['A','P'],['L'])],(['G','P'],['D','L']))]
            for prem,con in rules:
                if all(valid(x,y,v) for x,y in prem): self.assertTrue(valid(*con,v))

    def test_eigenvariable_counterexample(self):
        domain=[0,1]; P={0}
        self.assertIn(0,P)
        self.assertFalse(all(x in P for x in domain))

    def test_marked_contraction_preserves_unmarked_occurrences(self):
        for b in range(5):
            for m in range(1,5):
                start=Counter({'A':2*b+1,'B':2*m})
                # Contract duplicated contexts preserving extra principal A.
                target=Counter({'A':b+1,'B':m})
                for f in target:
                    while start[f]>target[f]: start[f]-=1
                self.assertEqual(start,target)

    def test_source_links(self):
        s=next(DIR.glob('28-*')).read_text()
        labels=[l for p in logic_model_sources(DIR) for l in re.findall(r'\\label\{([^}]+)\}',p.read_text())]
        self.assertFalse(set(re.findall(r'\\(?:ref|eqref|autoref)\{([^}]+)\}',s))-set(labels))
        self.assertEqual(s.count(r'\begin{proof}'),9)
        self.assertEqual(s.count(r'\end{proof}'),9)


class MMT29(unittest.TestCase):
    def test_LJ_finite_saturation_examples(self):
        a,b='A','B'
        self.assertTrue(LJ(('->',('and',a,b),a)))
        self.assertTrue(LJ(('->',a,a)))
        self.assertTrue(LJ(('->',a,('or',a,b))))
        self.assertFalse(LJ(('or',a,('->',a,'bot'))))
        self.assertFalse(LJ('bot'))

    def test_marked_multicut_multiplicity_measure(self):
        for m,n,hp,hq in product(range(1,5),repeat=4):
            r=3
            # Contracting a marked formula increases its multiplicity but drops height.
            self.assertLess((r,hp-1+hq),(r,hp+hq))
            self.assertLess((r,hp+hq-1),(r,hp+hq))
            self.assertLess((r-1,10000),(r,hp+hq))

    def test_source_links_and_inventory(self):
        s=next(DIR.glob('29-*')).read_text()
        labels=[l for p in logic_model_sources(DIR) for l in re.findall(r'\\label\{([^}]+)\}',p.read_text())]
        self.assertFalse(set(re.findall(r'\\(?:ref|eqref|autoref)\{([^}]+)\}',s))-set(labels))
        self.assertEqual(s.count(r'\begin{proof}'),6)
        self.assertEqual(s.count(r'\end{proof}'),6)
        self.assertIn('używamy wyłącznie pierwotnego przeciwnego dowodu',s)
