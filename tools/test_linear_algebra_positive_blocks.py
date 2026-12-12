"""Deterministic AL-16 regressions, including complex and singular blocks."""
import numpy as np


def close(a, b):
    np.testing.assert_allclose(a, b, atol=1e-9, rtol=1e-9)


def star(a):
    return a.conj().T


def psd(a):
    return np.allclose(a, star(a)) and np.all(np.linalg.eigvalsh(a) >= -1e-9)


def rank(a):
    return np.linalg.matrix_rank(a, tol=1e-9) if a.size else 0


def main():
    rng = np.random.default_rng(2607)
    cases = 0
    for p, q in [(0, 0), (0, 2), (2, 0), (1, 2), (3, 2)]:
        for _ in range(12):
            b = rng.integers(-2, 3, (p, q)) + 1j*rng.integers(-2, 3, (p, q))
            a = np.diag(np.arange(1, p+1)).astype(complex)
            s = np.diag(np.arange(q) % 2).astype(complex)
            ai = np.linalg.inv(a)
            d = s + star(b) @ ai @ b
            h = np.block([[a, b], [star(b), d]])
            u = np.block([[np.eye(p), ai @ b], [np.zeros((q, p)), np.eye(q)]])
            close(h, star(u) @ np.block([[a, np.zeros((p,q))], [np.zeros((q,p)), s]]) @ u)
            assert psd(h) and rank(h) == p + rank(s)
            close(np.linalg.det(h), np.linalg.det(a)*np.linalg.det(s))
            if q:
                x = rng.normal(size=q) + 1j*rng.normal(size=q)
                z = -ai @ b @ x
                v = np.concatenate((z,x))
                close(star(v) @ h @ v, star(x) @ s @ x)
            cases += 1
    a = np.diag([2., 0.]); d = np.diag([3., 0.]); b = np.array([[1j,0],[0,0]])
    h = np.block([[a,b],[star(b),d]])
    ap = np.linalg.pinv(a); dp = np.linalg.pinv(d)
    assert psd(h) and psd(d-star(b)@ap@b)
    close(a@ap@b,b)
    t = np.diag([1/np.sqrt(2),0]) @ b @ np.diag([1/np.sqrt(3),0])
    assert np.linalg.norm(t,2) <= 1
    close(np.diag([np.sqrt(2),0])@t@np.diag([np.sqrt(3),0]),b)
    bad = np.array([[0.,0.],[1.,0.]])
    assert psd(d-star(bad)@ap@bad) and not psd(np.block([[a,bad],[star(bad),d]]))
    cases += 2
    for _ in range(40):
        x = rng.integers(-3,4,(3,3)) + 1j*rng.integers(-3,4,(3,3))
        y = rng.integers(-3,4,(3,3)) + 1j*rng.integers(-3,4,(3,3))
        a = np.eye(3)+x@star(x); c = y@star(y); b = a+c
        assert psd(np.linalg.inv(a)-np.linalg.inv(b))
        assert psd(a*c) and psd(b*c-a*c)
        cases += 1
    for n,r in [(0,2),(2,0),(2,3),(3,2)]:
        for _ in range(10):
            a = np.diag(np.arange(1,n+1)).astype(float); ai = np.linalg.inv(a)
            u = rng.integers(-2,3,(n,r)).astype(float); v = star(u)
            c = np.diag(np.arange(r)%2).astype(float)
            w = np.eye(r)+c@v@ai@u; m = a+u@c@v
            close(np.linalg.det(m),np.linalg.det(a)*np.linalg.det(w))
            close(np.linalg.inv(m),ai-ai@u@np.linalg.solve(w,c)@v@ai)
            cases += 1
    u = np.array([[1.],[1.]]); v = np.array([[-1.,0.]])
    m = np.eye(2)+u@v
    assert rank(m)==1
    close(m@u,np.zeros((2,1)))
    cases += 1
    print(f'AL-16: {cases} deterministic cases PASS')


if __name__ == '__main__':
    main()
