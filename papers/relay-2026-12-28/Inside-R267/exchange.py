"""Local exchange of two species with one particle of each throughout.

Run with python -B exchange.py. Requires only NumPy.
"""

from math import cos, pi, sin, sqrt
import numpy as np


def adj(x):
    return x.conj().swapaxes(-1, -2)


def size2(x):
    return float(np.vdot(x, x).real)


def near(x, y, tol=2e-12):
    if abs(x-y) > tol:
        raise AssertionError((x, y, tol))


def free(k, c):
    s = sqrt(1-c*c)
    coin = np.array([[c, s], [s, -c]])
    shift = np.exp(1j * k[:, None] * np.array([1, -1]))
    return shift[:, :, None] * coin


def pulse(g, angle):
    vals, vecs = np.linalg.eigh(g)
    return (vecs * np.exp(1j*angle*vals)[:, None, :]) @ adj(vecs)


def packet(step, site):
    # Initial columns are both directions at one lattice site. The forward
    # transform uses +ikx, so the inverse on the finite ring uses fft.
    c = np.fft.fft(step, axis=0) / len(step)
    return np.roll(c, site, axis=0)


def trial(base, kicks, addresses, also_idle=False):
    # Order AB and BA. Each arm first undoes the appropriate free steps.
    # Keep both output directions of each particle and the unnormalized
    # coincidence probability. There is no postselection on success.
    active = [packet((k @ u) @ adj(u), 0) for k, u in zip(kicks, base)]
    out = []
    for site in addresses:
        arms = []
        for i, j in ((0, 1), (1, 0)):
            u = base[j]
            idle = (kicks[j] @ u) if also_idle else u
            ref = packet(idle @ adj(u), site)[:, :, 0]
            # Axes are live site, live direction, input direction,
            # reference site, reference direction. Each arm has weight 1/2.
            arm = np.einsum('abi,cd->abicd', active[i], ref) / sqrt(2)
            near(size2(arm), 1)
            arms.append(arm)
        # The exchange analyser acts only at the scheduled meeting.
        same = [arm[site, :, :, site, :] for arm in arms]
        dark = (same[0] - same[1]) / sqrt(2)
        bright = (same[0] + same[1]) / sqrt(2)
        near(size2(dark) + size2(bright), sum(size2(s) for s in same))
        out.append(size2(dark)/2)  # uniform input directions
    return np.array(out)


def address_average(x):
    return (x[0] + 2*x[1:].sum())/(2*len(x)-1)


def sample(base, g, angle, m):
    return sum(address_average(trial(base, [pulse(h, a) for h in g],
                                     range(m+1))) for a in (angle, -angle))/2


def link(k, offset=1, phase=0):
    g = np.zeros((len(k), 2, 2), complex)
    g[:, 0, 1] = np.exp(1j*(k*offset + phase))
    g[:, 1, 0] = g[:, 0, 1].conj()
    return g


def examples():
    k = 2*pi*np.arange(17)/17
    base = free(k, .6), free(k, .8)
    h = link(k)
    angle = pi/6
    shifted = h + np.eye(2)
    kicks = [pulse(g, angle) for g in (h, shifted)]
    same = sample(base, (h, h), angle, 1)
    different = sample(base, (h, shifted), angle, 1)
    both = address_average(trial(base, kicks, (0, 1), also_idle=True))
    near(same, 0)
    near(different, sin(angle/2)**2/3)
    near(both, 0)
    # Imaginary off-diagonal component in the rotating frame is invisible
    # to every unperturbed eigenphase derivative in this walk family.
    w = link(k, phase=pi/2)
    for c in (.3, .6, .8):
        _, vecs = np.linalg.eig(free(k, c))
        near(np.abs(np.diagonal(adj(vecs) @ w @ vecs, axis1=1, axis2=2)).max(), 0)
    hidden = sample(base, (h, h+w), angle, 1)
    expected = (1 - cos(angle)*cos(sqrt(2)*angle)
                - sin(angle)*sin(sqrt(2)*angle)/sqrt(2))/6
    near(hidden, expected)
    print(f'Common generator, unequal coins      {same:.12f}')
    print(f'Added scalar, one lane probed        {different:.12f}')
    print(f'Added scalar, both lanes probed      {both:.12f}')
    print(f'Matched band rates, different kicks  {hidden:.12f}')


def random_g(k, m, rng):
    coeff = (rng.normal(size=(m+1, 2, 2))
             + 1j*rng.normal(size=(m+1, 2, 2)))
    x = np.einsum('kj,jbc->kbc',
                  np.exp(1j*k[:, None]*np.arange(m+1)), coeff)
    x = x + adj(x)
    return x / np.abs(np.linalg.eigvalsh(x)).max()


def stress():
    rng = np.random.default_rng(62973)
    count = 0
    missed = 0
    worst = 0.
    for m in range(6):
        n = 2*m + 9
        k = 2*pi*np.arange(n)/n
        base = free(k, .62), free(k, .81)
        q = 2*m+1
        # For each possible missing radius, construct exact rivals.
        for j in range(m+1):
            h = link(k, j) if j else np.broadcast_to(np.eye(2), (n, 2, 2))
            kicks = [pulse(h, .57), pulse(h, -.57)]
            p = trial(base, kicks, range(m+1))
            near(np.delete(p, j).sum(), 0)
            near(address_average(p), sin(.57)**2/q)
            missed += 1
        for _ in range(12):
            g = random_g(k, m, rng), random_g(k, m, rng)
            energy = size2(g[0]-g[1])/(2*n)
            ang = rng.uniform(.05, 1.55)
            prob = sample(base, g, ang, m)
            vdiff = pulse(g[0], ang)-pulse(g[1], ang)
            coeff = np.fft.fft(vdiff, axis=0)/n
            proj = coeff[np.arange(-m, m+1)]
            near(4*q*prob, size2(proj)/2)
            ratio = 4*q*prob/ang**2/energy
            if not cos(ang)**2 - 1e-11 <= ratio <= 1+1e-11:
                raise AssertionError((m, ratio))
            eps = .0001
            small = sample(base, g, eps, m)
            err = abs(4*q*small/eps**2 - energy)
            near(err, 0., 2e-8)
            worst = max(worst, err)
            count += 1
    print(f'Random finite-ring comparisons       {count}')
    print(f'Missing-address counterexamples      {missed}')
    print(f'Max absolute error at 0.0001         {worst:.3g}')


if __name__ == '__main__':
    examples()
    stress()
