"""Finite models for word metrics and the graph-of-groups normal form."""
from collections import deque
from random import Random


def word_metric(n, generators):
    distance={0:0}
    queue=deque([0])
    while queue:
        v=queue.popleft()
        for s in generators:
            u=(v+s)%n
            if u not in distance:
                distance[u]=distance[v]+1
                queue.append(u)
    return distance


def test_metrics():
    count=0
    for n in range(3,35):
        simple=word_metric(n, [1,-1])
        assert all(simple[i]==min(i,n-i) for i in range(n))
        for step in range(2,min(n,10)):
            aug=word_metric(n, [1,-1,step,-step])
            assert len(aug)==n
            for i in range(n):
                assert aug[i]<=simple[i]<=step*aug[i]
                count+=1
    return count


class Model:
    # Cyclic vertex groups. Inclusions are multiplication by the displayed
    # steps. The edge group order is verified from the order of its image.
    def __init__(self, sizes, edges):
        self.sizes=sizes
        self.edges=edges
        for e,(v,w,m,k,l) in edges.items():
            assert edges[-e]==(w,v,m,l,k)
            assert len({k*c%sizes[v] for c in range(m)})==m
            assert len({l*c%sizes[w] for c in range(m)})==m
            assert k*m%sizes[v]==l*m%sizes[w]==0

    def norm(self, v, word):
        stack=[]
        a=0
        for kind,x in word:
            if kind=='a':
                a=(a+x)%self.sizes[v]
                continue
            origin,w,m,k,l=self.edges[x]
            assert v==origin
            H={k*c%self.sizes[v]:c for c in range(m)}
            r,c=next((r,H[(a-r)%self.sizes[v]]) for r in range(self.sizes[v])
                     if (a-r)%self.sizes[v] in H)
            b=l*c%self.sizes[w]
            if stack and stack[-1][1]==-x and r==0:
                prev,_=stack.pop()
                a=(prev+b)%self.sizes[w]
            else:
                stack.append((r,x))
                a=b
            v=w
        return (tuple(stack),a,v)

    def edges_from(self,v):
        return [e for e,(u,*_) in self.edges.items() if u==v]


def test_normal_forms():
    rng=Random(1701)
    models=[
        Model([4,6],{1:(0,1,2,2,3),-1:(1,0,2,3,2)}),
        Model([6],{1:(0,0,3,2,4),-1:(0,0,3,4,2)}),
        Model([4,6],{1:(0,1,2,2,3),-1:(1,0,2,3,2),
                     2:(1,1,3,2,4),-2:(1,1,3,4,2)}),
    ]
    tested=0
    for model in models:
        for _ in range(800):
            start=rng.randrange(len(model.sizes));v=start
            word=[]
            for _ in range(rng.randrange(0,20)):
                word.append(('a',rng.randrange(model.sizes[v])))
                e=rng.choice(model.edges_from(v))
                word.append(('e',e));v=model.edges[e][1]
            word.append(('a',rng.randrange(model.sizes[v])))
            base=model.norm(start,word)
            # Independently insert each kind of defining relation at the
            # end of a word in the path groupoid.
            e=rng.choice(model.edges_from(v));_,w,m,k,l=model.edges[e]
            c=rng.randrange(m); a=rng.randrange(model.sizes[v])
            assert model.norm(start,word+[('a',a),('a',-a)])==base
            assert model.norm(start,word+[('e',e),('e',-e)])==base
            lhs=model.norm(start,word+[('a',k*c),('e',e)])
            rhs=model.norm(start,word+[('e',e),('a',l*c)])
            assert lhs==rhs
            # The normal form is idempotent.
            stack,last,_=base
            flat=[token for r,e in stack for token in [('a',r),('e',e)]]
            flat.append(('a',last))
            assert model.norm(start,flat)==base
            # Reduced path with a prescribed genuine return across e is
            # retained iff the intermediate coefficient lies outside image.
            for a in range(model.sizes[w]):
                normal=model.norm(v,[('e',e),('a',a),('e',-e)])
                in_subgroup=a in {l*c%model.sizes[w] for c in range(m)}
                assert len(normal[0])==(0 if in_subgroup else 2)
            tested+=1
    return tested


def test_coset_tree_prefix():
    # Build coset vertices by removing the terminal coefficient from a
    # normal form. Check actual star sizes and unique predecessor.
    model=Model([4,6],{1:(0,1,2,2,3),-1:(1,0,2,3,2),
                        2:(1,1,3,2,4),-2:(1,1,3,4,2)})
    frontier={((),0)}
    prior=set()
    num=0
    for depth in range(6):
        later=set()
        for stack,v in frontier:
            assert len(stack)==depth
            word=[token for r,e in stack for token in [('a',r),('e',e)]]
            neighbors=set()
            expected_degree=0
            for e in model.edges_from(v):
                _,w,m,k,l=model.edges[e]
                sub={k*i%model.sizes[v] for i in range(m)}
                reps=sorted({min((a-h)%model.sizes[v] for h in sub)
                             for a in range(model.sizes[v])})
                expected_degree+=model.sizes[v]//m
                for r in reps:
                    target,_,z=model.norm(0,word+[('a',r),('e',e)])
                    neighbors.add((target,z))
            assert len(neighbors)==expected_degree
            parents={x for x in neighbors if len(x[0])==depth-1}
            children={x for x in neighbors if len(x[0])==depth+1}
            assert len(parents)==int(depth>0)
            assert parents<=prior
            assert len(parents)+len(children)==len(neighbors)
            assert not (later & children)
            later.update(children)
            num+=1
        prior,frontier=frontier,later
    return num


if __name__=='__main__':
    print(f'GW17: {test_metrics()} word metric comparisons; {test_normal_forms()} normal form cases; {test_coset_tree_prefix()} coset-tree vertices')
