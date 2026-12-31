"""Synthetic checks for Small.md. Python 3.11 and NumPy."""
from collections import Counter
from itertools import combinations, product
import numpy as np

ZERO, TIP = (0, 0, 0), (1, 1, 1)
STEPS = tuple(product((0, 1), repeat=3))[1:]
PATCH = {ZERO: 1., (1, 1, 0): 1., (1, 0, 0): 2**(-.25),
         (0, 1, 0): 2**(-.25), TIP: 2**.25}


def close(x, y):
    assert np.max(np.abs(np.asarray(x) - y)) < 2e-12


def exhaustive(n):
    """Normalize one positive 111 pair to 000 and 111 by translation."""
    sites = [ZERO, TIP] + [x for x in product(range(n), repeat=3)
                           if x not in (ZERO, TIP)]
    labels = {tuple(sign*a % n for a in s): 1 << j
              for j, s in enumerate(STEPS) for sign in (-1, 1)}
    edge = [[labels.get(tuple((b-a) % n for a, b in zip(x, y)), 0)
             for y in sites] for x in sites]
    for j, s in enumerate(STEPS):
        assert edge[0][sites.index(s)] == 1 << j
    hist = Counter()
    for size in (4, 5):
        total = 0
        for rest in combinations(range(2, len(sites)), size-2):
            total += 1
            vertices = (0, 1, *rest)
            bits = 0
            for u, v in combinations(vertices, 2):
                bits |= edge[u][v]
            if bits != 127:
                continue
            assert size == 5
            # Check the four unique differences and at least one other
            # singleton directly on toroidal pairs, without using the lift.
            pairs = [(u, v, edge[u][v]) for u, v in combinations(vertices, 2)
                     if edge[u][v]]
            counts = Counter(code for _, _, code in pairs)
            degree = Counter(x for u, v, code in pairs if counts[code] == 1
                             for x in (u, v))
            assert max(degree.values()) == 4
            assert sum(counts.values()) <= 9 and max(counts.values()) <= 2
            hist[len(pairs)] += 1
        print(f"N={n} sites={size} anchored={total} covering={sum(hist.values())}")
    print("  covering supports by number of usable pairs", sorted(hist.items()))
    assert hist[9] > 0


def profile(uniform=False):
    x = np.array(list(PATCH))
    a = np.ones(len(x)) if uniform else np.array(list(PATCH.values()))
    a /= np.linalg.norm(a)
    h = [np.sum((a[:, None]*a[None, :])
                * np.all(x[None, :, :] - x[:, None, :] == s, axis=2))
         for s in (ZERO, *STEPS)]
    return x, a, np.array(h)


def check_gauges(n, shift, x, a, h):
    """Compute the full one-bond energy on the torus, independently of h."""
    theta = 2*np.pi*np.sqrt([2, 3, 5])
    lifts = x + shift
    y = np.array(list(product(range(n), repeat=3)))
    room = np.zeros((n, n, n), complex)
    indices = tuple((lifts % n).T)
    room[indices] = a*np.exp(-1j*((lifts//n)@theta))
    periodic = np.zeros_like(room)
    periodic[indices] = a*np.exp(-1j*(lifts@theta)/n)
    plain = np.abs(room)
    close(periodic.ravel(), room.ravel()*np.exp(-1j*(y@theta)/n))
    tests = 0
    for j, s in enumerate((ZERO, *STEPS)):
        near = tuple(((y+s) % n).T)
        base = np.linalg.norm(plain.ravel()-plain[near])**2
        for z in (ZERO, (1, -2, 3), (-1, 0, 0), (0, 4, -5)):
            v = np.array(s) + n*np.array(z)
            end = y + v
            res = tuple((end % n).T)
            twist = np.exp(1j*((end//n)@theta))
            E = np.linalg.norm(room.ravel()-twist*room[res])**2
            link = np.exp(1j*(v@theta)/n)
            Ep = np.linalg.norm(periodic.ravel()-link*periodic[res])**2
            close(Ep, E)
            close(E-base, 2*h[j]*(1-np.cos(z@theta)))
            tests += 1
    # Negative control. A fixed periodic profile ignores the launch phase.
    link = np.exp(1j*theta[0]/n)
    near = tuple(((y+(1, 0, 0)) % n).T)
    false = (np.linalg.norm(plain.ravel()-link*plain[near])**2
             - np.linalg.norm(plain.ravel()-plain[near])**2)
    assert false > 1e-4
    return tests, false


if __name__ == "__main__":
    for side in (4, 5):
        exhaustive(side)
    x, a, h = profile()
    close(h[0], 1.)
    close(min(2*h), np.sqrt(2)-1)
    close(min(2*profile(True)[2]), .4)
    print("2h by positive step", " ".join(
        f"{''.join(map(str, s))}={2*c:.8f}" for s, c in zip(STEPS, h[1:])))
    print("minimum coefficient, cube / uniform five / weighted five")
    print(f"0.25000000  0.40000000  {min(2*h):.8f}")
    rows = [check_gauges(n, shift, x, a, h)
            for n in (4, 5, 8) for shift in (ZERO, (n-1, -1, 2*n-1))]
    print("direct bond energies in both gauges", sum(k for k, _ in rows))
    print(f"false short-link contrast if periodic phases omitted, N=4 {rows[0][1]:.8f}")
