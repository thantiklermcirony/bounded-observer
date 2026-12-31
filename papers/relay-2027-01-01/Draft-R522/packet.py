"""Checks for Packets.md. Run python -B packet.py using Python 3.11 and NumPy.

The integer recursion uses spin branching. The independent small matrix test
instead builds J^2, averages physical rotations and permutations, traces out
qubits and replaces qubits in every possible location.
"""
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations, permutations, product
from math import comb
import numpy as np

RNG = np.random.default_rng(522)
I = np.eye(2, dtype=complex)
PAULIS = [np.array([[0, 1], [1, 0]], complex),
          np.array([[0, -1j], [1j, 0]]),
          np.diag([1., -1.]).astype(complex)]


def close(x, y):
    np.testing.assert_allclose(x, y, atol=2.e-10, rtol=2.e-10)


def labels(n):
    return range(n//2+1)


def mult(n, k):
    return comb(n, k) - (comb(n, k-1) if k else 0)


@lru_cache(None)
def paths(q, z, n, k):
    if z not in labels(q) or k not in labels(n):
        return 0
    if q == n:
        return int(z == k)
    return paths(q, z, n-1, k-1) + paths(q, z, n-1, k)


def weights(n, loss, bad, k):
    m, q = n-loss, n-loss-bad
    ans = []
    for u in labels(m):
        total = F(0)
        for z in labels(q):
            trace = F(mult(q, z)*paths(q, z, n, k), mult(n, k))
            append = F((m-2*u+1)*paths(q, z, m, u), (q-2*z+1)*(2**bad))
            total += trace*append
        ans.append(total)
    assert sum(ans) == 1 and min(ans) >= 0
    return ans


def exact_tests():
    count = 0
    for n in range(15):
        for loss in range(n+1):
            m = n-loss
            for bad in range(m+1):
                step = 1+loss+2*bad
                supports = []
                for k in labels(n):
                    w = weights(n, loss, bad, k)
                    found = sum(1 << u for u, prob in enumerate(w) if prob)
                    expected = sum(1 << u for u in labels(m) if k-loss-bad <= u <= k+bad)
                    assert found == expected != 0
                    supports.append(found)
                best = 0
                for use in product((False, True), repeat=len(supports)):
                    mask = 0
                    for flag, supp in zip(use, supports):
                        if flag:
                            if mask & supp:
                                break
                            mask |= supp
                    else:
                        best = max(best, sum(use))
                assert best == 1+(n//2)//step
                count += 1
    print(f"Exact rational supports and exhaustive packings through n=14   {count} cases")
    for n, loss, bad in [(0, 0, 0), (1, 1, 0), (3, 0, 0), (6, 0, 1),
                          (6, 1, 1), (8, 1, 1), (12, 2, 1)]:
        step = 1+loss+2*bad
        rows = [weights(n, loss, bad, k) for k in labels(n)]
        overlap = min(sum(min(x, y) for x, y in zip(rows[i], rows[j]))
                      for i in labels(n) for j in labels(n) if abs(i-j) < step)
        print(f"n={n:2d}  erased={loss}  corrupted={bad}  messages={1+(n//2)//step}"
              f"  excess-code error lower bound={overlap/2}")


def tensor(items):
    result = np.array(1., dtype=complex)
    for x in items:
        result = np.kron(result, x)
    return result


def dagger(x):
    return x.conj().T


def state(psi):
    psi = np.asarray(psi)
    return np.outer(psi, psi.conj()) / np.vdot(psi, psi)


def random_vec(dim):
    return RNG.normal(size=dim)+1j*RNG.normal(size=dim)


@lru_cache(None)
def projectors(n):
    eye = np.eye(2**n)
    spin2 = np.zeros_like(eye, dtype=complex)
    for s in PAULIS:
        axis = sum((tensor(s if a == b else I for a in range(n))
                    for b in range(n)), np.zeros_like(eye))/2
        spin2 += axis@axis
    eig, vectors = np.linalg.eigh(spin2)
    result = []
    for k in labels(n):
        spin = n/2-k
        v = vectors[:, abs(eig-spin*(spin+1)) < 1.e-8]
        assert v.shape[1] == mult(n, k)*(n-2*k+1)
        result.append(v@dagger(v))
    close(sum(result), eye)
    return result


def average_rotations(rho, n):
    # The two Euler z averages kill unequal Hamming weights. Remaining
    # y-rotation products have even sine and cosine powers and are polynomials
    # of degree at most n in cos(beta), integrated by Gauss-Legendre.
    w = np.array([i.bit_count() for i in range(2**n)])
    mask = w[:, None] == w[None, :]
    out = np.zeros_like(rho)
    grid, weights_y = np.polynomial.legendre.leggauss(n//2+1)
    for x, weight in zip(grid, weights_y):
        c, s = np.sqrt((1+x)/2), np.sqrt((1-x)/2)
        rot = tensor([np.array([[c, -s], [s, c]])]*n)
        out += weight/2*(rot@(rho*mask)@dagger(rot))
    return out*mask


@lru_cache(None)
def reorder(order):
    n = len(order)
    return np.arange(2**n).reshape((2,)*n).transpose(order).ravel()


def average_order(rho, n):
    out = np.zeros_like(rho)
    count = 0
    for perm in permutations(range(n)):
        ix = reorder(perm)
        out += rho[np.ix_(ix, ix)]
        count += 1
    return out/count


def erase_replace(rho, n, loss, bad):
    m, q = n-loss, n-loss-bad
    reduced = np.trace(rho.reshape(2**q, 2**(n-q), 2**q, 2**(n-q)), axis1=1, axis2=3)
    base = np.kron(reduced, np.eye(2**bad)/2**bad)
    out = np.zeros_like(base)
    for keep in combinations(range(m), q):
        first, last = iter(range(q)), iter(range(q, m))
        ix = reorder(tuple(next(first) if i in keep else next(last) for i in range(m)))
        out += base[np.ix_(ix, ix)]
    return out/comb(m, q)


def central(projs, w):
    return sum(float(p)*proj/np.trace(proj) for proj, p in zip(projs, w))


def physical_tests():
    cnt = 0
    for n in range(1, 7):
        projs = projectors(n)
        pure = state(random_vec(2**n))
        twirl = average_order(average_rotations(pure, n), n)
        close(twirl, central(projs, [np.trace(p@pure).real for p in projs]))
        for k, proj in enumerate(projs):
            singlet = np.array([0., 1., -1., 0.])/np.sqrt(2)
            code = tensor([singlet]*k+[np.array([1., 0.])]*(n-2*k))
            close(proj@code, code)
            averaged = average_order(average_rotations(state(code), n), n)
            close(averaged, proj/np.trace(proj))
            psi = proj@random_vec(2**n)
            psi /= np.linalg.norm(psi)
            for loss in range(n+1):
                m = n-loss
                for bad in range(m+1):
                    q = m-bad
                    out = erase_replace(averaged, n, loss, bad)
                    w = weights(n, loss, bad, k)
                    close(out, central(projectors(m), w))
                    # Independent stress test. Mix all erased and damaged
                    # qubits jointly by a random unitary before discarding.
                    unit = np.linalg.qr(random_vec(4**(n-q)).reshape(2**(n-q), -1))[0]
                    amp = (psi.reshape(2**q, -1)@unit.T).reshape(2**m, 2**loss)
                    noisy = amp@dagger(amp)
                    for u, pr in enumerate(projectors(m)):
                        if w[u] == 0:
                            close(np.trace(pr@noisy), 0.)
                    cnt += 1
    print(f"Dense spin matrices, both twirls, joint error support through n=6   {cnt} cases")
    # At n=2, rotations alone fix a singlet while a product state has
    # symmetric weight at least one half. An independent Z flips the singlet.
    singlet = np.array([0., 1., -1., 0.])/np.sqrt(2)
    triplet = np.kron(I, PAULIS[-1])@singlet
    close(projectors(2)[0]@triplet, triplet)
    close(np.trace(projectors(2)[0]@state([0., 1., 0., 0.])), .5)
    # With order retained the first-pair spin splits the two n=3 copies.
    n3 = projectors(3)
    a = np.kron(projectors(2)[1], I)
    b = n3[1]-a
    close(a@b, 0.)
    close(np.trace(a), 2.)
    close(np.trace(b), 2.)
    close(average_order(a/2, 3), average_order(b/2, 3))
    print("Independent local rotations and retained-order controls passed")


if __name__ == "__main__":
    exact_tests()
    physical_tests()
