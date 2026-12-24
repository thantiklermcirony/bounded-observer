"""Exact algebra for four spin-1/2 swaps. Run under Python 3 with SymPy."""
from sympy import (Matrix, eye, zeros, sqrt, Rational, I, symbols, pi, sin,
                   cos, expand, simplify, kronecker_product as kron)

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")


def equal_matrix(lhs, rhs):
    assert lhs.shape == rhs.shape
    for x in lhs - rhs:
        assert expand(x) == 0, x


def swap(i, j):
    # Basis |s1 s2 s3 s4>, binary down=1. Use one-based slot indices.
    op = zeros(16)
    for col in range(16):
        row = col
        if ((col >> (4-i)) ^ (col >> (4-j))) & 1:
            row ^= (1 << (4-i)) | (1 << (4-j))
        op[row, col] = 1
    return op


def ket(j):
    return eye(16)[:, j]


edges = [(1, 2), (3, 4), (1, 3), (1, 4), (2, 3), (2, 4)]
P = [swap(i, j) for i, j in edges]
a, b, c, d, e, f, J = symbols("a b c d e f J", real=True)
H = sum((x * p for x, p in zip([a, b, c, d, e, f], P)), zeros(16))
Q = (eye(16) + P[0]) * (eye(16) + P[1]) / 4
S = Matrix([0, -1, 1, 0]) / sqrt(2)
D = kron(S, S)
A = (ket(8) - ket(4)) / sqrt(2)
B = (ket(2) - ket(1)) / sqrt(2)
Z = (ket(8) + ket(4) - ket(2) - ket(1)) / 2
g = c+d+e+f
u, v = c-d, e-f
h, w, k = (u-v)/2, (u+v)/sqrt(2), -(c+d-e-f)/sqrt(2)
block = Matrix([[-a+b+g/2, h, k], [h, a-b+g/2, w], [k, w, a+b]])
L = zeros(16)
for i in range(4):
    for col in range(16):
        if not (col & (1 << i)):
            L[col | (1 << i), col] = 1
equal_matrix(H*L, L*H)
bases = [Matrix.hstack(A, B, Z)]
for _ in range(2):
    bases.append(L*bases[-1]/sqrt(2))
W = Matrix.hstack(D, *bases)
equal_matrix(W.T*W, eye(10))
for V in bases:
    equal_matrix(H*V, V*block)
    equal_matrix(Q*V, Matrix.hstack(zeros(16, 2), V[:, 2]))
equal_matrix(L*bases[-1], zeros(16, 3))
print("Full 16-state swap action verified on three triplet copies and all spin projections.")
print("Both-triplet projector selects exactly Z on each 3-dimensional block.")

var = h**2 + w**2
assert expand((block**2)[1, 1] - block[1, 1]**2 - var) == 0
assert expand(2*J**2-var - ((J**2-u**2)+(J**2-v**2)+(u-v)**2/4)) == 0
assert expand(block[1, 1] - block[2, 2] - 2*(g/4-b)) == 0
x, y, l, m, r, s = symbols("x y l m r s", real=True)
vel = -I*block*Matrix([l+I*m, x+I*y, r+I*s])
dq = 4*(x*vel[1].as_real_imag()[0]+y*vel[1].as_real_imag()[1])
aux = (x*(h*l+w*r)+y*(h*m+w*s))**2 + (x*x+y*y)*((h*r-w*l)**2+(h*s-w*m)**2)
assert expand(16*var*(x*x+y*y)*(l*l+m*m+r*r+s*s) - dq**2 - 16*aux) == 0
print("Variance deficit, resonance and survival-rate sum of squares verified.")

X = Matrix([[0, 1], [1, 0]])
theta = symbols("theta", real=True)
for sign in (1, -1):
    cfg = {c: J*(1+sign)/2, e: J*(1+sign)/2, d: J*(1-sign)/2, f: J*(1-sign)/2}
    G = H.subs(cfg)
    equal_matrix(G*D, (J-a-b)*D)
    center = a + J/2
    detuning = J/2-b
    R = Matrix([[detuning, sign*sqrt(2)*J], [sign*sqrt(2)*J, -detuning]])
    equal_matrix(R**2, (2*J**2+detuning**2)*eye(2))
    for V in bases:
        U = V[:, 1:]
        equal_matrix(G*U, U*(center*eye(2)+R))
    equal_matrix(R.subs(b, J/2), sign*sqrt(2)*J*X)
    # Resonant B,Z propagator in the rotating frame. Verify the ODE and endpoints.
    Vrot = cos(theta)*eye(2)-I*sign*sin(theta)*X
    equal_matrix(Vrot.diff(theta), -I*sign*X*Vrot)
    equal_matrix(Vrot.subs(theta, 0), eye(2))
    equal_matrix(Vrot.subs(theta, pi/2), -I*sign*X)
    for b0 in (0, J):
        assert simplify((2*J**2/(2*J**2+detuning**2)).subs(b, b0)) == Rational(8, 9)
    # Extremal angular rate requires vanishing real overlap all along a fastest path.
    cross = vel[1].conjugate()*(r+I*s) + (x-I*y)*vel[2]
    real_rate = cross.subs(cfg).as_real_imag()[0]
    assert expand(real_rate + 2*detuning*(x*s-y*r)) == 0
print("Both orientations: D stays singlet-singlet, resonant B goes to Z up to phase.")
print("Fastest T = pi/(2*sqrt(2)*J). Extreme arms with b=0 or b=J cap success at 8/9.")

signed = P[3]+P[5]-P[2]-P[4]
uniform = sum(P, zeros(16))
equal_matrix(signed*D, zeros(16, 1))
equal_matrix(uniform*D, zeros(16, 1))
for V in bases:
    equal_matrix(signed*V[:, 1:], -2*sqrt(2)*V[:, 1:]*X)
    equal_matrix(uniform*V, 2*V)
equal_matrix(J*(signed+uniform)/2, H.subs({a: J/2, b: J/2, c: 0, e: 0, d: J, f: J}))
equal_matrix(H.subs({d: c, f: e})*B, (a-b+c+e)*B)
print("Signed candidate, nonnegative shift, uniform control and blank symmetry checked.")
