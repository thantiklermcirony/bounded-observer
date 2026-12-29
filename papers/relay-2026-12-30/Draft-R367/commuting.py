"""Finite matrix checks for Commuting.md. Run with Python and NumPy."""
from itertools import product, combinations
from functools import reduce, lru_cache
from math import sqrt, sin, cos
import numpy as np

rng = np.random.default_rng(367)
X = np.array([[0, 1], [1, 0]], complex)
Y = np.array([[0, -1j], [1j, 0]], complex)
Z = np.diag([1., -1.])
I = np.eye(2)
tol = 1e-8


def check(ok):
    if not ok:
        raise AssertionError("matrix check failed")


def same(a, b):
    check(np.linalg.norm(a-b) < tol)


def at(n, j, op):
    return reduce(np.kron, [op if i == j else I for i in range(n)])


def axes(n):
    return tuple([[at(n, i, a) for i in range(n)] for a in (X, Y, Z)])


def adj(a):
    return a.conj().T


def norm(a):
    return np.linalg.norm(a, 2)


def normalize(a):
    check(norm(a) > tol)
    return a/norm(a)


def phase_equal(a, b):
    same(a, b*(np.vdot(b, a)/np.vdot(b, b)))
    check(abs(norm(a)-norm(b)) < tol)


def comm(a, b):
    return a@b-b@a


def cz(zj, zk):
    eye = np.eye(len(zj))
    return eye-.5*(eye-zj)@(eye-zk)


def recover(m):
    # One unmarked spectator. The full basis is scrambled before reconstruction.
    n = m+1
    d = 2**n
    eye = np.eye(d)
    xx, yy, zz = axes(n)
    weights = [8, 10, 11, 12][:m]
    raw = rng.normal(size=(d, d)) + 1j*rng.normal(size=(d, d))
    v, _ = np.linalg.qr(raw)

    def scramble(a):
        return v @ a @ adj(v)

    def delta(a):
        return 1j*comm(h, a)

    contact = scramble(sum(w*z for w, z in zip(weights, zz))+3*eye)
    # The seed term and a different single-flip term involving the spectator.
    seed = .6*xx[0]-.4*yy[0]
    raw_h = seed@zz[1] + yy[2]@xx[-1] + .34*zz[-1]
    for j in range(m-1):
        raw_h += xx[j]@xx[j+1]+.21*yy[j]@yy[j+1]+.38*xx[j]@yy[j+1]
    h = scramble(raw_h)

    w, basis = np.linalg.eigh(contact)
    # In this integer-weight fixture the centered eigenvalues are integers.
    w -= (w[0]+w[-1])/2
    check(max(abs(w-w.round())) < tol)
    w = w.round().astype(int)
    D = {int((max(w)-x)//2) for x in w}
    pos = D-{0}
    atoms = sorted(x for x in pos if all(x-y not in pos for y in pos))
    check(sum(atoms) == max(w) and len(D) == 2**len(atoms))
    check(atoms == weights)
    signs = list(product([-1, 1], repeat=m))
    lut = {sum(a*s for a, s in zip(atoms, ss)): ss for ss in signs}
    zs = [(basis*np.array([lut[x][j] for x in w]))@adj(basis) for j in range(m)]
    for j, z in enumerate(zs):
        same(z, scramble(zz[j]))

    def proj(j, s):
        return (eye+s*zs[j])/2

    @lru_cache(None)
    def flip(*sites):
        out = np.zeros((d, d), complex)
        for tt in product([0, 1], repeat=m):
            z = reduce(np.matmul, [zs[j] for j in range(m) if tt[j]], eye)
            out += (-1)**sum(tt[j] for j in sites)*z@delta(z)
        return -1j*out/2**m

    @lru_cache(None)
    def pair(j, k, s, t):
        check(j < k)
        if j+1 == k:
            op = proj(j, s)@proj(k, t)@flip(j, k)@proj(j, -s)@proj(k, -t)
        else:
            a = pair(j, k-1, s, 1)
            b = pair(k-1, k, -1, t)
            op = a@b+b@a
        return normalize(op)

    def double(j, k):
        u = sum(pair(j, k, s, t) for s, t in product([-1, 1], repeat=2))
        same(u@adj(u), eye)
        return u

    def difference(i, j, k):
        u = double(j, k)
        return .5*(flip(i)-u@flip(i)@adj(u))

    if m == 4:
        recovered = .5*(difference(0, 1, 2)+difference(0, 1, 3)-difference(0, 2, 3))@zs[1]
        same(recovered, scramble(seed))
        j = 0
        ladder = normalize(proj(j, 1)@recovered@proj(j, -1))
        print("Four marked sites: genuine one-site seed isolated with spectator.")
    else:
        # Phase calibration from a different site, where the bare field is zero.
        odd = difference(0, 1, 2)
        j = 2
        rest = flip(j)-difference(j, 0, 1)
        diag = {ss: reduce(np.matmul, [proj(i, s) for i, s in enumerate(ss)]) for ss in signs}
        moves = [odd]+[double(k, l) for k, l in combinations(range(m), 2)]
        units = {(s, s): p for s, p in diag.items()}
        for s in signs:
            for t in signs:
                for op in moves:
                    block = diag[s]@op@diag[t]
                    if norm(block) > tol:
                        units[s, t] = normalize(block)
        for k in signs:
            for s in signs:
                for t in signs:
                    if (s, t) not in units and (s, k) in units and (k, t) in units:
                        units[s, t] = units[s, k]@units[k, t]
        check(len(units) == 4**m)
        for key in units:
            units[key] *= np.exp(2j*np.pi*rng.random())
        src = [s for s in signs if s[j] == -1]
        blocks, transitions = [], []
        for s in src:
            target = tuple(-a if i == j else a for i, a in enumerate(s))
            u = units[target, s]
            transport = units[src[0], s]
            blocks.append(transport@adj(u)@rest@proj(j, -1)@adj(transport))
            transitions.append(u)
        ref = blocks[0]
        check(norm(ref) > tol)
        ladder = sum(u*(np.vdot(ref, block)/np.vdot(ref, ref))
                     for u, block in zip(transitions, blocks))
        print("Three marked sites: random matrix-unit phases aligned via spectator coupling.")

    phase_equal(ladder, scramble((xx[j]+1j*yy[j])/2))
    for k in range(m):
        if k == j:
            continue
        link = pair(j, k, -1, 1) if j < k else pair(k, j, 1, -1)
        other = ladder@link+link@ladder
        phase_equal(other, scramble((xx[k]+1j*yy[k])/2))
    print(f"All {m} reconstructed ladders match physical sites up to phase. Atoms {atoms}.")


print(f"Commuting contact checks. Seed 367, matrix tolerance {tol:g}.")
recover(4)
recover(3)
x, y, z = axes(2)
u = cz(z[0], z[1])
a = z[0]+sqrt(2)*z[1]
h = x[0]+x[1]
same(u@a@adj(u), a)
same(u@h@adj(u), x[0]@z[1]+z[0]@x[1])
b = 1j*comm(h, a)
c = comm(a, comm(a, b))
same((8*b-c)/4, 2*y[0])
same((c-4*b)/4, 2*sqrt(2)*y[1])
print("Two-site ambiguity checked, including separation of both local Y terms.")
x, y, z = axes(3)
theta = .37
p = z[0]@z[1]@z[2]
u = cos(theta)*np.eye(8)+1j*sin(theta)*p
same(u@x[0]@z[1]@adj(u), cos(2*theta)*x[0]@z[1]-sin(2*theta)*y[0]@z[2])
same(u@x[0]@x[2]@adj(u), x[0]@x[2])
print("Three-site parity ambiguity checked.")
x, y, z = axes(5)
u = reduce(np.matmul, [cz(z[j], z[-1]) for j in range(4)])
for j in range(4):
    same(u@x[j]@adj(u), x[j]@z[-1])
    same(u@z[j]@adj(u), z[j])
for j, k in combinations(range(4), 2):
    same(u@x[j]@y[k]@adj(u), x[j]@y[k])
print("Additional spectator ambiguity checked. All tests passed.")
