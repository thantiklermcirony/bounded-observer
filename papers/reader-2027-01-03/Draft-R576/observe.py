"""Flag-aware hidden-axis readout. Python 3 and NumPy. No circuit backend."""
from fractions import Fraction as F
from functools import reduce
from itertools import product
from math import prod
import numpy as np

I = np.eye(2, dtype=int)
X = np.array([[0, 1], [1, 0]])
Y = np.array([[0, -1], [1, 0]])  # physical Y = i * this real matrix
Z = np.diag([1, -1])
P = [X, Y, Z, I]
axes = range(3)
signs = (-1, 1)
kron = lambda *x: reduce(np.kron, x)
E = np.eye(16, dtype=int)


def raw(z):
    """Compute all conditional Pauli coefficients from 12 S and 24 D samples."""
    def hidden(w, i, j, s, t):
        return prod(1 if b == 3 else s*(b == i) + h*t*(b == j)
                    for b, h in zip(w, z))
    D = np.zeros((16,16), dtype=int)
    high = {}
    for w in product(range(4), repeat=4):
        coeff = sum((2 if i == j else -1)*hidden(w, i, j, s, t)
                    for i,j,s,t in product(axes, axes, signs, signs))
        assert coeff % 4 == 0
        coeff //= 4
        if 3 in w:
            assert coeff == 0
            continue
        high[w] = coeff
        if coeff:
            assert w.count(1) % 2 == 0
            D += coeff*(-1)**(w.count(1)//2)*kron(*(P[b] for b in w))
    return D, high


def dot(i, j):
    return sum((-1 if b == 1 else 1)*kron(*(P[b] if k in (i,j) else I
                                            for k in range(4))) for b in axes)


G = sum(kron(p,p,p,p) for p in (X,Y,Z))
A, B, C = [dot(0,j) @ dot(*[i for i in (1,2,3) if i != j]) for j in (1,2,3)]
Dall, Dbal = 2*(9*G-A-B-C), 2*(-3*G-A+B+C)
norms = [0, 0, 0]
for z in product(signs, repeat=4):
    D, coefficients = raw(z)
    order = sorted(range(4), key=lambda i: z[i])
    order += [4+i for i in order]
    sorted_D = D.reshape([2]*8).transpose(order).reshape(16,16)
    if abs(sum(z)) == 4:
        target, pauli, local, joint = Dall, 12, 12, 288
        optimum = coefficients[(0,)*4]
    elif sum(z) == 0:
        target, pauli, local, joint = Dbal, 4, 5, 160
        # Bloch vectors (X + z_i Z)/sqrt(2), denominator 4 in the product.
        optimum = F(sum(coefficients[w]*prod(z[i] for i in range(4) if w[i]==2)
                        for w in product((0,2), repeat=4)), 4)
    else:
        target, pauli, local, joint = 0*E, 0, 0, 0
        optimum = 0
    assert np.array_equal(sorted_D, target)
    assert max(map(abs, coefficients.values())) == abs(coefficients[(0,)*4]) == pauli
    assert abs(optimum) == local
    norms = [n+t for n,t in zip(norms, (16*pauli, 16*local, joint))]

print("Checked 16 flag strings, each with all 256 coefficients and 81 Pauli settings.")
a = F(2,5)
for name, weight in zip(("Pauli", "separable", "collective"), norms):
    ratio = F(weight, 16*96)
    p = F(1,2)+ratio*a**4/4
    print(f"{name:12} norm/a^4 = {str(ratio):4}   success = {p} = {float(p):.6%}")
assert norms == [768,864,1536]

# Bell columns are sqrt(2) times Phi+, Psi+, Phi-, Psi- in that order.
bell = np.array([[1,0,1,0],[0,1,0,1],[0,1,0,-1],[1,0,-1,0]])
# Each column is twice the corresponding normalized four-spin state.
T = kron(bell,bell)[:, [4*l+(l^d) for d in range(4) for l in range(4)]]
assert np.array_equal(T.T @ T, 4*E)
v = np.array([-1,1,1,0])
vv = np.outer(v,v)
trip = np.diag([1,1,1,0])
sing = np.diag([0,0,0,1])
I4 = np.eye(4,dtype=int)
R = np.zeros_like(E)  # 6 times the negative projector for balanced flags
for D, kind in ((Dall, "equal"), (Dbal, "balanced")):
    expected = np.zeros_like(E)
    if kind == "equal":
        expected[:4,:4] = 48*trip-8*vv+24*sing
    else:
        expected[:4,:4] = -16*trip+8*vv-24*sing
        R[:4,:4] = 6*I4-2*vv
    for d,(j,k) in enumerate(((0,1),(0,2),(1,2)), start=1):
        h = slice(4*d,4*d+4)
        swap = I4.copy()
        swap[[j,k]] = swap[[k,j]]
        if kind == "equal":
            w = I4[j]+I4[k]
            expected[h,h] = -8*I4-8*np.outer(w,w)
        else:
            expected[h,h] = 8*swap
            R[h,h] = 3*(I4-swap)
    assert np.array_equal(T.T @ D @ T, 4*expected)
    observable = np.diag([1]*4+[-1]*12) if kind == "equal" else 3*E-R
    denom = 1 if kind == "equal" else 3
    assert np.array_equal(observable @ observable, denom**2*E)
    score = F(int(np.trace(observable @ expected)), denom)
    assert score == (288 if kind == "equal" else 160)
    print(kind, "Bell/XOR blocks exact, signed trace", score)

# Necessary all-copy connection. 24 times the negative projector in original basis.
N = T @ R @ T.T
assert np.array_equal(N @ N, 24*N)
assert np.trace(N) == 6*24
U = E.reshape([2]*4+[16]).transpose(1,0,3,2,4).reshape(16,16)
V = E.reshape([2]*4+[16]).transpose(2,3,0,1,4).reshape(16,16)
h = T[:,3]  # twice |singlet_12 singlet_34>
l = h.reshape([2]*4).transpose(0,2,1,3).reshape(16)
assert np.array_equal(U @ N, N)
assert np.array_equal(N @ h, 24*h)
assert np.array_equal(N @ l, 12*h)
witness = F(int(np.trace((4*V-np.outer(h,h))@N)), 4*24)
assert witness == -1
print("Swap witness trace on negative projector", witness)
print("Mean CNOT count per 4-copy batch", F(2*2+6*F(9,2),16))
