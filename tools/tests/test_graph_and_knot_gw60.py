"""Exact finite-field checks for the two-variable skein recurrences.

The polynomial existence and uniqueness theorems are not inferred from tests.
The bracket comes independently from two-strand Temperley--Lieb multiplication.
"""
from itertools import product

P = 1009
I = next(i for i in range(2, P) if i*i % P == P-1)


def inv(a):
    assert a % P
    return pow(a, -1, P)


def homfly(a, z, n):
    d = (a-inv(a))*inv(z) % P
    h = [d, 1]
    for k in range(2, n+1):
        h.append((inv(a)**2*h[k-2] + inv(a)*z*h[k-1]) % P)
    return h[n]


def dubrovnik(a, z, n):
    d = (1+(a-inv(a))*inv(z)) % P
    t = [d, a]
    for k in range(2, n+1):
        t.append((t[k-2] + z*(t[k-1]-pow(a, -(k-1), P))) % P)
    return t[n]


def original(a, z, n):
    d = ((a+inv(a))*inv(z)-1) % P
    t = [d, a]
    for k in range(2, n+1):
        t.append((-t[k-2]+z*(t[k-1]+pow(a, -(k-1), P))) % P)
    return t[n]


def bracket(A, n):
    """Trace of (A*1 + A^-1*e)^n, e^2=delta*e."""
    B = inv(A)
    delta = (-A*A-B*B) % P
    x, y = 1, 0
    for _ in range(n):
        x, y = A*x % P, (B*x+A*y+B*delta*y) % P
    return (delta*x+y) % P


def bracket_states(A, signs):
    """Independent enumeration: connect pairs of labelled vertices."""
    n = len(signs)
    delta = (-A*A-inv(A)**2) % P
    out = 0
    for smooth in product((0, 1), repeat=n):
        parent = list(range(2*(n+1)))
        def root(v):
            while parent[v] != v:
                v = parent[v]
            return v
        def join(v, w):
            parent[root(v)] = root(w)
        exponent = 0
        for j, (sign, horizontal) in enumerate(zip(signs, smooth)):
            u, v, s, t = 2*j, 2*j+1, 2*j+2, 2*j+3
            if horizontal:
                join(u, v)
                join(s, t)
            else:
                join(u, s)
                join(v, t)
            exponent += sign*(1-2*horizontal)
        join(0, 2*n)
        join(1, 2*n+1)
        circles = len({root(v) for v in range(len(parent))})
        out += pow(A, exponent, P)*pow(delta, circles-1, P)
    return out % P


def conway(z, n):
    p, q = 0, 1
    if n == 0:
        return p
    for _ in range(2, n+1):
        p, q = q, (p+z*q) % P
    return q


def main():
    checks = 0
    for A in range(2, 25):
        a = -pow(A, 3, P) % P
        z = (A-inv(A)) % P
        if not z:
            continue
        t = pow(A, -4, P)
        u = pow(A, -2, P)
        zj = (u-inv(u)) % P
        if not zj:
            continue
        for n in range(19):
            br = bracket(A, n)
            assert dubrovnik(a, z, n) == br
            assert homfly(inv(t), zj, n) == pow(a, -n, P)*br % P
            if n < 9:
                assert bracket_states(A, [1]*n) == br
                assert bracket_states(A, [-1]*n) == bracket(inv(A), n)
                if n >= 2:
                    assert bracket_states(A, [1]*(n-2)+[1, -1]) == bracket(A, n-2)
            checks += 1
    for a in range(2, 17):
        for z in range(1, 10):
            for n in range(13):
                m = 2 if n % 2 == 0 else 1
                h = homfly(a, z, n)
                assert homfly(a, -z, n) == (-1)**(m-1)*h % P
                assert homfly(-a, z, n) == (-1)**(m-1)*h % P
                assert homfly(1, z, n) == conway(z, n)
                d = dubrovnik(a, z, n)
                l = original(I*a % P, -I*z % P, n)
                assert d == (-1)**(m-1)*pow(I, -n, P)*l % P
                checks += 1
            assert homfly(a,z,2) == (pow(a,-2,P)*(a-inv(a))*inv(z)+inv(a)*z) % P
            assert homfly(a,z,3) == (2*pow(a,-2,P)-pow(a,-4,P)+pow(a,-2,P)*z*z) % P
            d = (1+(a-inv(a))*inv(z)) % P
            assert dubrovnik(a,z,2) == (d+z*(a-inv(a))) % P
            assert dubrovnik(a,z,3) == (a+z*(d-pow(a,-2,P))+z*z*(a-inv(a))) % P
            checks += 1
    print(f"GW60: {checks} exact finite-field model groups PASS")


if __name__ == "__main__":
    main()
