"""Check the low-temperature constructions on exact finite-size preparations."""
from math import sqrt
import numpy as np
from screen import weights, recovery


def create(n, levels, p, stationary):
    j, w = weights(n, p)
    d = len(levels)
    choices = [(a, b) for a in range(d) for b in range(d)
               if (levels[a]-levels[b] == 1 if stationary else (a, b) != (0, 0))][:n]
    m = len(choices)
    u = np.zeros((len(w), d, d+len(w)), complex)
    if m == 0:
        u[0, 0, 0] = 1
    elif stationary:
        for i, (a, b) in enumerate(choices):
            u[1 << i, b, a] = 1
        for a in range(d):
            u[0, a, a] = sqrt(sum(h == a for h, _ in choices)/m)
    else:
        for x, (a, b) in zip([0]+[1 << i for i in range(m)], [(0, 0)]+choices):
            for i in range(d):
                u[x, (i+a) % d, i] = np.exp(2j*np.pi*b*i/d)/sqrt(d)
    for x in range(1, len(w)):
        if not np.any(u[x]):
            u[x, 0, d+x] = 1
    rows = u.reshape(len(w), -1)
    assert np.max(abs(rows @ rows.conj().T - np.eye(len(w)))) < 1e-12
    amp = (np.sqrt(w[:, None, None])*u).reshape(len(w)*d, -1)
    f = recovery(amp @ amp.conj().T, n, d, p, levels if stationary else None)
    assert abs(f-.5-sqrt(m*w[0]*w[1])) < 2e-11
    return m, f


if __name__ == "__main__":
    count = 0
    for levels in ([0], [0, 1], [0, 2], [0, 3], [0, 1, 2], [0, 0, 1, 1, 2], [0, 1, 1, 2]):
        for n in (1, 2, 3, 4, 5, 6):
            for p in (.00001, .1, .5):
                for case in (True, False):
                    create(n, levels, p, case)
                    count += 1
    print(count, "purifications passed, including middle levels and unequal multiplicities.")
    for case in (True, False):
        m, f = create(4, [0, 1], .00001, case)
        print(f"n=4, D=2, p=1e-5, stationary={case}, m={m}, achieved F={f:.9f}")
    print("Synthetic preparations only. The bounds are analytic.")
