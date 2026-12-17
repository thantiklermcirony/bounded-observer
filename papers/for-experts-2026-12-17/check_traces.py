"""Numerical check of the conventions and identities in traces.pdf, Sections 2 to 4. Needs numpy. Runs in a few seconds.

None of this is needed for the proofs. It tests that the formulas, as printed, say what the text says.
"""
from itertools import permutations, product

import numpy as np

rng = np.random.default_rng(17)


def gauss(*shape):
    return rng.normal(size=shape) + 1j * rng.normal(size=shape)


def sign(s):
    return round(np.linalg.det(np.eye(len(s))[list(s)]))


def cycles(s):
    """Each cycle t, s(t), s(s(t)), ... read from its largest element."""
    seen, out = set(), []
    for t in reversed(range(len(s))):
        if t not in seen:
            c, u = [], t
            while u not in seen:
                seen.add(u); c.append(u); u = s[u]
            out.append(c)
    return out


def copies(phi, a, s):
    """phi_k(a, s): the product over the cycles of s."""
    v = 1
    for c in cycles(s):
        w = a[c[0]]
        for t in c[1:]:
            w = w @ a[t]
        v = v * phi(w)
    return v


def times(x, y):
    (a, s), (b, t) = x, y
    return [a[i] @ b[s[i]] for i in range(len(s))], tuple(t[s[i]] for i in range(len(s)))


def star(x):
    a, s = x
    inv = tuple(np.argsort(s))
    return [a[inv[i]].conj().T for i in range(len(s))], inv


def alt(phi, a):
    """A_k(a): the signed sum."""
    k = len(a)
    return sum(sign(s) * copies(phi, a, s) for s in permutations(range(k))) if k else 1


def lowest(phi, xs):
    gram = np.array([[copies(phi, *times(star(x), y)) for y in xs] for x in xs])
    return np.linalg.eigvalsh((gram + gram.conj().T) / 2)[0], np.abs(gram - gram.conj().T).max()


def big(a, s):
    """The operator T(a, s) on the k-fold tensor power."""
    n, k = len(a[0]), len(s)
    T = np.zeros((n ** k, n ** k), complex)
    for i, f in enumerate(product(range(n), repeat=k)):
        for j, g in enumerate(product(range(n), repeat=k)):
            T[i, j] = np.prod([a[t][f[t], g[s[t]]] for t in range(k)])
    return T


def some(n, k):
    return [gauss(n, n) for _ in range(k)], tuple(rng.permutation(k))


n = 2
tr = np.trace
x, y = some(n, 3), some(n, 3)
print("1. T(x)T(y) = T(xy):          ", np.abs(big(*x) @ big(*y) - big(*times(x, y))).max() < 1e-9)
print("   T(x)* = T(x*):             ", np.abs(big(*x).conj().T - big(*star(x))).max() < 1e-12)
print("   Tr T(x) = phi_k(x):        ", abs(tr(big(*x)) - copies(tr, *x)) < 1e-9)

rho = gauss(n, n)
odd = lambda a: tr(rho @ a)  # not a trace: the recursion must hold all the same
a = [gauss(n, n) for _ in range(3)]
z = gauss(n, n)
left = alt(odd, [z] + a)
right = odd(z) * alt(odd, a) - sum(alt(odd, a[:j] + [a[j] @ z] + a[j + 1:]) for j in range(3))
print("2. recursion, for a non-trace:", abs(left - right) < 1e-9 * max(1, abs(left)))

s = 2.6
print("3. sum sgn s^cycles:          ", all(abs(sum(sign(p) * s ** len(cycles(p)) for p in permutations(range(k))) - np.prod([s - i for i in range(k)])) < 1e-9 for k in range(1, 6)))
print("   A_3 = 0 for 2 x 2 matrices:", abs(alt(tr, a)) < 1e-9)

a, b = gauss(n, n), gauss(n, n)
chi = a @ a - tr(a) * a + (tr(a) ** 2 - tr(a @ a)) / 2 * np.eye(n)
print("4. A_3(a, a, b) = 2 phi(chi(a) b):", abs(alt(tr, [a, a, b]) - 2 * tr(chi @ b)) < 1e-9)

low, skew = lowest(tr, [some(n, 3) for _ in range(40)])
print("5. trace, three copies: lowest eigenvalue %.1e" % low)


def small(t, k):
    """S = {1}, phi(1) = t: lowest eigenvalue of the matrix t^cycles on S_k."""
    P = list(permutations(range(k)))
    inv = {p: tuple(np.argsort(p)) for p in P}
    return np.linalg.eigvalsh(np.array([[float(t) ** len(cycles(tuple(q[i] for i in inv[p]))) for q in P] for p in P]))[0]


print("6. S = {1}. k copies are positive exactly for t in {0, ..., k-1} or t >= k-1:",
      all((small(t, k) > -1e-9) == (t >= k - 1 or t == int(t)) for k in range(1, 6) for t in np.arange(0, 6, 0.25)))

rho = np.diag([0.7, 0.3])
e12 = np.array([[0, 1], [0, 0]], complex)
one = np.eye(2, dtype=complex)
state = lambda a: tr(rho @ a)
low, _ = lowest(state, [([one, one], (0, 1)), ([one, one], (1, 0)), ([e12, e12.T], (0, 1)), ([e12, e12.T], (1, 0)), ([e12.T, e12], (0, 1)), ([e12.T, e12], (1, 0))])
print("7. a state with rho = diag(0.7, 0.3), one copy positive, two copies: lowest eigenvalue %.3f" % low)
