"""R478. Two synchronized devices, both output signs available.
Python 3.11, NumPy 2.3.3. Run without -O. No input files.
The proof uses only Python integers and fractions in dtype=object arrays.
The independent diagnostic at the end uses floating point.
"""
from fractions import Fraction as F
from itertools import product
from math import isqrt

import numpy as np

if not __debug__:
    raise RuntimeError("Run without -O to enable checks")

Q = 2**80
SCALE = 10**12


class Box:
    """Real interval [lo/Q, hi/Q]."""

    def __init__(self, lo, hi):
        assert type(lo) is int and type(hi) is int and lo <= hi
        self.lo, self.hi = lo, hi

    def __add__(self, other):
        b = box(other)
        return Box(self.lo + b.lo, self.hi + b.hi)

    __radd__ = __add__

    def __neg__(self):
        return Box(-self.hi, -self.lo)

    def __sub__(self, other):
        return self + (-other)

    def __rsub__(self, other):
        return other + (-self)

    def __mul__(self, other):
        b = box(other)
        t = [x*y for x in (self.lo, self.hi) for y in (b.lo, b.hi)]
        return Box(min(t)//Q, -((-max(t))//Q))

    __rmul__ = __mul__

    def inv(self):
        assert self.lo > 0
        return Box(Q**2//self.hi, -((-Q**2)//self.lo))

    def root(self):
        assert self.lo >= 0
        return Box(isqrt(self.lo*Q), isqrt(self.hi*Q)+1)

    def rounded(self):
        k = ((self.lo+self.hi)*SCALE+Q)//(2*Q)
        assert (k-1)*Q < self.lo*SCALE <= self.hi*SCALE < (k+1)*Q
        return F(k, SCALE)


def box(x):
    if isinstance(x, Box):
        return x
    assert type(x) is int
    return Box(x*Q, x*Q)


I = np.eye(2, dtype=object)
X = I[::-1]
Z = np.diag(np.array([1, -1], dtype=object))
P = [I, X, X@Z, Z]  # third entry is -iY
K = (7*X + Z*box(5).root())*box(3).inv()
half = box(2).inv()


def modes(sig, r):
    """Real and imaginary components, omitting 1/sqrt(8)."""
    B = I if sig == 1 else X
    T = K-2*r*(X@B)
    H = T if sig == 1 else K
    d = (H@H)[0, 0].root()
    V = np.vstack((2*I, I, I, I, I))
    S = np.vstack((2*X, -r*(X@B), -r*(X@B), -X, K-3*X))
    for s in (1, -1):
        proj = (I + H*(s*d.inv()))*half
        h = (s*d - (2*r if sig == -1 else 0))*box(8).inv()
        x = (1+h)*half
        factor = half*(1-x*x).root().inv()
        v, u = V@proj, S@proj
        yield v, v*0
        yield (v*h-u)*factor, (u-v)*factor


def coords(R, J):
    """I,X,Y,Z coefficients of the Hermitian part of (R+iJ)/16."""
    return np.array([R[0, 0]+R[1, 1], R[0, 1]+R[1, 0],
                     J[1, 0]-J[0, 1], R[0, 0]-R[1, 1]], dtype=object)*box(32).inv()


def moments():
    total = np.zeros((3, 4, 4), dtype=object)
    for sig in (1, -1):
        for r, t in [(1, -1), (0, 1), (0, -1)]:
            for (a, b), (g, j) in product(modes(sig, r), modes(sig, t)):
                R = a.T@g + b.T@j
                J = a.T@j - b.T@g
                x = coords(R, J)
                total[int(r == 0)] += np.outer(x, x)*(sig*half*half)
                if r == 0:
                    y = coords(J, -R)
                    total[2] += np.outer(y, y)*(sig*half*half)
    return np.vectorize(Box.rounded, otypes=[object])(total)


def physical(h):
    """Rounded Pauli expansion. Terms with a single Y have rounded to 0."""
    out = np.zeros((4, 4), dtype=object)
    for i, j in product(range(4), repeat=2):
        if (i == 2) != (j == 2):
            assert h[i, j] == 0
        else:
            out += np.kron(P[i], P[j])*(h[i, j] if i != 2 else -h[i, j])
    return out


def positive(A):
    """Strict positivity by exact rational Schur elimination."""
    assert np.array_equal(A, A.T)
    while len(A):
        a = A[0, 0]
        assert isinstance(a, F) and a > 0
        A = A[1:, 1:] - np.outer(A[1:, 0], A[0, 1:])*(1/a)


C, M, N = moments()
err = F(16, SCALE)
upper_sep = 16*F(".01484145")-7*err
upper_all = 16*F(".01902243")-7*err
for sign, (u, v) in product((1, -1), ((4, 0), (3, 4), (3, -4))):
    A = sign*(u*C+v*M)
    positive(np.eye(4, dtype=object)*upper_all-physical(A))
    lam = F(".1235247374") if (sign, u, v) == (-1, 3, 4) else F(".13")
    positive(np.eye(3, dtype=object)*lam+A[1:, 1:])
    positive(np.diag([upper_sep-lam, lam, lam, lam])-A)
print("All six decision bounds passed for both classes.")
print("Sign read upper bounds    product 0.51484145   unrestricted spin 0.51902243")


def witness(vec, classic, coherent):
    q = np.array(vec, dtype=object)
    c, m, n = [F(q@physical(H)@q, q@q) for H in (C, M, N)]
    assert c < -err and m < -err and -4*m+c > 5*err
    assert (-3*c-4*m-7*err)/16 > F(classic)-F(1, 2)
    root = F(isqrt(int(SCALE**2*(c*c+4*(m-n)**2))), SCALE)
    assert (3*abs(c)+root+2*abs(m+n)-12*err)/16 > F(coherent)-F(1, 2)
    print("Verified lower bounds     sign", classic, "  real joint read", coherent)
    print("Rounded c,m,n   ", *(f"{float(a):.10f}" for a in (c, m, n)))


prod = np.kron([125, -129], [125, -129]).tolist()
ent = [-47, 10000, 10000, -799]
witness(prod, ".51484143", ".51566737")
witness(ent, ".51902242", ".51961526")


def direct(sig, length):
    """Physical step on route x position x spin x display a x display b."""
    eye, flip, z = (np.array(p, dtype=float) for p in (I, X, Z))

    def kron(a, b, c, d):
        return np.kron(np.kron(a, b), np.kron(c, d))

    v = np.array([2, 1, 1, 1, 1])/np.sqrt(8)
    chi = kron(eye, flip, eye, eye)
    S = np.zeros((80, 80))
    blocks = (chi, -kron(flip, flip, flip, eye), -kron(flip, flip, eye, flip),
              -chi, (-2*chi+np.sqrt(5)*kron(np.diag([1, sig]), z, eye, eye))/3)
    for i, a in enumerate(blocks):
        S[16*i:16*(i+1), 16*i:16*(i+1)] = a
    R = np.kron(2*np.outer(v, v)-np.eye(5), np.eye(16))
    W = (np.eye(80)-1j*R)@(np.eye(80)+1j*S)/2
    launch = np.zeros((16, 2))
    launch[0, 0] = launch[4, 1] = 1
    state = np.kron(v[:, None], launch)
    effect = np.empty((length, 4, 2, 2), dtype=complex)
    for i in range(length):
        H = state.reshape(20, 4, 2)
        effect[i] = np.einsum("iaj,iak->ajk", H.conj(), H)
        state = W@state
    assert np.max(abs(effect.sum(axis=1)-eye)) < 1e-9
    # + for different internal parities or opposite orientations of two even pairs.
    accept = np.array([[0, 1, 1, 1], [1, 0, 0, 1], [1, 0, 0, 1], [1, 1, 1, 0]])
    return np.einsum("ab,taij,tbkl->ikjl", accept, effect, effect,
                     optimize=True).reshape(4, 4)/length


length = 50000
gap = direct(1, length)-direct(-1, length)
print("Independent finite check, hidden tick 0..49999 inclusive (diagnostic only)")
for vec, target in [(prod, .51484144), (ent, .51902242)]:
    q = np.asarray(vec, dtype=float)
    success = .5+(q@gap@q).real/(2*(q@q))
    print(f"Actual sign rule accuracy {success:.8f}")
    assert abs(success-target) < .0005
