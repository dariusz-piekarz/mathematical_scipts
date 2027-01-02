"""Small-model checks for GW13: links, duals, homology, Pachner and metric triangles."""
from collections import Counter, defaultdict
from itertools import combinations
from math import acos, atan2, cos, dist, hypot, isclose, pi, sqrt
from random import Random

def face(*vs):
    return tuple(sorted(vs))

def incidences(faces):
    sides=defaultdict(list)
    for t in faces:
        assert len(set(t))==3
        for e in combinations(t,2):
            sides[e].append(t)
    return sides

def components(vertices, edges):
    adj={v:set() for v in vertices}
    for u,v in edges:
        adj[u].add(v); adj[v].add(u)
    remaining=set(vertices); count=0
    while remaining:
        count+=1; stack=[remaining.pop()]
        while stack:
            for v in adj[stack.pop()] & remaining:
                remaining.remove(v); stack.append(v)
    return count

def rank2(columns):
    pivots={}
    for col in columns:
        while col:
            p=col.bit_length()-1
            if p not in pivots:
                pivots[p]=col
                break
            col ^= pivots[p]
    return len(pivots)

def inspect(faces, chi, b1):
    vs=set(x for t in faces for x in t)
    sides=incidences(faces)
    assert len(vs)-len(sides)+len(faces)==chi
    assert len(sides)*2==len(faces)*3
    assert all(len(ts)==2 for ts in sides.values())
    links=defaultdict(list)
    for t in faces:
        for v in t:
            links[v].append(tuple(x for x in t if x!=v))
    for v,le in links.items():
        degree=Counter(x for e in le for x in e)
        assert all(d==2 for d in degree.values())
        assert components(degree,le)==1
    dual=[tuple(ts) for ts in sides.values()]
    assert len({frozenset(e) for e in dual})==len(dual)
    assert set(Counter(x for e in dual for x in e).values())=={3}
    assert components(faces,dual)==1
    ei={e:i for i,e in enumerate(sides)}
    vi={v:i for i,v in enumerate(vs)}
    boundaries1=[(1<<vi[u])^(1<<vi[v]) for u,v in sides]
    boundaries2=[sum(1<<ei[e] for e in combinations(t,2)) for t in faces]
    for t in faces:
        a,b,c=t
        assert ((1<<vi[a])^(1<<vi[b]))^((1<<vi[a])^(1<<vi[c]))^((1<<vi[b])^(1<<vi[c]))==0
    r1,r2=rank2(boundaries1),rank2(boundaries2)
    assert len(vs)-r1==1
    assert len(sides)-r1-r2==b1
    assert len(faces)-r2==1
    return len(vs)

def tetra():
    return set(combinations(range(4),3))

def torus(n):
    v=lambda i,j:(i%n)*n+j%n
    return {f for i in range(n) for j in range(n) for f in (
        face(v(i,j),v(i+1,j),v(i,j+1)),
        face(v(i+1,j),v(i+1,j+1),v(i,j+1)))}

def split(faces,t,x):
    assert x not in {v for f in faces for v in f}
    return (faces-{t})|{face(u,v,x) for u,v in combinations(t,2)}

def flip(faces,e):
    t1,t2=incidences(faces)[e]
    c,=set(t1)-set(e); d,=set(t2)-set(e)
    if face(c,d) in incidences(faces): return None
    a,b=e
    return (faces-{t1,t2})|{face(a,c,d),face(b,c,d)}

def test_surfaces():
    rng=Random(139)
    checked=flips=splits=edgesplit=0
    for initial,chi,b1 in [(tetra(),2,0)]+[(torus(n),0,2) for n in range(3,8)]:
        for trial in range(12):
            fs=initial.copy()
            for step in range(12):
                inspect(fs,chi,b1); checked+=1
                e=rng.choice(sorted(incidences(fs)))
                t1,t2=incidences(fs)[e]
                x=1+max(v for t in fs for v in t)
                if step%3==0:
                    a,b=e; c,=set(t1)-set(e); d,=set(t2)-set(e)
                    actual=flip(split(fs,t1,x),e)
                    expect=(fs-{t1,t2})|{face(a,x,c),face(b,x,c),face(a,x,d),face(b,x,d)}
                    assert actual==expect
                    fs=actual; edgesplit+=1
                elif step%3==1:
                    t=rng.choice(sorted(fs))
                    old=fs; fs=split(fs,t,x)
                    around={f for f in fs if x in f}
                    assert len(around)==3 and (fs-around)|{t}==old
                    splits+=1
                else:
                    new=flip(fs,e)
                    if new is not None:
                        c,=set(t1)-set(e); d,=set(t2)-set(e)
                        assert flip(new,face(c,d))==fs
                        fs=new; flips+=1
            inspect(fs,chi,b1); checked+=1
    pinch=tetra()|{face(*(0 if v==0 else v+3 for v in t)) for t in tetra()}
    assert all(len(ts)==2 for ts in incidences(pinch).values())
    le=[tuple(v for v in t if v) for t in pinch if 0 in t]
    assert components({v for e in le for v in e},le)==2
    return checked,splits,flips,edgesplit

def angles(a,b,c):
    # Ordered by the opposite side.
    assert min(a,b,c)>0 and 2*max(a,b,c)<a+b+c
    return tuple(acos(max(-1,min(1,(v*v+w*w-u*u)/(2*v*w)))) for u,v,w in ((a,b,c),(b,a,c),(c,a,b)))

def test_metric():
    rng=Random(130)
    count=segments=0
    for _ in range(600):
        # Independent planar coordinates, bounded away from degenerate triples.
        x,y=rng.uniform(-2,3),rng.uniform(.2,3)
        p0=(0.,0.); p1=(rng.uniform(.2,3),0.); p2=(x,y)
        pts=(p0,p1,p2)
        a,b,c=dist(p1,p2),dist(p0,p2),dist(p0,p1)
        alpha=angles(a,b,c)
        assert isclose(sum(alpha),pi,abs_tol=1e-12)
        for i in range(3):
            p=pts[i]; q=pts[(i+1)%3]; r=pts[(i+2)%3]
            u=(q[0]-p[0],q[1]-p[1]); v=(r[0]-p[0],r[1]-p[1])
            actual=atan2(abs(u[0]*v[1]-u[1]*v[0]),sum(s*t for s,t in zip(u,v)))
            assert isclose(alpha[i],actual,abs_tol=1e-12)
        # Compare affine map to standard barycentric segment norms.
        # Matrix B columns p1-p0,p2-p0, operator norm bounded by Frobenius norm.
        c0=hypot(*p1); c1=hypot(*p2)
        upper=sqrt(c0*c0+c1*c1)
        lower=abs(p1[0]*p2[1])/(upper*sqrt(3))
        for _ in range(8):
            w=[rng.random() for _ in range(3)]; w=[v/sum(w) for v in w]
            z=[rng.random() for _ in range(3)]; z=[v/sum(z) for v in z]
            delta=[a-b for a,b in zip(w,z)]
            old=sqrt(sum(t*t for t in delta))
            new=hypot(delta[1]*p1[0]+delta[2]*p2[0],delta[2]*p2[1])
            assert lower*old-1e-12<=new<=upper*old+1e-12
            segments+=1
        count+=1
    n_surf=0
    for f,expected_defect in [(tetra(),pi)]+[(torus(n),0.) for n in range(3,12)]:
        degree=Counter(v for t in f for v in t)
        for d in degree.values():
            assert isclose(2*pi-d*pi/3,expected_defect,abs_tol=1e-12)
        n_surf+=1
    # In a unit equilateral triangle the distance between two side midpoints
    # is 1/2 by the interior segment, instead of 1 along the sides.
    assert isclose(dist((.5,0),(.25,sqrt(3)/4)),.5)
    return count,segments,n_surf

if __name__=="__main__":
    print("GW13 surfaces, splits, flips, edge subdivisions:",test_surfaces())
    print("GW13 metric triangles, segments, equilateral surfaces:",test_metric())
