"""Finite SPD Hodge complexes, Green identities and spectral pairing."""
from itertools import combinations
from random import Random
import numpy as np

def complex_from_maximal(maxima):
    d=max(len(x) for x in maxima)-1
    faces=[sorted({s for m in maxima for s in combinations(m,p+1)}) for p in range(d+1)]
    D=[]
    for p in range(d):
        row={s:i for i,s in enumerate(faces[p+1])}
        col={s:i for i,s in enumerate(faces[p])}
        a=np.zeros((len(row),len(col)))
        for s,i in row.items():
            for j in range(p+2):a[i,col[s[:j]+s[j+1:]]]=(-1)**j
        D.append(a)
    for i in range(len(D)-1):assert np.max(np.abs(D[i+1]@D[i]))==0
    return faces,D

def test(maxima,rng):
    faces,D=complex_from_maximal(maxima)
    d=len(faces)-1
    R=[]
    for f in faces:
        A=rng.normal(size=(len(f),len(f)))
        R.append(np.linalg.cholesky(np.eye(len(f))+A.T@A).T)
    T=[R[i+1]@a@np.linalg.inv(R[i]) for i,a in enumerate(D)]
    eig=[];greens=[];projs=[];chi=0;dims=0
    for p,f in enumerate(faces):
        n=len(f);chi+=(-1)**p*n
        prev=T[p-1] if p else np.zeros((n,0))
        nex=T[p] if p<d else np.zeros((0,n))
        L=prev@prev.T+nex.T@nex
        val,U=np.linalg.eigh(L)
        tol=max(1.,np.max(val))*1e-10
        assert np.min(val)>-tol
        harmonic=val<=tol
        H=U[:,harmonic]@U[:,harmonic].T
        G=(U[:,~harmonic]/val[~harmonic])@U[:,~harmonic].T
        assert np.max(np.abs(L@G-(np.eye(n)-H)))<1e-7
        assert np.max(np.abs(G@L-(np.eye(n)-H)))<1e-7
        assert np.max(np.abs(H+prev@prev.T@G+nex.T@nex@G-np.eye(n)))<1e-7
        dims+=(-1)**p*np.count_nonzero(harmonic)
        eig.append(val);greens.append(G);projs.append(H)
    assert dims==chi
    for p,A in enumerate(T):
        assert np.max(np.abs(A@greens[p]-greens[p+1]@A))<1e-7
        s=np.linalg.svd(A,compute_uv=False)
        x=np.linalg.eigvalsh(A.T@A);y=np.linalg.eigvalsh(A@A.T)
        positive=lambda v: np.sort(v[v>max(1.,np.max(v))*1e-10])
        assert np.allclose(positive(x),positive(y),atol=1e-9)
        assert np.allclose(positive(x),positive(s*s),atol=1e-9)
    for t in (0.,.05,.2,1.3,4.):
        trace=sum((-1)**p*np.exp(-t*val).sum() for p,val in enumerate(eig))
        assert abs(trace-chi)<1e-7
    return sum(len(f) for f in faces)

def run():
    rng=Random(60125);nr=np.random.default_rng(60125)
    models=[[(0,1),(1,2),(0,2)],[(0,1,2)],[(0,1,2,3)],[(0,),(1,)]]
    for _ in range(160):
        n=rng.randrange(3,8);d=rng.randrange(1,min(3,n-1)+1)
        tops=list(combinations(range(n),d+1))
        models.append(rng.sample(tops,rng.randint(1,min(6,len(tops)))))
    n=sum(test(m,nr) for m in models)
    print(f"DGR05: {len(models)} SPD complexes, {n} cochain dimensions, Green and paired spectra/heat trace PASS")
if __name__=="__main__":run()
