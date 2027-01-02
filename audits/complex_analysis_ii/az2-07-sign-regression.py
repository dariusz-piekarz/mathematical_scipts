import sympy as S
x,y,xi,eta=S.symbols('x y xi eta',real=True)
lam=S.Function('lambda',positive=True)(x,y)
H=S.Function('H',positive=True)(x,y)
u=S.Function('u',real=True)(x,y)
v=S.Function('v',real=True)(x,y)
a=S.Function('a',real=True)(x,y)+S.I*S.Function('b',real=True)(x,y)
f=S.Function('c',real=True)(x,y)+S.I*S.Function('d',real=True)(x,y)
dx=lambda t:S.diff(t,x)
dy=lambda t:S.diff(t,y)
dz=lambda t:(dx(t)-S.I*dy(t))/2
db=lambda t:(dx(t)+S.I*dy(t))/2
st=lambda p:S.Matrix([-p[1],p[0]])
d=lambda t:S.Matrix([dx(t),dy(t)])
ext=lambda p:dx(p[1])-dy(p[0])
star2=lambda c:c/lam**2
delta=lambda p:-star2(ext(st(p)))
lap=lambda t:-(dx(dx(t))+dy(dy(t)))/lam**2
ad=lambda t:-2*dz(H*t)/(lam**2*H)
checks={
  'star_square_1':st(st(d(u)))+d(u),
  'scalar_laplacian':delta(d(u))-lap(u),
  'coexact_delta':delta(st(d(v))),
  'coexact_exterior':star2(ext(st(d(v))))+lap(v),
  'adjoint_weighted_integrand':H*lam**2*f*S.conjugate(ad(a))+2*f*db(H*S.conjugate(a)),
  'D_Dstar_symbol':(S.I/2*(xi+S.I*eta))*(-S.I/lam**2*(xi-S.I*eta))-(xi**2+eta**2)/(2*lam**2),
  'trivial_bundle_factor':-2*dz(db(f))/lam**2-lap(f)/2,
  'CR_from_harmonic':db(a) - ((dx(S.re(a))-dy(S.im(a))) + S.I*(dx(S.im(a))+dy(S.re(a))))/2
}
for name,value in checks.items():
    def simplify_real_jets(t):
        # Derivatives of real-valued functions in real coordinates are real;
        # SymPy does not propagate this assumption through Derivative.
        t=t.replace(lambda e: e.func==S.conjugate and isinstance(e.args[0],S.Derivative) and e.args[0].expr.is_real is True, lambda e: e.args[0])
        return S.simplify(t)
    if isinstance(value,S.MatrixBase): ok=all(simplify_real_jets(t)==0 for t in value)
    else: ok=simplify_real_jets(value)==0
    print(name, 'PASS' if ok else 'FAIL')
    assert ok
print(f'{len(checks)}/{len(checks)} checks passed')
