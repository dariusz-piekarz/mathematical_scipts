"""Independent finite checks for GW54: Gauss-Bonnet, Delaunay, cotan energy and area variation."""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import combinations
from math import acos, atan2, cos, isclose, pi, sin, sqrt
from random import Random

def sub(a,b): return tuple(x-y for x,y in zip(a,b))
def dot(a,b): return sum(x*y for x,y in zip(a,b))
def norm(a): return sqrt(dot(a,a))
def det(a,b): return a[0]*b[1]-a[1]*b[0]
def orient(a,b,c): return det(sub(b,a),sub(c,a))
def cross(a,b): return (a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0])
def cot(a,b,c): # angle at c, planar or 3D
    u,v=sub(a,c),sub(b,c)
    crossnorm=abs(det(u,v)) if len(u)==2 else norm(cross(u,v))
    return dot(u,v)/crossnorm

def center(a,b,c):
    # Solve exact squared-distance equations for circumcenter.
    u,v=sub(b,a),sub(c,a)
    h=dot(b,b)-dot(a,a); k=dot(c,c)-dot(a,a)
    den=2*det(u,v)
    return Q(h*v[1]-k*u[1],den),Q(u[0]*k-v[0]*h,den)

def power(a,b,c,d):
    o=center(a,b,c)
    return dot(sub(d,o),sub(d,o))-dot(sub(a,o),sub(a,o))

def hull(pts):
    order=sorted(range(len(pts)),key=pts.__getitem__)
    def half(order):
        out=[]
        for i in order:
            while len(out)>1 and orient(pts[out[-2]],pts[out[-1]],pts[i])<=0:
                out.pop()
            out.append(i)
        return out
    return half(order)[:-1]+half(order[::-1])[:-1]

def face(*t): return tuple(sorted(t))
def edges(faces):
    ed=defaultdict(list)
    for t in faces:
        for e in combinations(t,2):
            ed[e].append(t)
    return ed

def triangulate(P):
    h=hull(P)
    fs={face(h[0],h[i],h[i+1]) for i in range(1,len(h)-1)}
    for v in set(range(len(P)))-set(h):
        def inside(t):
            a,b,c=(P[i] for i in t)
            signs=(orient(a,b,P[v]),orient(b,c,P[v]),orient(c,a,P[v]))
            return min(signs)>0 or max(signs)<0
        t,=filter(inside,fs)
        fs.remove(t)
        fs.update(face(i,j,v) for i,j in combinations(t,2))
    return fs

def delaunay(P):
    fs=triangulate(P); seen=set(); flips=0
    while True:
        key=frozenset(fs)
        assert key not in seen; seen.add(key)
        offending=None
        for (u,v),ts in sorted(edges(fs).items()):
            if len(ts)!=2: continue
            p,=set(ts[0])-{u,v}; q,=set(ts[1])-{u,v}
            x,y,z,t=(P[i] for i in (u,v,p,q))
            co=cot(x,y,z)+cot(x,y,t)
            # Exact rational local criterion vs circle predicate.
            exact=Q(dot(sub(x,z),sub(y,z)),abs(orient(x,y,z)))+Q(dot(sub(x,t),sub(y,t)),abs(orient(x,y,t)))
            assert (power(x,y,z,t)<0)==(exact<0)
            assert isclose(float(exact),co,abs_tol=1e-12)
            if exact<0:
                offending=u,v,p,q,ts; break
        if offending is None: return fs,flips
        u,v,p,q,ts=offending
        assert orient(P[p],P[q],P[u])*orient(P[p],P[q],P[v])<0
        assert face(p,q) not in edges(fs)
        fs.difference_update(ts)
        fs.update((face(u,p,q),face(v,p,q)))
        flips+=1

def solve(A,b):
    # Partial pivoting on a strictly positive definite interior matrix.
    m=[row+[v] for row,v in zip(A,b)]
    for k in range(len(m)):
        j=max(range(k,len(m)),key=lambda i:abs(m[i][k]))
        assert abs(m[j][k])>1e-12
        m[k],m[j]=m[j],m[k]
        u=m[k][k]; m[k]=[v/u for v in m[k]]
        for i in range(len(m)):
            if i==k: continue
            u=m[i][k]; m[i]=[x-u*y for x,y in zip(m[i],m[k])]
    return [row[-1] for row in m]

def test_delaunay():
    rng=Random(5413)
    models=flipcount=dualcount=energycases=linear=dirichlet=0
    for _ in range(160):
        P=[]
        for attempt in range(1000):
            p=(rng.randrange(-25,26),rng.randrange(-25,26))
            if p in P or any(orient(a,b,p)==0 for a,b in combinations(P,2)): continue
            if any(power(a,b,c,p)==0 for a,b,c in combinations(P,3)): continue
            P.append(p)
            if len(P)==9: break
        assert len(P)==9
        fs,flips=delaunay(P)
        direct={t for t in combinations(range(len(P)),3)
                if all(power(*(P[i] for i in t),P[j])>0 for j in range(len(P)) if j not in t)}
        assert fs==direct
        h=hull(P)
        area2=sum(abs(orient(*(P[i] for i in t))) for t in fs)
        assert area2==abs(sum(det(P[h[i]],P[h[(i+1)%len(h)]]) for i in range(len(h))))
        weights=defaultdict(float)
        for e,ts in edges(fs).items():
            u,v=e
            w=sum(cot(P[u],P[v],P[next(i for i in t if i not in e)]) for t in ts)/2
            weights[e]=w
            if len(ts)==2:
                assert w>0
                centers=[center(*(P[i] for i in t)) for t in ts]
                length=norm(sub(centers[0],centers[1]))
                assert isclose(length/norm(sub(P[u],P[v])),w,rel_tol=1e-11,abs_tol=1e-11)
                mid=tuple((a+b)/2 for a,b in zip(*centers))
                assert dot(sub(mid,P[u]),sub(mid,P[u]))==dot(sub(mid,P[v]),sub(mid,P[v]))
                assert all(dot(sub(mid,P[j]),sub(mid,P[j]))>=dot(sub(mid,P[u]),sub(mid,P[u])) for j in range(len(P)))
                dualcount+=1
        for _ in range(4):
            x=[rng.randrange(-5,6) for p in P]
            y=[rng.randrange(-5,6) for p in P]
            direct_energy=0.
            for i,j,k in fs:
                u,v=sub(P[j],P[i]),sub(P[k],P[i])
                def grad(f):
                    a,b=f[j]-f[i],f[k]-f[i]
                    return ((a*v[1]-b*u[1])/det(u,v),(u[0]*b-v[0]*a)/det(u,v))
                direct_energy+=abs(det(u,v))/2*dot(grad(x),grad(y))
            edge_energy=sum(w*(x[i]-x[j])*(y[i]-y[j]) for (i,j),w in weights.items())
            assert isclose(direct_energy,edge_energy,rel_tol=1e-11,abs_tol=1e-9)
            energycases+=1
        for i in set(range(len(P)))-set(h):
            for coord in (0,1):
                z=sum(w*(P[i][coord]-P[j if i==k else k][coord]) for (k,j),w in weights.items() if i in (k,j))
                assert abs(z)<1e-8
                linear+=1
        I=sorted(set(range(len(P)))-set(h))
        boundary={v:rng.uniform(-2,3) for v in h}
        if I:
            A=[[0.]*len(I) for _ in I]; rhs=[0.]*len(I)
            for k,v in enumerate(I):
                for e,w in weights.items():
                    if v not in e: continue
                    u=next(x for x in e if x!=v)
                    assert w>=0
                    A[k][k]+=w
                    if u in boundary: rhs[k]+=w*boundary[u]
                    else: A[k][I.index(u)]-=w
            values=solve(A,rhs)
            assert all(min(boundary.values())-1e-10<=x<=max(boundary.values())+1e-10 for x in values)
            f=boundary|dict(zip(I,values))
            for v in I:
                residual=sum(w*(f[v]-f[next(x for x in e if x!=v)]) for e,w in weights.items() if v in e)
                assert abs(residual)<1e-9
            def energy(f): return sum(w*(f[u]-f[v])**2 for (u,v),w in weights.items())/2
            g=f.copy()
            for v in I: g[v]+=rng.uniform(-1,1)
            assert energy(f)<=energy(g)+1e-10
            dirichlet+=1
        models+=1;flipcount+=flips
    return models,flipcount,dualcount,energycases,linear,dirichlet

def tri_angles(a,b,c):
    return [atan2(norm(cross(sub(u,v),sub(w,v))),dot(sub(u,v),sub(w,v))) for v,u,w in ((a,b,c),(b,a,c),(c,a,b))]
def area(a,b,c): return norm(cross(sub(b,a),sub(c,a)))/2
def total_area(P,fs): return sum(area(*(P[i] for i in t)) for t in fs)
def test_curvature():
    rng=Random(5432); surfaces=variations=neg=0
    for trial in range(220):
        n=5+trial%10
        P=[(0.,0.,rng.uniform(-1,1))]
        P.extend((cos(2*pi*j/n),sin(2*pi*j/n),rng.uniform(-1,1)) for j in range(n))
        fs={face(0,1+j,1+(j+1)%n) for j in range(n)}
        if trial%2:
            P.append((0.,0.,-2.))
            fs|={face(n+1,1+j,1+(j+1)%n) for j in range(n)}
        ed=edges(fs)
        bv={v for e,ts in ed.items() if len(ts)==1 for v in e}
        angles=defaultdict(float)
        area_v=defaultdict(float)
        w=defaultdict(float)
        for t in fs:
            pts=[P[i] for i in t]
            theta=tri_angles(*pts); A=area(*pts)
            assert isclose(sum(theta),pi,abs_tol=2e-12)
            for i,angle in zip(t,theta):
                angles[i]+=angle;area_v[i]+=A/3
            for i,j in combinations(t,2):
                k,=set(t)-{i,j}
                w[i,j]+=cot(P[i],P[j],P[k])/2
        total=sum((pi if v in bv else 2*pi)-theta for v,theta in angles.items())
        chi=len(P)-len(ed)+len(fs)
        assert chi==(1 if not trial%2 else 2)
        assert isclose(total,2*pi*chi,abs_tol=5e-12)
        assert isclose(sum(area_v.values()),total_area(P,fs),abs_tol=1e-12)
        # Compare analytical gradient with central differences of independently computed areas.
        Y=[tuple(rng.uniform(-1,1) for _ in range(3)) for p in P]
        expected=sum(weight*dot(sub(P[i],P[j]),sub(Y[i],Y[j])) for (i,j),weight in w.items())
        eps=1e-6
        pp=[tuple(x+eps*y for x,y in zip(p,z)) for p,z in zip(P,Y)]
        pm=[tuple(x-eps*y for x,y in zip(p,z)) for p,z in zip(P,Y)]
        actual=(total_area(pp,fs)-total_area(pm,fs))/(2*eps)
        assert isclose(expected,actual,rel_tol=2e-7,abs_tol=2e-7),(expected,actual)
        neg+=sum(weight<0 for weight in w.values())
        surfaces+=1;variations+=1
    return surfaces,variations,neg

def test_examples():
    p=[(0,0),(2,0),(1,.5)]
    w={(0,1):cot(p[0],p[1],p[2])/2,(0,2):cot(p[0],p[2],p[1])/2,(1,2):cot(p[1],p[2],p[0])/2}
    assert w=={(0,1):-.375,(0,2):1.,(1,2):1.}
    f=[0,2,1]
    assert sum(a*(f[i]-f[j])**2 for (i,j),a in w.items())/2==.25
    P=[(0,0),(1,0),(0,1),(-1,0),(0,-1)]
    fs={face(0,i,1+i%4) for i in range(1,5)}
    f=[2.5,1,2,3,4]
    w={e:sum(cot(P[e[0]],P[e[1]],P[next(i for i in t if i not in e)]) for t in ts)/2 for e,ts in edges(fs).items()}
    assert all(w[0,i]==1 for i in range(1,5))
    assert sum(w[0,i]*(f[0]-f[i]) for i in range(1,5))==0
    # Counterclockwise fan: planar interiors exact harmonic linear coordinates.
    return 2

if __name__=="__main__":
    print("GW54 Delaunay, flips, duals, energy, linear precision, Dirichlet:",test_delaunay())
    print("GW54 Gauss-Bonnet surfaces, area variations, negative weights:",test_curvature())
    print("GW54 explicit energy and Dirichlet examples:",test_examples())
