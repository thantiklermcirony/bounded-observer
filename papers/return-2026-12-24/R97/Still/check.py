"""R97 stationary readout. Python standard library only. Synthetic model checks."""
from math import atan2, ceil, cos, isclose, log, sin, sqrt
from itertools import product
from random import Random

if not __debug__:
    raise RuntimeError('Run without -O')

CASES = {
    'real': ((1672, 1648, 1656), 1680),
    'complex': ((2172, 2064, 2148), 2208),
}
rng = Random(9716)


def close(x, y):
    assert isclose(x, y, rel_tol=1.e-8, abs_tol=2.e-10), (x, y)


def trials(xs, g, offset=2., detuning=1., alpha=.03, beta=.9):
    """Diagonalize with a real rotation, check both eigenvectors and bare launches."""
    readings, energies, mixed = [], [], []
    for x in xs:
        h = g*sqrt(x)
        angle = atan2(2*h, detuning)/2
        c, s = cos(angle), sin(angle)
        states = [(c, -s), (s, c)]
        poles = []
        for a, b in states:
            va, vb = h*b, h*a+detuning*b
            energy = a*va+b*vb
            close(va, energy*a)
            close(vb, energy*b)
            readings.append(alpha+beta*b*b)
            poles.append(offset+energy)
        energies.append(poles)
        # Measurement after dephasing each bare state in the eigenbasis.
        y = [alpha+beta*sum(v[i]**2*v[1]**2 for v in states) for i in (0, 1)]
        mixed.append(y[1]-y[0])
        close(mixed[-1], beta*detuning**2/(detuning**2+4*h*h))
    rho = [energies[0][0]/m for pair in energies[1:] for m in pair]
    return readings, rho, mixed


def widths(readings):
    y = sorted(readings)
    assert len(y) == 6 and 0 <= y[0] and y[-1] <= 1
    mu = (y[0]+y[-1])/2
    for i in range(3):
        close(y[i]+y[5-i], 2*mu)
    dg, da, db = [y[5-i]-y[i] for i in [2, 0, 1]]
    assert 0 < dg < db < da
    return mu, (dg, da, db)


def reconstruct(case, readings, rho):
    xs, xmax = case
    xg, xa, xb = xs
    mu, (dg, da, db) = widths(readings)
    d = (1/dg**2-1/da**2)/(xg-xa)
    c = 1/dg**2-d*xg
    assert d > 0 and c > 0
    close(1/db**2, c+d*xb)
    beta = 1/sqrt(c)
    assert beta <= 2*min(mu, 1-mu)+1.e-10
    alpha = mu-beta/2
    g = sqrt(d/c)/2
    h = sorted(1/r-1 for r in rho)
    assert len(h) == 4 and min(h) > 0
    C = sum(h)/4
    ea, eb = dg/da, dg/db
    for obs, pred in zip(h, [1-eb, 1-ea, 1+ea, 1+eb]):
        close(obs/C, pred)
    omega = sqrt(1+4*g*g*xg)
    mass = omega/(2*C)
    offset = mass+(omega-1)/2
    assert 2*offset+1 > sqrt(1+4*g*g*xmax)
    r = (xg-xa)/(xg-xb)
    close((1-ea*ea)/(1-eb*eb), r)
    close(h[1]*h[2]/(h[0]*h[3]), r)
    close(h[0]/h[3], (db-dg)/(db+dg))
    close(h[1]/h[2], (da-dg)/(da+dg))
    return alpha, beta, g, offset


def reject(case, y, rho, reason):
    try:
        reconstruct(case, y, rho)
    except AssertionError:
        print('rejected', reason)
        return
    raise AssertionError('unexpected consistency: '+reason)


def sweep():
    n = 0
    for name, case in CASES.items():
        xs = case[0]
        for det, scale, offset, sign in product([.7, 1., 4.], [.003, .01, .02, .08], [5., 20.], [-1, 1]):
            alpha, beta = (.03, .9) if sign == 1 else (.93, -.9)
            y, rho, mixed = trials(xs, scale*det, offset*det, det, alpha, beta)
            rng.shuffle(y)
            rng.shuffle(rho)
            est = reconstruct(case, y, rho)
            for a, b in zip(est, [.03, .9, scale, offset]):
                close(a, b)
            dg, da, db = widths(y)[1]
            close(mixed[0]/mixed[1], (dg/da)**2)
            close(mixed[0]/mixed[2], (dg/db)**2)
            r = (xs[0]-xs[1])/(xs[0]-xs[2])
            assert r < (da-dg)/(db-dg) < r*xs[2]/xs[1]
            n += 1
    print('PASS', n, 'unordered joint inversions, both detector orientations, dephased controls')


def show():
    for name, case in CASES.items():
        y, rho, _ = trials(case[0], .02)
        dg, da, db = widths(y)[1]
        r = (1-(dg/da)**2)/(1-(dg/db)**2)
        h = sorted(1/r-1 for r in rho)
        C = sum(h)/4
        score = da-3*db+2*dg
        print(name, 'D_G D_A D_B', *(f'{v:.10f}' for v in [dg, da, db]))
        print('R = %.9f, normalized h =' % r, *(f'{v/C:.10f}' for v in h))
        print('sign margin %.10f, sufficient trials per unordered setting %d' %
              (score, ceil(72*log(1200)/score**2)))


def controls():
    case = CASES['real']
    xs = case[0]
    y, rho, _ = trials(xs, .02)
    _, shifted, _ = trials(xs, .03)
    h = sorted(1/r-1 for r in shifted)
    close(h[0]+h[3], h[1]+h[2])
    close(h[1]*h[2]/(h[0]*h[3]), 1.5)
    reject(case, y, shifted, 'external coupling drift despite equal sums and matched R')
    reject(CASES['complex'], y, rho, 'wrong strength family')
    reject(case, *trials(xs, .02, detuning=0)[:2], 'zero detuning')
    reject(case, *trials(xs, .02, beta=0)[:2], 'zero gain')
    # All six numbers are in [0,1], but slope 1.2 would fail on a bare port.
    impossible, _, _ = trials(xs, .02, alpha=-.1, beta=1.2)
    assert min(impossible) > 0 and max(impossible) < 1
    reject(case, impossible, rho, 'impossible common detector endpoints')
    drift = list(y)
    drift[0] += .00005
    drift[1] -= .00005
    reject(case, drift, rho, 'sector-specific gain preserving midpoint')
    # Positive selected daughter, negative omitted lower state at xi_max.
    xg, xmax = xs[0], case[1]
    edge = lambda x: (sqrt(1+4*.02**2*x)-1)/2
    low_y, low_rho, _ = trials(xs, .02, offset=(edge(xg)+edge(xmax))/2)
    assert min(low_rho) > 0
    reject(case, low_y, low_rho, 'negative mass outside measured sectors')
    # A common binary effect with off-diagonal 0.02 and diagonal (0.03,0.93).
    assert .03*.93 > .02**2 and .97*.07 > .02**2
    coherent = []
    for i, x in enumerate(xs):
        angle = atan2(.04*sqrt(x), 1.)/2
        extra = 2*.02*sin(angle)*cos(angle)
        coherent.extend([y[2*i]-extra, y[2*i+1]+extra])
    reject(case, coherent, rho, 'coherent detector term')
    print('PASS stationary controls')


if __name__ == '__main__':
    sweep()
    show()
    controls()
