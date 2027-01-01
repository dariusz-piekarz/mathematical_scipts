"""AZ2-08: symboliczne kontrole lokalnych konwencji parowania; nie zastępują dowodów."""
import sympy as s

t, tb, p, pb, H, a, ab, b, l = s.symbols('t tb p pb H a ab b l', nonzero=True)
assert s.det(s.Matrix([[1, -s.I], [1, s.I]])) == 2*s.I
assert s.simplify((a/(t*pb))*(b*t/p)*pb*p-a*b) == 0
assert s.simplify(t*tb*H*(ab/(tb*p))*p/t-H*ab) == 0
assert s.simplify(s.I*2*H*a*ab/l**2*l**2-2*s.I*H*a*ab) == 0
print("AZ2-08: 4/4")
