"""R522. Checks for nested cube roots. Angles in turns, NumPy only.

Each row consists of the fine gate's eigenphases. The coarse gate cubes
all entries. A wrap includes a hit at half a turn, to cover either tie rule.
Grids and floating-point checks supplement the proof of the strict bound.
"""
from itertools import combinations_with_replacement, islice, product
from math import comb
import numpy as np


EPS = 2.e-11
RNG = np.random.default_rng(52271)


def cutoff(d):
    return 1 - 2*(d-1)/(d*(d+1))


def principal(x):
    return (x + .5) % 1 - .5


def score(x):
    d = x.shape[-1]
    z = np.exp((2j*np.pi)*x).sum(axis=-1)
    return (d + abs(z)**2)/(d*(d+1))


def check(x):
    d = x.shape[1]
    i, j = np.triu_indices(d, 1)
    y = abs(principal(x[:, i] - x[:, j]))
    a = y.max(axis=1)
    u, v = score(x), score(3*x)
    den = d*(d+1)
    threshold = cutoff(d)
    # Cross-check the trace score against every pair difference.
    for m, s in ((1, u), (3, v)):
        pair_score = 1 - 2*(1-np.cos(2*np.pi*m*y)).sum(axis=1)/den
        assert np.max(abs(pair_score-s)) < EPS
    wrapped = a >= 1/6 - 1e-13
    high = (u > threshold+EPS) & (v > threshold+EPS)
    assert not np.any(wrapped & high)
    # For an exact tie with a wrap, the sharp configuration (up to a
    # common phase) has one outlier a quarter turn from all the others.
    tie = wrapped & (np.minimum(u, v) >= threshold-EPS)
    if tie.any():
        distances = np.sort(y[tie], axis=1)
        assert np.all(distances[:, :-(d-1)] < EPS)
        assert np.all(abs(distances[:, -(d-1):]-.25) < EPS)
    # Verify the two inequalities underlying the threshold separately.
    # Below a quarter turn all points lie on the short arc. Once its
    # endpoints wrap, their cubed cosines with each interior point sum
    # to at most 1 + cos(6*pi*a). Above a quarter turn use
    # (3*cos(t)+cos(3*t))/4 = cos(t)**3 on all original differences.
    left = wrapped & (a < .25)
    assert np.all(v[left] <= threshold +
                  2*(d-1)*np.cos(6*np.pi*a[left])/den + EPS)
    right = a >= .25
    assert np.all((3*u[right]+v[right])/4 <= threshold +
                  2*np.cos(2*np.pi*a[right])**3/den + EPS)
    return a, np.minimum(u, v), wrapped, high


def grid(d, q):
    # Fix one eigenphase at 0. Sorting the others removes repetitions.
    words = combinations_with_replacement(range(q), d-1)
    total = wraps = 0
    best = -1.
    while rows := list(islice(words, 8192)):
        x = np.zeros((len(rows), d))
        x[:, 1:] = np.array(rows)/q
        _, low, wrapped, _ = check(x)
        best = max(best, np.max(low[wrapped], initial=-1))
        wraps += int(wrapped.sum())
        total += len(rows)
    assert total == comb(q+d-2, d-1)
    assert abs(best-cutoff(d)) < EPS
    print(f"{d:2}  {q:3}  {total:7}  {wraps:7}   {best:.9f}    {cutoff(d):.9f}")


def scan_four():
    # Fix one diameter pair at 0 and a degrees. Check both remaining
    # eigenphases on the full circle, keeping exactly that diameter.
    i, j = np.triu_indices(360)
    d0 = np.maximum(np.minimum(i, 360-i), np.minimum(j, 360-j))
    d0 = np.maximum(d0, np.minimum(j-i, 360+i-j))
    print("d=4, one-degree diameter scan, best lower of the two scores")
    out = []
    z = np.exp(2j*np.pi*np.arange(360)/360)
    u0 = 1+z[i]+z[j]
    u1 = 1+z[i]**3+z[j]**3
    for a in range(60, 181):
        di = abs(i-a)
        dj = abs(j-a)
        ok = ((d0 <= a) & (np.minimum(di, 360-di) <= a)
              & (np.minimum(dj, 360-dj) <= a))
        best = (4+np.minimum(abs(u0[ok]+z[a])**2, abs(u1[ok]+z[a]**3)**2).max())/20
        assert best <= cutoff(4)+EPS
        assert (abs(best-cutoff(4)) < EPS) == (a == 90)
        if a in (60, 75, 89, 90, 91, 120, 150, 180):
            out.append(f"{a:3d} deg {best:.7f}")
    print("   ".join(out[:4]))
    print("   ".join(out[4:]))


def stress():
    total = both = wraps = 0
    for d in (2, 3, 4, 6, 10, 17):
        shape = (2000, d)
        cloud = RNG.normal(0., .01, shape)
        edge = RNG.normal(0., 1.e-5, shape)
        edge[:, 0] += .25
        for x in (RNG.random(shape), cloud, edge, cloud+RNG.integers(-1, 2, shape)/3):
            x += RNG.random((len(x), 1))
            _, _, wrapped, high = check(x)
            total += len(x)
            both += int(high.sum())
            wraps += int(wrapped.sum())
        # Explicit sharp boundary and the two sides of it.
        x = np.zeros((3, d))
        x[:, 0] = .25 + np.array([-1.e-6, 0, 1.e-6])
        assert abs(score(x[1])-cutoff(d)) < EPS
        assert abs(score(3*x[1])-cutoff(d)) < EPS
        assert score(x[0]) > cutoff(d) > score(3*x[0])
        assert score(3*x[2]) > cutoff(d) > score(x[2])
    print(f"Seeded trials {total}, both strictly high {both}, wraps {wraps}, overlap 0")


def design(u):
    # The 4 basis rays have weight 1/20 each, the 64 flat rays 1/80.
    basis = np.sum(abs(np.diag(u))**2)/20
    rays = np.array([(1, *z) for z in product((1, 1j, -1, -1j), repeat=3)])/2
    scores = abs(np.einsum("bi,ij,bj->b", rays.conj(), u, rays))**2
    return basis + np.sum(scores)/80


def matrices(tower, q):
    # A generic eigenbasis and independent scalar phases at each depth.
    u = np.array([(q*np.exp(2j*np.pi*x)) @ q.conj().T for x in tower])
    u *= np.exp(2j*np.pi*RNG.random((len(tower), 1, 1)))
    coarse = u[1:] @ u[1:] @ u[1:]
    z = np.trace(coarse @ u[:-1].conj().transpose(0, 2, 1), axis1=1, axis2=2)
    assert np.max(abs(coarse - (z/len(q))[:, None, None]*u[:-1])) < EPS
    if len(q) == 4:
        assert np.max(abs([design(g) for g in u]-score(tower))) < EPS
    return u


def tails(x):
    # Two continuations from any initial gate. Arbitrary eigenbasis
    # supported. The second continuation approaches alternating turns.
    j = np.arange(37)
    p = (3.**(-j))[:, None]
    b = np.zeros_like(x)
    b[0] = 1
    return p*x, ((-1.)**j)[:, None]*b/4 + p*(x-b/4)


def towers():
    for d in (2, 3, 4, 9, 16):
        q = np.linalg.qr(RNG.normal(size=(d, d)) + 1j*RNG.normal(size=(d, d)))[0]
        for x in (np.zeros(d), RNG.uniform(-.5, .5, d)):
            continuous, sharp = tails(x)
            assert np.max(abs(sharp[0] - x)) < EPS
            matrices(continuous, q)
            matrices(sharp, q)
            assert abs(score(sharp[-1])-cutoff(d)) < EPS
            assert abs(score(continuous[-1])-1) < EPS
            assert abs(abs(principal(sharp[-1, 0]-sharp[-1, 1]))-.25) < EPS
        # A prefix with arbitrary winding choices has two extensions.
        prefix = [x]
        for _ in range(6):
            prefix.append((prefix[-1]+RNG.integers(-1, 2, d))/3)
        prefix = np.array(prefix)
        _, bad = tails(prefix[-1])
        # Eigenvalues H/(2 pi) = 3^6 times the final prefix phases.
        lift = prefix[-1]*3**6
        good = lift/(3.**np.arange(43))[:, None]
        bad = np.vstack((prefix[:-1], bad))
        assert np.max(abs(principal(good[:7]-bad[:7]))) < EPS
        u, v = matrices(good, q), matrices(bad, q)
        uv = u[:7] @ v[:7].conj().transpose(0, 2, 1)
        assert np.max(abs(uv-uv[:, :1, :1]*np.eye(d))) < EPS
        assert abs(score(good[-1])-1) < EPS
        assert abs(score(bad[-1])-cutoff(d)) < EPS
        if d == 4:
            print("Identical d=4 projective gates at depths 0..6, different continuations")
            print("depth    continuous    alternating")
            for j in (0, 6, 7, 8, 12, 42):
                print(f"{j:5}    {score(good[j]):.9f}   {score(bad[j]):.9f}")
    print("PASS nested projective matrices, boundary towers and 68-ray score check")


if __name__ == "__main__":
    print("Anchored phase multisets on a q-point grid, equality counted as wrap")
    print(" d    q     rows    wraps   best wrapped   threshold")
    for d0, q0 in ((2, 120), (3, 96), (4, 60), (5, 36), (6, 24), (7, 24), (9, 12)):
        grid(d0, q0)
    print("Every wrapped grid tie had one quarter-turn outlier.")
    scan_four()
    stress()
    towers()
