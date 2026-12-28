"""Finite regressions for actual MMT-23/24 (not the legacy LST-numbered MOD tests).
These check particular constructions, not the general mathematical theorems.
"""
import unittest
from itertools import product
from pathlib import Path
import re
import math

ROOT = Path(__file__).resolve().parents[2]
DIR = ROOT / "chapters/pl/metamathematics"


def pair(x, y):
    return (x + y) * (x + y + 1) // 2 + y


def unpair(n):
    s = (math.isqrt(8*n+1)-1)//2
    y = n - s*(s+1)//2
    return s-y, y


def run(program, x, d=3, bound=200):
    registers = [x] + [0]*(d-1)
    j = 0
    for _ in range(bound+1):
        kind, *args = program[j]
        if kind == "H": return registers[0]
        if kind == "I":
            i, j = args
            registers[i] += 1
        else:
            i, z, k = args
            if registers[i] == 0: j = z
            else:
                registers[i] -= 1
                j = k
    return None


def fix_input(program, x):
    # Initial zeroing of r0, then x increments, relocated instructions
    # with a halt continuation that zeroes r0.
    prefix = [("D", 0, 1, 0)] + [("I", 0, j+2) for j in range(x)]
    offset = len(prefix)
    zero_exit = offset+len(program)
    body = []
    for ins in program:
        kind, *args = ins
        if kind == "I":
            i,j=args; body.append(("I",i,j+offset))
        elif kind == "D":
            i,j,k=args; body.append(("D",i,j+offset,k+offset))
        else:
            body.append(("D",2,zero_exit,zero_exit))
    return prefix+body+[("D",0,zero_exit+1,zero_exit),("H",)]


class MMT23(unittest.TestCase):
    def test_pair_inverse(self):
        for x,y in product(range(80),repeat=2):
            self.assertEqual(unpair(pair(x,y)),(x,y))
        for n in range(5000):
            self.assertEqual(pair(*unpair(n)),n)

    def test_constant_specialization(self):
        # P halts exactly on 0, else loops. The compiler ignores its own input.
        program = [("D",0,1,2),("H",),("D",1,2,2)]
        for x,y in product(range(8),repeat=2):
            self.assertEqual(run(fix_input(program,x),y),0 if x==0 else None)

    def test_register_tape_codec_and_instruction(self):
        for vals in product(range(4),repeat=3):
            tape = "#"+"#".join("1"*v for v in vals)+"#"
            for i in range(3):
                blocks=tape[1:-1].split("#")
                start=1+sum(len(b)+1 for b in blocks[:i])
                end=start+len(blocks[i])
                inc=tape[:end]+"1"+tape[end:]
                dec=tape[:start]+tape[start+1:] if vals[i] else tape
                exp=list(vals);exp[i]+=1
                self.assertEqual([len(x) for x in inc[1:-1].split("#")],exp)
                exp=list(vals);exp[i]=max(0,exp[i]-1)
                self.assertEqual([len(x) for x in dec[1:-1].split("#")],exp)
                self.assertEqual(tape[1:1+vals[0]],"1"*vals[0])

    def test_sources_actual_owner(self):
        t=(DIR/"23-rownowaznosc-modeli-obliczen-i-redukcje.tex").read_text()
        for label in ("thm:mmt-model-equivalence","thm:mmt-halting-complete",
                      "thm:mmt-rice","thm:mmt-turing-reduction"):
            self.assertEqual(t.count(r"\label{"+label+"}"),1)
        self.assertIn("arności $k=0$", t)
        self.assertIn("nie wymagają zakończenia symulowanego obliczenia", t)


# de Bruijn indices for bound variables; free names are strings.
def v(x): return ("v",x)
def lam(t): return ("l",t)
def app(t,*args):
    for a in args: t=("a",t,a)
    return t


def shift(t, delta, cutoff=0):
    if t[0]=="v":
        x=t[1]
        return v(x+delta if isinstance(x,int) and x>=cutoff else x)
    if t[0]=="l": return lam(shift(t[1],delta,cutoff+1))
    return app(shift(t[1],delta,cutoff),shift(t[2],delta,cutoff))


def subst(t, i, replacement, depth=0):
    if t[0]=="v":
        return shift(replacement,depth) if t[1]==i+depth else t
    if t[0]=="l": return lam(subst(t[1],i,replacement,depth+1))
    return app(subst(t[1],i,replacement,depth),subst(t[2],i,replacement,depth))


def step(t):
    if t[0]=="v": return None
    if t[0]=="l":
        x=step(t[1]); return None if x is None else lam(x)
    f,x=t[1:]
    if f[0]=="l": return shift(subst(f[1],0,shift(x,1)),-1)
    z=step(f)
    if z is not None: return app(z,x)
    z=step(x)
    return None if z is None else app(f,z)


def normalize(t, bound=5000):
    for _ in range(bound):
        u=step(t)
        if u is None: return t
        t=u
    return None


def named(t, env=()):
    if isinstance(t,str): return v(env.index(t) if t in env else t)
    if t[0]=="lam": return lam(named(t[2],(t[1],)+env))
    if t[0]=="app": return app(*(named(a,env) for a in t[1:]))
    raise ValueError(t)


def L(names, body):
    for name in reversed(names): body=("lam",name,body)
    return body


def A(*ts): return ("app",)+ts


def numeral(n):
    x=v(0)
    for _ in range(n): x=app(v(1),x)
    return lam(lam(x))


TRUE=named(L("ab","a"));FALSE=named(L("ab","b"))
IF=named(L("buv",A("b","u","v")))
S=named(L("nfx",A("f",A("n","f","x"))))
ADD=named(L("mnfx",A("m","f",A("n","f","x"))))
MUL=named(L("mnfx",A("m",A("n","f"),"x")))
PAIR=named(L("abp",A("p","a","b")))
FST=lam(app(v(0),TRUE));SND=lam(app(v(0),FALSE))
Z=lam(app(v(0),lam(FALSE),TRUE))
G=lam(app(PAIR,app(SND,v(0)),app(S,app(SND,v(0)))))
P=lam(app(FST,app(v(0),G,app(PAIR,numeral(0),numeral(0)))))
D=lam(app(v(0),v(0)));OMEGA=app(D,D)


class MMT24(unittest.TestCase):
    def test_capture_avoidance(self):
        self.assertEqual(normalize(app(lam(lam(v(1))),v("y"))),lam(v("y")))

    def test_normal_order_ignores_divergence(self):
        self.assertEqual(step(OMEGA),OMEGA)
        self.assertEqual(normalize(app(lam(v("a")),OMEGA)),v("a"))
        self.assertEqual(normalize(app(IF,TRUE,v("a"),OMEGA)),v("a"))
        self.assertEqual(normalize(app(IF,FALSE,OMEGA,v("b"))),v("b"))

    def test_succ_add_multiply(self):
        for m,n in product(range(5),repeat=2):
            self.assertEqual(normalize(app(S,numeral(m))),numeral(m+1))
            self.assertEqual(normalize(app(ADD,numeral(m),numeral(n))),numeral(m+n))
            self.assertEqual(normalize(app(MUL,numeral(m),numeral(n))),numeral(m*n))

    def test_predecessor_and_zero(self):
        for n in range(8):
            self.assertEqual(normalize(app(Z,numeral(n))),TRUE if n==0 else FALSE)
            self.assertEqual(normalize(app(P,numeral(n))),numeral(max(n-1,0)))

    def test_pair_projections(self):
        for a,b in product(range(5),repeat=2):
            p=app(PAIR,numeral(a),numeral(b))
            self.assertEqual(normalize(app(FST,p)),numeral(a))
            self.assertEqual(normalize(app(SND,p)),numeral(b))

    def test_source_actual_lambda(self):
        t=(DIR/"24-rachunek-lambda.tex").read_text()
        for label in ("thm:mmt-lambda-church-rosser","thm:mmt-lambda-normal-order",
                      "lem:mmt-lambda-branch","thm:mmt-lambda-computability"):
            self.assertEqual(t.count(r"\label{"+label+"}"),1)
        self.assertIn("porządku leksykograficznego",t)
        self.assertIn("nie istnieje żadna postać normalna",t)


if __name__=="__main__":
    unittest.main()
