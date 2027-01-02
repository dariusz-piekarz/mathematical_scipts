"""Execute the candidate's exact listing and compare with a reference dictionary."""
from itertools import permutations
from pathlib import Path
from random import Random
import re

base = Path(__file__).parent
chapter = (base / "03-binarne-drzewa-poszukiwan.tex").read_text()
fragment = (base.parent / "migration_parts/GW-02-AGRF-03-bst.tex").read_text()
code, = re.findall(r"\\begin\{lstlisting\}\[style=python\]\n(.*?)\\end\{lstlisting\}", chapter, re.S)
ns = {}
exec(compile(code, "<AGRF-03 listing>", "exec"), ns)
insert, remove, find = ns["insert"], ns["remove"], ns["find"]

def check(t, model):
    visited = set()
    def walk(v, lo=None, hi=None):
        if v is None:
            return []
        assert id(v) not in visited
        visited.add(id(v))
        assert lo is None or lo < v.k
        assert hi is None or v.k < hi
        return walk(v.left, lo, v.k) + [(v.k, v.value)] + walk(v.right, v.k, hi)
    assert walk(t) == sorted(model.items())
    for k in model:
        v = find(t, k)
        assert v is not None and v.k == k and v.value == model[k]
    assert find(t, 100000) is None

def build(seq):
    t = None
    d = {}
    for a in seq:
        t = insert(t, a, str(a))
        d[a] = str(a)
        check(t, d)
        # Repeated key leaves original value and node count intact.
        t = insert(t, a, "duplicate")
        check(t, d)
    return t, d

count = 0
for n in range(7):
    for seq in permutations(range(n)):
        t, d = build(seq)
        for k in range(n):
            t, d = build(seq)
            t = remove(t, k)
            del d[k]
            check(t, d)
            t = remove(t, k)
            check(t, d)
            count += 1
        check(remove(t, 100000), d)
print(count, "single-deletion cases across all insertion permutations through 6 keys PASS")

count = 0
for n in range(5):
    for seq in permutations(range(n)):
        for removals in permutations(range(n)):
            t, d = build(seq)
            for k in removals:
                t = remove(t, k)
                del d[k]
                check(t, d)
                assert find(t, k) is None
            assert t is None
            count += 1
print(count, "complete insertion/deletion permutation pairs through 4 keys PASS")

rng = Random(26032026)
t = None
d = {}
for i in range(5000):
    k = rng.randrange(-40, 41)
    if rng.random() < 0.53:
        t = insert(t, k, i)
        d.setdefault(k, i)
    else:
        t = remove(t, k)
        d.pop(k, None)
    check(t, d)
    assert (find(t, k) is not None) == (k in d)
print("5000 mixed operations with payload PASS")

def env(s, name):
    return re.findall(r"\\begin\{" + name + r"\}.*?\\end\{" + name + r"\}", s, re.S)
assert env(chapter, "proof")[:len(env(fragment, "proof"))] == env(fragment, "proof")
assert env(chapter, "tikzpicture") == env(fragment, "tikzpicture")
assert set(re.findall(r"\\label\{([^}]+)\}", fragment)) <= set(re.findall(r"\\label\{([^}]+)\}", chapter))
print("historical proofs, figures and labels preserved PASS")
