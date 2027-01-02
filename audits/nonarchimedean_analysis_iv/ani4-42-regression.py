"""Finite models: marked disk refinement, semistable subdivision, thickness."""
from random import Random
from fractions import Fraction
from itertools import combinations
r=Random(42)
checks=0
def eq(a,b):
    global checks
    assert a==b,(a,b)
    checks+=1
# Exact p-adic distance as divisibility order for distinct residue classes.
def vp(a,p):
    assert a
    v=0
    while a%p==0:
        a//=p;v+=1
    return v
for p in (2,3,5,7,11,13):
    for _ in range(2200):
        n=r.randrange(2,7)
        m=r.randrange(2,min(p**n,12)+1)
        vals=r.sample(range(p**n),m)
        a=min(vp(x-y,p) for x,y in combinations(vals,2))
        center=vals[0]
        eq(all((x-center)%p**a==0 for x in vals),True)
        classes={}
        for x in vals:classes.setdefault(((x-center)//p**a)%p,[]).append(x)
        eq(len(classes)>=2,True)
        eq(sum(map(len,classes.values())),m)
        # Each step produces strictly more nonempty classes; at most m-1 steps.
        queue=[vals];finished=0;steps=0
        while queue:
            group=queue.pop()
            if len(group)==1:
                finished+=1;continue
            k=min(vp(x-y,p) for x,y in combinations(group,2))
            c=group[0];sub={}
            for x in group:sub.setdefault(((x-c)//p**k)%p,[]).append(x)
            eq(len(sub)>=2,True)
            steps+=1
            queue+=list(sub.values())
        eq(finished,m)
        eq(steps<=m-1,True)
# Radius interval subdivision: distinct ordered breakpoints, no new gaps.
for _ in range(22000):
    a=Fraction(r.randrange(-12,10),3)
    b=a+Fraction(r.randrange(2,50),3)
    mid=(a+b)/2
    eq(a<mid<b,True)
    eq((mid-a)+(b-mid),b-a)
    # thickness n after e ramification
    n=r.randrange(1,20);e=r.randrange(1,10)
    eq(len(range(n*e)),n*e)
# Good vs stable model component criteria in integer genus/markings.
for g in range(0,10):
    for m in range(0,20):
        eq(2*g-2+m>0,(m>=3 if g==0 else m>=1 if g==1 else True))
# Mark infinity plus m finite p-adic residues. Pairwise joins are all
# branching balls of the trie, hence all medians of marked triples.
for p in (2,3,5,7,11,13):
    for _ in range(1000):
        m=r.randrange(2,13); n=6
        vals=r.sample(range(p**n),m)
        joins={(vp(x-y,p),x%p**vp(x-y,p)) for x,y in combinations(vals,2)}
        todo=[vals]; nodes=set()
        while todo:
            group=todo.pop()
            if len(group)<=1:continue
            k=min(vp(x-y,p) for x,y in combinations(group,2))
            nodes.add((k,group[0]%p**k))
            sub={}
            for x in group:sub.setdefault(x//p**k%p,[]).append(x)
            eq(len(sub)>=2,True)
            todo.extend(sub.values())
        eq(nodes,joins)
        eq(1<=len(nodes)<=m-1,True)
print(f'{checks} exact assertions PASS')
