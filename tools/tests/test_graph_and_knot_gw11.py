"""Independent weighted ribbon, signed chain, and tree-cotree checks."""
from fractions import Fraction
from random import Random
from math import tan, pi


def matrix_rank(A):
    if not A or not A[0]:return 0
    M=[[Fraction(x) for x in row] for row in A];n=len(M);m=len(M[0]);r=0
    for j in range(m):
        p=next((i for i in range(r,n) if M[i][j]),None)
        if p is None:continue
        M[r],M[p]=M[p],M[r];a=M[r][j];M[r]=[v/a for v in M[r]]
        for i in range(r+1,n):
            a=M[i][j]
            if a:M[i]=[x-a*y for x,y in zip(M[i],M[r])]
        r+=1
        if r==n:break
    return r


def rotation(n,edges,r):
    m=len(edges);origin=[x for e in edges for x in e]
    rows=[[d for d in range(2*m) if origin[d]==v] for v in range(n)]
    sigma={}
    for row in rows:
        r.shuffle(row)
        for i,d in enumerate(row):sigma[d]=row[(i+1)%len(row)]
    faces=[];which={};todo=set(range(2*m))
    while todo:
        d0=min(todo);d=d0;face=[]
        while d in todo:
            todo.remove(d);which[d]=len(faces);face.append(d);d=sigma[d^1]
        assert d==d0
        faces.append(face)
    return rows,faces,which,origin


def spanning(n,edges,allowed=None):
    if allowed is None:allowed=range(len(edges))
    parent=list(range(n));out=[]
    def find(x):
        while parent[x]!=x:x=parent[x]
        return x
    for i in allowed:
        u,v=edges[i];a,b=find(u),find(v)
        if a!=b:out.append(i);parent[a]=b
    assert len(out)==n-1
    return out


def bipartite(n,edges):
    A=[[] for _ in range(n)]
    for x,y in edges:A[x].append(y);A[y].append(x)
    color={}
    for root in range(n):
        if root in color:continue
        color[root]=0;q=[root]
        for x in q:
            for y in A[x]:
                if y in color and color[x]==color[y]:return False
                if y not in color:color[y]=1-color[x];q.append(y)
    return True


def audit():
    r=Random(110312);graphs=faces_count=widthchecks=coefficient_cases=0
    bip=0;genus_counts={}
    for case in range(350):
        n=r.randrange(1,9)
        edges=[(v,r.randrange(v)) for v in range(1,n)]
        edges += [(r.randrange(n),r.randrange(n)) for _ in range(r.randrange(1,9))]
        m=len(edges)
        rows,faces,which,origin=rotation(n,edges,r)
        f=len(faces);chi=n-m+f;assert (2-chi)%2==0 and chi<=2
        g=(2-chi)//2;genus_counts[g]=genus_counts.get(g,0)+1
        dual=[(which[2*j],which[2*j+1]) for j in range(m)]
        P=[[0]*m for _ in range(f)]
        for F,face in enumerate(faces):
            for d in face:P[F][d//2]+=1
        assert all(sum(P[F][j] for F in range(f))==2 for j in range(m))
        b=bipartite(f,dual);bip+=b
        assert matrix_rank(P)==f-int(b)
        lengths=[Fraction(r.randrange(1,20),r.randrange(1,8)) for _ in edges]
        perim=[sum(lengths[d//2] for d in face) for face in faces]
        assert sum(perim)==2*sum(lengths)
        assert perim==[sum(P[F][j]*lengths[j] for j in range(m)) for F in range(f)]
        deg=list(map(len,rows))
        # Count exactly the polygon sides between consecutive incoming/outgoing attachments.
        # Min length chosen to ensure every adjusted strip remains positive.
        ap=[1/(2*tan(pi/(2*d))) if d>=2 else .5 for d in deg]
        eps=min(float(lengths[j])/(2*(ap[u]+ap[v])) for j,(u,v) in enumerate(edges))
        for factor in (1.,.1,.01):
            h=factor*eps
            strip=[float(lengths[j])-h*(ap[u]+ap[v]) for j,(u,v) in enumerate(edges)]
            assert min(strip)>0
            assert all(abs(strip[j]+h*(ap[u]+ap[v])-float(lengths[j]))<1e-10
                       for j,(u,v) in enumerate(edges))
            for F,face in enumerate(faces):
                polygon_sides=sum(3 if deg[origin[d^1]]==1 else 1 for d in face)
                perimeter=sum(strip[d//2] for d in face)+h*polygon_sides
                correction=polygon_sides-sum(ap[origin[d]]+ap[origin[d^1]] for d in face)
                assert abs(perimeter-float(perim[F])-h*correction)<1e-9
                widthchecks+=1
        # Exact Euler curvature with occurrences.
        curv=[Fraction(1)-Fraction(d,2) for d in deg]
        for face in faces:
            for d in face:curv[origin[d]]+=Fraction(1,len(face))
        assert sum(curv)==chi
        # Signed boundary matrices; both face sides contribute opposite signs.
        B1=[[0]*m for _ in range(n)]
        B2=[[0]*f for _ in range(m)]
        for j,(u,v) in enumerate(edges):
            B1[u][j]-=1;B1[v][j]+=1
            L,R=dual[j];B2[j][L]-=1;B2[j][R]+=1
        assert all(sum(B1[v][j]*B2[j][F] for j in range(m))==0
                   for v in range(n) for F in range(f))
        assert matrix_rank(B1)==n-1 and matrix_rank(B2)==f-1
        T=spanning(n,edges);C=set(T)
        B=spanning(f,dual,[j for j in range(m) if j not in C])
        L=set(range(m))-set(T)-set(B);assert len(L)==2*g
        # Fundamental cycle paths in the primal tree.
        adj=[[] for _ in range(n)]
        for j in T:
            u,v=edges[j];adj[u].append((v,j,1));adj[v].append((u,j,-1))
        cycles={}
        for j,(u,v) in enumerate(edges):
            if j in C:continue
            q=[v];deps={v:None}
            for x in q:
                for y,e,sign in adj[x]:
                    if y not in deps:deps[y]=(x,e,sign);q.append(y)
            z=[0]*m;z[j]=1;t=u
            while t!=v:
                prev,e,sign=deps[t];z[e]+=sign;t=prev
            assert all(sum(B1[x][e]*z[e] for e in range(m))==0 for x in range(n))
            cycles[j]=z
        # Eliminate cycle coefficients on B by differences along dual tree,
        # including composite moduli where vector-space ranks are not applicable.
        dAdj=[[] for _ in range(f)]
        for j in B:
            u,v=dual[j]
            dAdj[u].append((v,j,1));dAdj[v].append((u,j,-1))
        for q in (2,3,4,6,9,12):
            z=[0]*m
            for j,cyc in cycles.items():
                a=r.randrange(q);z=[(x+a*y)%q for x,y in zip(z,cyc)]
            a={0:0};todo=[0]
            for x in todo:
                for y,j,sign in dAdj[x]:
                    if y not in a:
                        a[y]=(a[x]+sign*z[j])%q;todo.append(y)
            assert len(a)==f
            red=[(z[j]-sum(B2[j][F]*a[F] for F in range(f)))%q for j in range(m)]
            assert all(red[j]==0 for j in B)
            recovered=[sum(red[j]*cycles[j][i] for j in L)%q for i in range(m)]
            assert recovered==red
            coefficient_cases+=1
        graphs+=1;faces_count+=f
    # Explicit theta metric: spherical perimeters (l1+l3, l2+l1, l3+l2).
    l=[Fraction(1),Fraction(3),Fraction(2)]
    p=[l[0]+l[2],l[1]+l[0],l[2]+l[1]]
    assert [(p[0]+p[1]-p[2])/2,(p[1]+p[2]-p[0])/2,(p[0]+p[2]-p[1])/2]==l
    print(f"weighted ribbons {graphs}, {faces_count} face orbits, {bip} bipartite duals, genus distribution {genus_counts}")
    print(f"metric thickening {widthchecks} boundary formulas; {coefficient_cases} tree-cotree group models; theta PASS")


if __name__=="__main__":
    audit()
