"""R309. Reversible finite exchange, two-tick test and a clock check.

Run with Python, assertions enabled, and NumPy. All spin matrices use the
order of the three questions in R300. Numerical checks illustrate the proof.
"""
from itertools import product
from math import cos, pi, sin, sqrt
import numpy as np


I = np.eye(2)
X = np.array([[0, 1], [1, 0]])
Z = np.diag([1, -1])
Y = 1j * X @ Z
D = np.eye(4)
A = tuple(np.kron(*pair) for pair in ((Z, Y), (Z, X), (Y, I)))
G = np.kron(X, I)
O = 1j * A[0] @ A[1] @ A[2]
B = O @ A[2]
T = (D - 1j*np.kron(X, X)) @ (D - 1j*np.kron(I, Z)) / 2
J = -np.kron(Z, I)
signs = (-1, 1)
theta, beta = pi/3, pi/5


def check(x, y):
    assert np.max(np.abs(np.asarray(x) - np.asarray(y))) < 5e-11


def adj(u):
    return u.conj().T


def size(u):
    return np.vdot(u, u).real / 4


def rot(c, t):
    return cos(t)*D - 1j*sin(t)*c


def P(i, s):
    return (D + s*A[i]) / 2


gap, split = rot(G, theta), rot(B, theta)
hidden = gap @ rot(O, beta)
mirror = G @ adj(gap)


def writer():
    rho = (D + sum(A)/sqrt(3))/4
    words = list(product(signs, repeat=3))
    ops = []
    for word in words:
        v = D
        for s in word:
            v = (T if s == 1 else J @ T) @ v
        ops.append(v)
        target = (D + sum(s*a for s, a in zip(word, A))/sqrt(3))/4
        check(v @ rho @ adj(v), target)
        for i, s in enumerate(word):
            check(np.trace(P(i, s) @ target), (1+1/sqrt(3))/2)
    gram = [[np.trace(u @ rho @ adj(v)) for v in ops] for u in ops]
    check(gram, np.eye(8))
    print("Eight history overlaps give identity. All 24 scores %.9f." %
          ((1+1/sqrt(3))/2))


def flight(i, start, v):
    """Full 5^3 grid. Four input columns. Spread and refocus transverse axes."""
    a = np.zeros((5, 5, 5, 4, 4), complex)
    a[tuple((start*np.eye(3, dtype=int)[i]) % 5)] = D
    axes = tuple(k for k in range(3) if k != i)
    a = np.fft.ifftn(a, axes=axes, norm="ortho")
    for k in (2, 1, 0):
        a = sum(np.roll(P(k, s) @ a, s, axis=k) for s in signs)
    a = v @ np.fft.fftn(a, axes=axes, norm="ortho")
    expected = np.zeros_like(a)
    for s in signs:
        expected[tuple(((start+s)*np.eye(3, dtype=int)[i]) % 5)] = v @ P(i,s)
    check(a, expected)
    return a[0, 0, 0]


def exchanges():
    for i in range(3):
        label = G @ B if i < 2 else B
        check(label @ label, D)
        check(label @ A[i], A[i] @ label)
        for v in (gap, split, hidden):
            flight(i, 0, v)
            for s in signs:
                back = flight(i, s, v)
                if v is not hidden:
                    check(v @ label, label @ v)
                    for b in signs:
                        code = P(i, -s) @ ((D + b*label)/2)
                        check(code @ code, code)
                        check(np.trace(code), 1)
                        check(adj(back @ code) @ (back @ code), code)
                        check(label @ back @ code, b * back @ code)
                if v is not split:
                    # The same local operation for both possible free laws.
                    for op in (D, O):
                        k = back @ G @ op @ adj(gap) @ v @ P(i, s)
                        check(k, gap @ G @ op @ P(i, s))
    for i,s in product(range(3),signs):
        eig, vec = np.linalg.eigh(P(i,s))
        basis = vec[:,eig > .5]
        arrivals = np.hstack([v @ basis for v in (gap, split)])
        assert np.linalg.matrix_rank(arrivals) == (3 if i < 2 else 4)
        if i < 2:
            continue
        # A smaller memory by using different code lines automatically.
        label = np.kron(I,X)
        for b in signs:
            code = P(2,-s) @ (D + b*label)/2
            u = np.linalg.eigh(code)[1][:,-1:]
            v = adj(split) @ u
            check(label @ gap @ u, b * gap @ u)
            check(label @ split @ v, b * split @ v)
            emitted = np.hstack([np.kron(u,I), np.kron(v, adj(basis) @ split @ basis)])
            check(adj(emitted) @ emitted, adj(arrivals) @ arrivals)
            check((np.kron(P(2,-s),I) @ emitted), emitted)
    print("Full 125-site flights. Both replies exact. Minimum storage dimensions 3, 3, 2.")
    print("Both coherent mirrors give the same conditional return matrices.")


def defects(v):
    c = np.trace(v)/4
    gamma = abs(c)**2
    echoes = []
    anti = v.copy()
    for i, a in enumerate(A):
        k = sum(v @ P(i, -s) @ v @ P(i, s) for s in signs)
        echoes.append(size(k))
        check(1 - gamma - echoes[-1], size((v + a @ v @ a)/2 - c*D))
        anti = (anti - a @ anti @ a)/2
    dist = size(v - c*D - anti)
    assert dist <= 3*(1 - gamma) - sum(echoes) + 1e-12
    check(anti, G*np.trace(G @ v)/4 + G @ O*np.trace(adj(G @ O) @ v)/4)
    return np.array([gamma] + echoes)


def test():
    for name, v, row in (
        ("gap", gap, [0.25, 0.75, 0.75, 0.75]),
        ("split", split, [0.25, 0.75, 0.75, 0]),
        ("hidden", hidden, [0.25*cos(beta)**2, 0.75, 0.75, 0.75]),
    ):
        out = defects(v)
        check(out, row)
        print(name, "Bell and three free returns", " ".join("%.9f" % x for x in out))
    rng = np.random.default_rng(309)
    for _ in range(100):
        v, _ = np.linalg.qr(rng.normal(size=(4, 4)) + 1j*rng.normal(size=(4, 4)))
        defects(v)
        p = rng.normal(size=3)
        a = sum(x*m for x, m in zip(p,A))
        r = np.linalg.norm(p)
        mg = theta*G
        q = sorted(s*sqrt(theta**2 + (r+t*beta)**2) for s,t in product(signs,repeat=2))
        check(np.linalg.eigvalsh(mg + beta*O + a), q)
    print("100 unitary bounds and 100 limiting spectra checked.")


def clock():
    # Reduced illustration after writing, single occupied axis, coherent
    # schedule with three branches. The proof also permits a local compilation.
    f = np.exp(2j*pi*np.outer(np.arange(3), np.arange(3))/3)/sqrt(3)
    embed = np.zeros((60,4), complex)
    embed[:4] = D
    for v in (gap, hidden):
        walk = np.zeros((60,60), complex)
        for i in range(3):
            a = slice(i*20, (i+1)*20)
            walk[a,a] = sum(np.kron(np.roll(np.eye(5),s,axis=0), v @ P(i,s))
                            for s in signs)
        steps = [np.kron(f,np.eye(20)), walk, np.kron(np.eye(15),mirror), walk]
        lower = np.zeros((300,300),complex)
        for n, u in enumerate(steps):
            lower[60*(n+1):60*(n+2), 60*n:60*(n+1)] = sqrt((n+1)*(4-n))*u/2
        vals, vec = np.linalg.eigh(lower+adj(lower))
        check(vals, np.repeat(np.arange(-2,3),60))
        end = (vec[-60:] * np.exp(-1j*pi*vals)) @ adj(vec[:60]) @ embed
        for i in range(3):
            part = end[i*20:(i+1)*20]
            check(adj(part) @ part, D/3)
            check(part[:4], gap @ G / sqrt(3))
    print("Two clock spectra agree. Each schedule effect compresses to I/3.")


if __name__ == "__main__":
    writer()
    exchanges()
    test()
    clock()
