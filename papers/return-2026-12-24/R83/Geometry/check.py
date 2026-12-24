"""Exact local intertwiners, all endpoint orders and reduced words. Requires SymPy."""
from collections import Counter
from itertools import permutations
from math import prod
import sympy as sp

if not __debug__:
    raise RuntimeError("Run without -O")
I = sp.I
rt = sp.sqrt(2)
kron = sp.kronecker_product
eye = sp.eye(2)
plus = sp.Matrix([[0, 1], [0, 0]])
Z = sp.diag(1, -1) / 2
up, down = eye[:, 0], eye[:, 1]
T = kron(up, up)
S = (kron(up, down) - kron(down, up)) / rt
M = (kron(up, down) + kron(down, up)) / rt
SS = kron(S, S)
A = kron(T, S)
B = kron(S, T)
C = (kron(T, M) - kron(M, T)) / rt


def zero(expr):
    if isinstance(expr, sp.MatrixBase):
        for entry in expr:
            zero(entry)
    else:
        assert sp.expand(expr) == 0, expr


def on_site(op, j):
    return kron(*(op if k == j else eye for k in range(4)))


x, y, p, q, t = sp.symbols("x y p q t", real=True)
s = (x, y, x-p, x-q)
swap = sp.eye(4)[:, [0, 2, 1, 3]]
gate = (x-y)*sp.eye(4) - I*swap
single = x*kron(plus, eye) + y*kron(eye, plus)
cross = I*(kron(plus, Z) - kron(Z, plus))
zero((single-cross)*gate - gate*(single+cross))
zero(gate.H*gate - ((x-y)**2+1)*sp.eye(4))
for op in (plus, Z):
    total = kron(op, eye) + kron(eye, op)
    zero(total*gate - gate*total)
r = gate.extract((2,1), (2,1))  # down on first site, down on second
win = sp.Matrix([[t-y, t-x-I]])
wout = sp.Matrix([[t-y-I, t-x]])
zero(wout*r - (x-y-I)*win)
print("PASS two-spin raising and polynomial transport, total spin, unitarity")

U = [on_site(plus, j) for j in range(4)]
V = [on_site(Z, j) for j in range(4)]
frame = sp.Matrix.hstack(A, B, C)
zero(frame.H*frame - sp.eye(3))
counts = Counter()
for order in permutations(range(4)):
    Q = sum((s[j]*U[j] for j in range(4)), sp.zeros(16))
    for j in range(4):
        for k in range(j+1, 4):
            a, b = order[j], order[k]
            Q += I*(U[a]*V[b] - V[a]*U[b])
    vec = Q*SS
    coef = frame.H*vec
    zero(frame*coef - vec)
    alt = int(all((order[k]<2) != (order[k+1]<2) for k in range(3)))
    for v, square in zip(coef, (((x-y)**2+1)/2, ((p-q)**2+1)/2, alt)):
        zero(v*sp.conjugate(v)-square)
    counts[alt] += 1
assert counts == {1:8, 0:16}
print("PASS raising weights on SS in 24 endpoint orders, 8 alternating")

def poly(order, v):
    return sp.expand(sum(v[j] * prod(t-s[k]-I for k in order[:i]) *
                         prod(t-s[k] for k in order[i+1:])
                         for i, j in enumerate(order)))


# Initially signal X, blank, signal Y, blank. Blank names can be exchanged.
src = poly((0, 2, 1, 3), [0, 0, -1/rt, 1/rt])
zero(src.subs(t, x+I))
zero(src.coeff(t, 2)*sp.conjugate(src.coeff(t, 2)) - ((p-q)**2+4)/2)
for rank, order in enumerate(((0,2,1,3), (2,0,3,1), (1,2,0,3), (2,1,3,0)),1):
    v = [(-1)**order.index(k) for k in range(4)]
    dest = poly(order, v)
    actual = sp.expand(dest.subs(t,x+I))
    if rank >= 3:
        actual = sp.expand(actual.subs(y, x-1))
    want = ((p+I)*(x-y+I)*(q+I), (I-p)*(q+I)*(x-y+I),
            (q+I)*(1+I)*(p-1), p-1-q-p*q + I*(q-1)*(1-p))[rank-1]
    zero(actual-want)
    if rank >= 3:
        top = dest.coeff(t,2).subs(y,x-1) / 2
        zero(top*sp.conjugate(top) - ((p+q-1)**2+4)/4)
        zero((2*((p-q)**2+4)-((p+q-1)**2+4)).subs(p,1) - ((q-2)**2+2))
print("PASS root test at all four ranks and leading-coefficient contradiction")

# Fixed initial spatial order. Superset of straight schedules.
# Verify order independence directly on the one-down block as a control.
words = Counter()
destinations = {}
def visit(order, matrix, depth):
    words[depth] += 1
    if order in destinations:
        zero(matrix-destinations[order])
    else:
        destinations[order] = matrix
    for i in range(3):
        a, b = order[i:i+2]
        if a < b:
            P = sp.eye(4)
            P.row_swap(a, b)
            nxt = ((s[a]-s[b])*sp.eye(4)-I*P)*matrix
            visit(order[:i]+(b,a)+order[i+2:], nxt.applyfunc(sp.expand), depth+1)

visit((0,1,2,3), sp.eye(4), 0)
assert len(destinations) == 24 and sum(words.values()) == 66
print("PASS 66 reduced words leading to 24 permutations, by length", list(words.values()))
print("The analytic argument covers arbitrary starting orders, ties and separated limits.")
