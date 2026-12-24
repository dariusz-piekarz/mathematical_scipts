"""Finite models for GW03 directed cuts, balance, and Euler trail construction."""
from itertools import product
from collections import deque
from pathlib import Path
import runpy

def reachable(n,arcs,start,weak=False):
    found={start};todo=[start]
    for v in todo:
        for u,w in arcs:
            if u==v and w not in found:
                found.add(w);todo.append(w)
            if weak and w==v and u not in found:
                found.add(u);todo.append(u)
    return found

def circuit(n,arcs,start):
    """Independent stack form of Hierholzer, keeping edge identities."""
    out=[deque() for _ in range(n)]
    for i,(u,v) in enumerate(arcs):out[u].append((i,v))
    stack=[(start,None)];reverse=[]
    while stack:
        u,_=stack[-1]
        if out[u]:
            i,v=out[u].popleft();stack.append((v,i))
        else:reverse.append(stack.pop())
    path=reverse[::-1]
    ids=[i for _,i in path[1:]]
    assert sorted(ids)==list(range(len(arcs)))
    assert path[0][0]==path[-1][0]==start
    assert all(arcs[i]==(path[j][0],path[j+1][0]) for j,i in enumerate(ids))
    return ids

def main():
    models=cuts=balanced=closed=opened=0
    for n in range(1,4):
        types=list(product(range(n),repeat=2))
        for count in product(range(3),repeat=n*n):
            m=sum(count)
            if m>6:continue
            arcs=[a for a,k in zip(types,count) for _ in range(k)]
            models+=1
            d=[sum(a==v for a,b in arcs)-sum(b==v for a,b in arcs) for v in range(n)]
            for mask in range(1<<n):
                S={i for i in range(n) if mask>>i&1}
                leave=sum(a in S and b not in S for a,b in arcs)
                enter=sum(a not in S and b in S for a,b in arcs)
                assert sum(d[v] for v in S)==leave-enter
                cuts+=1
            weak=len(reachable(n,arcs,0,True))==n
            strong=all(len(reachable(n,arcs,v))==n for v in range(n))
            if not any(d):
                assert weak==strong;balanced+=1
            if not arcs:continue
            active={v for a in arcs for v in a}
            if reachable(n,arcs,min(active),True)!=active:continue
            if not any(d):
                assert all(reachable(n,arcs,v)==active for v in active)
                for start in active:
                    circuit(n,arcs,start);closed+=1
            elif sorted(d)==[-1]+[0]*(n-2)+[1]:
                start=d.index(1);finish=d.index(-1)
                ids=circuit(n,arcs+[(finish,start)],start)
                j=ids.index(m)
                order=ids[j+1:]+ids[:j]
                pos=start
                for i in order:
                    u,v=arcs[i];assert u==pos;pos=v
                assert pos==finish and sorted(order)==list(range(m));opened+=1
    # zero vertices / no edges conventions are distinct.
    assert reachable(1,[],0)=={0}
    assert reachable(2,[],0)=={0}
    print('PASS directed models/cuts/balanced/closed/open',models,cuts,balanced,closed,opened)
    old=runpy.run_path(str(Path(__file__).with_name('test_graph_and_knot_foundations.py')))
    print('PASS old Euler multigraph models',old['test_chapter03_euler_multigraphs']())
    print('PASS old DFS/Hierholzer models',old['test_chapter03_constructions']())
if __name__=='__main__':main()
