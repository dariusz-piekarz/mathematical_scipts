#!/usr/bin/env python3
"""Independent executable models of GW-44, with deterministic invariant checks."""
from dataclasses import dataclass, field
from bisect import bisect_left, bisect_right
from itertools import permutations
import math
import random

@dataclass
class AVL:
    key: int
    left: object = None
    right: object = None
    height: int = 0
    maximum: float = -math.inf

def h(x): return x.height if x else -1
def update(x):
    x.height = 1 + max(h(x.left), h(x.right))
    if isinstance(x.key,tuple):
        x.maximum=max(x.key[1],x.left.maximum if x.left else -math.inf,x.right.maximum if x.right else -math.inf)
    return x
def bf(x): return h(x.left) - h(x.right)
def left(x):
    y = x.right
    x.right, y.left = y.left, x
    update(x)
    return update(y)
def right(x):
    y = x.left
    x.left, y.right = y.right, x
    update(x)
    return update(y)
cases = set()
def fix(x, operation):
    update(x)
    b = bf(x)
    if b == 2:
        c = bf(x.left)
        cases.add((operation,b,c))
        if c < 0: x.left = left(x.left)
        return right(x)
    if b == -2:
        c = bf(x.right)
        cases.add((operation,b,c))
        if c > 0: x.right = right(x.right)
        return left(x)
    return x

def put(x,k):
    if not x: return update(AVL(k))
    if k < x.key: x.left = put(x.left,k)
    elif k > x.key: x.right = put(x.right,k)
    return fix(x,'insert')
def remove(x,k):
    if not x: return None
    if k<x.key: x.left = remove(x.left,k)
    elif k>x.key: x.right = remove(x.right,k)
    else:
        if not x.left: return x.right
        if not x.right: return x.left
        y=x.right
        while y.left: y=y.left
        x.key=y.key
        x.right=remove(x.right,y.key)
    return fix(x,'delete')
def avl_check(x):
    if not x: return [],-1
    a,l=avl_check(x.left); b,r=avl_check(x.right)
    assert abs(l-r)<=1 and x.height==max(l,r)+1
    assert (not a or a[-1]<x.key) and (not b or x.key<b[0])
    return a+[x.key]+b,x.height

@dataclass
class B:
    keys: list = field(default_factory=list)
    child: list = field(default_factory=list)
    next: object = None
    minimum: object = None

def bfind(x,k):
    while True:
        j=bisect_left(x.keys,k)
        if j<len(x.keys) and x.keys[j]==k:return True
        if not x.child:return False
        x=x.child[j]
def split(x,j,t):
    y=x.child[j]
    z=B(y.keys[t:], y.child[t:])
    middle=y.keys[t-1]
    y.keys=y.keys[:t-1];y.child=y.child[:t]
    x.keys.insert(j,middle);x.child.insert(j+1,z)
def bput(root,k,t):
    if bfind(root,k):return root
    if len(root.keys)==2*t-1:
        root=B([], [root])
        split(root,0,t)
    x=root
    while x.child:
        j=bisect_left(x.keys,k)
        if len(x.child[j].keys)==2*t-1:
            split(x,j,t)
            j+=k>x.keys[j]
        x=x.child[j]
    x.keys.insert(bisect_left(x.keys,k),k)
    return root
b_cases=set()
def merge(x,j):
    y,z=x.child[j:j+2]
    y.keys += [x.keys.pop(j)] + z.keys
    y.child += z.child
    x.child.pop(j+1)
    return y
def bremove(root,k,t):
    if not bfind(root,k):return root
    def rec(x,k):
        j=bisect_left(x.keys,k)
        if j<len(x.keys) and x.keys[j]==k:
            if not x.child:x.keys.pop(j);return
            y,z=x.child[j:j+2]
            if len(y.keys)>=t:
                q=y
                while q.child:q=q.child[-1]
                a=q.keys[-1]
                rec(y,a);x.keys[j]=a;b_cases.add('pred')
            elif len(z.keys)>=t:
                q=z
                while q.child:q=q.child[0]
                a=q.keys[0]
                rec(z,a);x.keys[j]=a;b_cases.add('succ')
            else:b_cases.add('merge-key');rec(merge(x,j),k)
            return
        y=x.child[j]
        if len(y.keys)==t-1:
            if j>0 and len(x.child[j-1].keys)>=t:
                z=x.child[j-1]
                y.keys.insert(0,x.keys[j-1]);x.keys[j-1]=z.keys.pop()
                if z.child:y.child.insert(0,z.child.pop())
                b_cases.add('borrow-left')
            elif j+1<len(x.child) and len(x.child[j+1].keys)>=t:
                z=x.child[j+1]
                y.keys.append(x.keys[j]);x.keys[j]=z.keys.pop(0)
                if z.child:y.child.append(z.child.pop(0))
                b_cases.add('borrow-right')
            elif j+1<len(x.child):b_cases.add('merge-right');y=merge(x,j)
            else:b_cases.add('merge-left');y=merge(x,j-1)
        rec(y,k)
    rec(root,k)
    if not root.keys and root.child:
        b_cases.add('contract')
        root=root.child[0]
    return root
def bcheck(x,t,root=True):
    assert x.keys==sorted(set(x.keys)) and len(x.keys)<=2*t-1
    assert len(x.keys)>=(0 if root and not x.child else 1 if root else t-1)
    if not x.child:return x.keys[:],0
    assert len(x.child)==len(x.keys)+1
    a=[];heights=[]
    for j,c in enumerate(x.child):
        b,h=bcheck(c,t,False)
        assert b and (j==0 or x.keys[j-1]<b[0]) and (j==len(x.keys) or b[-1]<x.keys[j])
        a+=b+([x.keys[j]] if j<len(x.keys) else [])
        heights.append(h)
    assert len(set(heights))==1
    return a,heights[0]+1

# B+ keeps only leaf keys as data; internal keys are exact minima.
def refresh(x):
    if x.child:
        x.minimum=x.child[0].minimum
        x.keys=[y.minimum for y in x.child[1:]]
    else:x.minimum=x.keys[0] if x.keys else None
def bplus_path(x,k):
    path=[]
    while x.child:
        j=bisect_right(x.keys,k)
        path.append((x,j));x=x.child[j]
    return x,path
def bplus_put(root,k,t):
    x,path=bplus_path(root,k)
    j=bisect_left(x.keys,k)
    if j<len(x.keys) and x.keys[j]==k:return root
    x.keys.insert(j,k);refresh(x)
    while True:
        right_node=None
        if x.child and len(x.child)>2*t:
            right_node=B(child=x.child[t:]);x.child=x.child[:t]
        elif not x.child and len(x.keys)>2*t-1:
            right_node=B(x.keys[t:],next=x.next)
            x.keys=x.keys[:t];x.next=right_node
        refresh(x)
        if right_node:refresh(right_node)
        if not path:
            if right_node:
                root=B(child=[x,right_node]);refresh(root)
            break
        parent,j=path.pop()
        if right_node:parent.child.insert(j+1,right_node)
        x=parent
    return root
plus_cases=set()
def bplus_remove(root,k,t):
    x,path=bplus_path(root,k)
    j=bisect_left(x.keys,k)
    if j==len(x.keys) or x.keys[j]!=k:return root
    x.keys.pop(j)
    while path:
        p,j=path.pop()
        inner=bool(x.child)
        # Internal separator lists may still be stale, but child counts are current.
        a=x.child if inner else x.keys
        low=t if inner else t-1
        if len(a)<low:
            if j>0:
                y=p.child[j-1];b=y.child if inner else y.keys
            else:y=None;b=[]
            if y and len(b)>low:
                a.insert(0,b.pop());refresh(y);plus_cases.add(('inner' if inner else 'leaf','left'))
            elif j+1<len(p.child) and len(p.child[j+1].child if inner else p.child[j+1].keys)>low:
                y=p.child[j+1];b=y.child if inner else y.keys
                a.append(b.pop(0));refresh(y);plus_cases.add(('inner' if inner else 'leaf','right'))
            elif j>0:
                b.extend(a)
                if not inner:y.next=x.next
                p.child.pop(j);x=y;plus_cases.add(('inner' if inner else 'leaf','merge-left'))
            else:
                y=p.child[j+1];b=y.child if inner else y.keys
                a.extend(b)
                if not inner:x.next=y.next
                p.child.pop(j+1);plus_cases.add(('inner' if inner else 'leaf','merge-right'))
        refresh(x);refresh(p);x=p
    if x.child and len(x.child)==1:
        x=x.child[0];plus_cases.add(('root','contract'))
    refresh(x)
    return x
def pluscheck(x,t,root=True):
    if not x.child:
        assert x.keys==sorted(set(x.keys))
        assert (0 if root else t-1)<=len(x.keys)<=2*t-1
        assert x.minimum==(x.keys[0] if x.keys else None)
        return x.keys[:],0,[x]
    assert (2 if root else t)<=len(x.child)<=2*t
    rows=[pluscheck(y,t,False) for y in x.child]
    a=[k for row,_,_ in rows for k in row]
    leaves=[z for _,_,lst in rows for z in lst]
    assert all(row for row,_,_ in rows)
    assert a==sorted(set(a)) and x.minimum==a[0]
    assert x.keys==[row[0] for row,_,_ in rows[1:]]
    assert len({h for _,h,_ in rows})==1
    if root:assert all(z.next is (leaves[i+1] if i+1<len(leaves) else None) for i,z in enumerate(leaves))
    return a,rows[0][1]+1,leaves
def plusrange(x,a,b):
    x,_=bplus_path(x,a)
    i=bisect_left(x.keys,a);out=[]
    while x:
        for k in x.keys[i:]:
            if k>b:return out
            out.append(k)
        x=x.next;i=0
    return out

def test_search_trees():
    nops=0
    # Exhaustive insertion orders through 6 keys, delete in reverse order.
    for seq in permutations(range(6)):
        av=None;s=set()
        for k in seq:
            av=put(av,k);s.add(k);assert avl_check(av)[0]==sorted(s);nops+=1
        for k in reversed(seq):
            av=remove(av,k);s.remove(k);assert avl_check(av)[0]==sorted(s);nops+=1
    r=random.Random(44)
    checks=0
    for t in (2,3,4,8):
        av=None;bt=B();bp=B();s=set()
        # Deliberately fill then drain to exercise height changes at all t.
        seq=list(range(125));r.shuffle(seq)
        operations=[(True,k) for k in seq]
        r.shuffle(seq);operations += [(False,k) for k in seq]
        operations += [(bool(r.getrandbits(1)),r.randrange(160)) for _ in range(1200)]
        for ins,k in operations:
            if ins:av=put(av,k);bt=bput(bt,k,t);bp=bplus_put(bp,k,t);s.add(k)
            else:av=remove(av,k);bt=bremove(bt,k,t);bp=bplus_remove(bp,k,t);s.discard(k)
            want=sorted(s)
            aa,ah=avl_check(av);bb,bh=bcheck(bt,t);pp,ph,_=pluscheck(bp,t)
            assert aa==bb==pp==want
            if s:assert len(s)>=2*t**bh-1 and (ph==0 or len(s)>=2*(t-1)*t**(ph-1))
            if s:assert ah<=2*math.log2(len(s)+1)-1
            q=r.randrange(170); assert bfind(bt,q)==(q in s)
            leaf,_=bplus_path(bp,q);assert (q in leaf.keys)==(q in s)
            a,b=sorted([r.randrange(170),r.randrange(170)])
            assert plusrange(bp,a,b)==[k for k in want if a<=k<=b]
            checks+=1
    assert {('delete',2,c) for c in (-1,0,1)}|{('delete',-2,c) for c in (-1,0,1)}<=cases
    assert {'pred','succ','merge-key','borrow-left','borrow-right','merge-right','merge-left','contract'}<=b_cases
    assert {(i,a) for i in ('leaf','inner') for a in ('left','right','merge-left','merge-right')}<=plus_cases
    print(f'PASS AVL {nops} exhaustive operations; AVL/B/B+ {checks} independent state and range checks; repair cases {len(cases)}/{len(b_cases)}/{len(plus_cases)}')

def test_lca():
    r=random.Random(4401);checks=0
    for n in (1,2,3,7,32,63,131):
        for _ in range(9):
            p=[0]+[r.randrange(i) for i in range(1,n)]
            d=[0]*n
            for i in range(1,n):d[i]=d[p[i]]+1
            tab=[p]
            for j in range(n.bit_length()-1):tab.append([tab[-1][tab[-1][i]] for i in range(n)])
            def lca(u,v):
                if d[u]<d[v]:u,v=v,u
                delta=d[u]-d[v]
                for j,a in enumerate(tab):
                    if delta>>j&1:u=a[u]
                if u==v:return u
                for a in tab[::-1]:
                    if a[u]!=a[v]:u,v=a[u],a[v]
                return p[u]
            def path(v):
                a=[v]
                while v:v=p[v];a.append(v)
                return a
            for _ in range(100):
                u,v=r.randrange(n),r.randrange(n);a,b=path(u),path(v)
                w=next(i for i in a if i in b)
                assert lca(u,v)==w and d[u]+d[v]-2*d[w]==a.index(w)+b.index(w)
                checks+=1
    print(f'PASS LCA/distance {checks} independent ancestor chains')
def test_segments_and_intervals():
    r=random.Random(4402);checks=0
    for n in (1,2,3,8,17,64):
        N=1<<(n-1).bit_length();a=[chr(65+i%26) for i in range(n)]
        tree=['']*(2*N);tree[N:N+n]=a
        for i in range(N-1,0,-1):tree[i]=tree[2*i]+tree[2*i+1]
        def query(l,r):
            l+=N;r+=N;u=v=''
            while l<r:
                if l&1:u+=tree[l];l+=1
                if r&1:r-=1;v=tree[r]+v
                l//=2;r//=2
            return u+v
        for _ in range(250):
            j=r.randrange(n);a[j]=chr(r.randrange(97,123));i=N+j;tree[i]=a[j]
            while i>1:i//=2;tree[i]=tree[i*2]+tree[i*2+1]
            l,h=sorted([r.randrange(n+1),r.randrange(n+1)])
            assert query(l,h)==''.join(a[l:h]);checks+=1
    # Interval search: independent AVL topology, lexicographic keys and augmentation.
    x=None;s=set()
    for _ in range(1500):
        i=tuple(sorted([r.randrange(-30,31),r.randrange(-30,31)]))
        if r.getrandbits(1):x=put(x,i);s.add(i)
        else:x=remove(x,i);s.discard(i)
        assert avl_check(x)[0]==sorted(s)
        def mx(z):
            if not z:return -math.inf
            actual=max(z.key[1],mx(z.left),mx(z.right))
            assert z.maximum==actual
            return actual
        mx(x)
        c,d=sorted([r.randrange(-40,41),r.randrange(-40,41)])
        z=x
        while z:
            a,b=z.key
            if a<=d and c<=b:break
            z=z.left if z.left and z.left.maximum>=c else z.right
        assert bool(z)==any(a<=d and c<=b for a,b in s)
        if z:assert z.key in s and z.key[0]<=d and c<=z.key[1]
        checks+=1
    print(f'PASS segment ordered products / interval overlap {checks} reference comparisons')
if __name__=='__main__':
    test_search_trees();test_lca();test_segments_and_intervals()
