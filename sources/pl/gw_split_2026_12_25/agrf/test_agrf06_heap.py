"""Model of candidate's indexed binary min heap, compared with a dictionary."""
from itertools import permutations
from random import Random
from pathlib import Path
import math

class Heap:
    def __init__(self, items=()):
        self.h = list(items)  # (priority, id) lexico breaks ties
        self.pos = {e[1]: i for i,e in enumerate(self.h)}
        assert len(self.h) == len(self.pos)
        self.swaps = 0
        self.comparisons = 0
        for i in range(len(self.h)//2-1,-1,-1):
            self.down(i)
    def lt(self, i, j):
        self.comparisons += 1
        return self.h[i] < self.h[j]
    def swap(self,i,j):
        self.h[i],self.h[j] = self.h[j],self.h[i]
        self.pos[self.h[i][1]],self.pos[self.h[j][1]]=i,j
        self.swaps += 1
    def up(self,i):
        while i:
            j=(i-1)//2
            if not self.lt(i,j): break
            self.swap(i,j)
            i=j
    def down(self,i):
        while 2*i+1<len(self.h):
            j=2*i+1
            if j+1<len(self.h) and self.lt(j+1,j): j+=1
            if not self.lt(j,i): break
            self.swap(j,i)
            i=j
    def add(self,k,p):
        assert k not in self.pos
        self.pos[k]=len(self.h)
        self.h.append((p,k))
        self.up(len(self.h)-1)
    def change(self,k,p):
        i=self.pos[k]
        old=self.h[i]
        self.h[i]=(p,k)
        if self.h[i]<old:self.up(i)
        elif old<self.h[i]:self.down(i)
    def delete(self,k):
        i=self.pos.pop(k)
        old=self.h[i]
        last=self.h.pop()
        if i<len(self.h):
            self.h[i]=last
            self.pos[last[1]]=i
            if last<old:self.up(i)
            elif old<last:self.down(i)
    def pop_min(self):
        a=self.h[0];self.delete(a[1]);return a

def check(H,d):
    assert set(H.h)=={(p,k) for k,p in d.items()}
    assert len(H.h)==len(H.pos)==len(d)
    assert H.pos=={k:i for i,(p,k) in enumerate(H.h)}
    assert all(H.h[(i-1)//2]<=H.h[i] for i in range(1,len(H.h)))
    if d: assert H.h[0]==min((p,k) for k,p in d.items())

count=0
for n in range(8):
    for seq in permutations(range(n)):
        d=dict(enumerate(seq));H=Heap((p,k) for k,p in d.items())
        assert H.swaps<=n
        assert H.comparisons<=2*n
        check(H,d)
        while d:
            p,k=H.pop_min();assert p==d.pop(k);check(H,d)
        count+=1
print(count,"heapify permutations through n=7, linear swap/comparison bounds and draining PASS")

rng=Random(26062026)
H=Heap();d={}
for i in range(5000):
    k=rng.randrange(100);p=rng.randrange(-20,21)
    n=len(d);H.swaps=0
    op=rng.randrange(4)
    if op==0 and k not in d:H.add(k,p);d[k]=p
    elif op==1 and k in d:H.change(k,p);d[k]=p
    elif op==2 and k in d:H.delete(k);del d[k]
    elif op==3 and d:
        val,k=H.pop_min();assert val==d.pop(k)
    max_size=max(n,len(d),1)
    assert H.swaps<=int(math.log2(max_size))
    check(H,d)
print("5000 mixed operations, repeated priorities, indexed updates and deletion PASS")

for q in range(1,10001):
    cap=1;cost=0
    while cap<q:cost+=cap;cap*=2
    assert cost<2*q
print("10000 capacity-doubling bounds PASS")
base=Path(__file__).parent
s=(base/"06-kopce-lca-i-drzewa-przedzialowe.tex").read_text()
o=(base.parent/"migration_parts/GW-44-AGRF-06-lca-i-drzewa-przedzialowe.tex").read_text()
assert s.endswith(o.rstrip()+"\n")
print("GW44 LCA and interval structures preserved exactly PASS")
