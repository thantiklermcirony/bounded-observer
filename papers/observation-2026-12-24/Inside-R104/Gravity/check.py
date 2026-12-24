"""Exact normal-frame tests. Python 3 + SymPy. No data inputs."""
import sympy as s
from itertools import combinations_with_replacement as pairs

d = range(3)
coords = list(pairs(d, 2))
def mat(y):
    return s.Matrix(3,3,lambda i,j:y[coords.index(tuple(sorted((i,j))))])
def vec(m):
    return s.Matrix([m[i,j] for i,j in coords])
def rows(r):
    return s.Matrix([sum(r[i][i,j] for i in d) for j in d])
X = [mat(s.symbols(f"x{i}_:6")) for i in d]
x = s.Matrix.vstack(*map(vec, X))
def zero_on_kernel(op, params):
    D = rows(X).jacobian(x)
    ker = s.Matrix.hstack(*D.nullspace())
    assert D.rank() == 3 and ker.shape == (18,15)
    C = (rows([op(e) for e in X]).jacobian(x)*ker).reshape(45,1).jacobian(params)
    assert C.rank() == len(params)-1
    print(f"{len(params)} coefficients, {C.rank()} independent conditions, one free scale")
    return C.nullspace()[0]
a = s.Matrix(6,6,s.symbols('a:36'))
assert zero_on_kernel(lambda y:mat(a*vec(y)),list(a)).reshape(6,6)==s.eye(6)
# Hessian of U in independent coordinates, with the correct factor
# for a symmetric off-diagonal entry of the trace derivative.
ij = list(pairs(range(6), 2))
h = s.symbols('h:21')
H = s.Matrix(6,6,lambda i,j:h[ij.index(tuple(sorted((i,j))))])
def traced(y):
    L = mat(s.diag(*[1 if i==j else s.Rational(1,2) for i,j in coords])*H*vec(y))
    return L - s.eye(3)*s.trace(L)
n = zero_on_kernel(traced,h)
P = X[0]
T = s.trace(P**2) - s.trace(P)**2/2
H0 = s.hessian(T,vec(P))
assert H.subs(dict(zip(h,n)))==H0
print("Hessian in order 11,12,13,22,23,33 =", H0.tolist())
t = s.symbols('t:18')
r = [mat(t[6*k:6*k+6]) for k in d]
R = s.Matrix([r[k][a,i]+r[a][k,i] for i in d for a,k in coords]).jacobian(t)
assert R.rank()==18
print("Scalar Hessian test: rank 18/18, no gradient dependence in A")
p,u,b,V = s.symbols("p u b V",positive=True)
for M in [(p**2+b*u**2)/2+V,s.sqrt((1+p**2)*(1+b*u**2))-1]:
    assert s.simplify(M.diff(p)*M.diff(u)-b*p*u)==0
    speed = s.simplify((M.diff(p,2)*M.diff(u,2)).subs(u,0))
    print("Passing scalar model, squared speed =", speed)
assert s.simplify(speed-b/(1+p**2))==0
print("PASS")
