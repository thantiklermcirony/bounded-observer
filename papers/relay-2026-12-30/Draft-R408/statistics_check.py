"""Sampling and Interval. Prospective decision code and checks, no collected data.

score returns two conservative limits. To certify, the upper norm must be
at most .049 AND the lower violation strictly positive. A channel and
calibration model are required. See the manuscripts before using the code.
"""
from math import exp, pi, sqrt, factorial, log
import numpy as np
from device import P, STATES, KNOTS, channel, close, score as exact_score

M, N, B = 16, 256, 91
THETA = (np.arange(M)+.5)*pi/M
T = pi/20
E = 4*(B*T/4)**M/factorial(M)
BETA = (pi/(2*N))**2*sum(k*k for k in range(1, M))
C = 11*sqrt(3)/3
NODES = KNOTS.mean()+(T/2)*np.cos(THETA)
GRID = np.arange(N+1)*pi/N
KANGLES = np.arccos(np.linspace(-1, 1, 4))
S_SHORT, S_LONG = 182000, 1000000


def weights(theta):
    k = np.arange(1, M)
    return (1+2*np.cos(np.outer(theta, k))@np.cos(np.outer(k, THETA)))/M


def target(times):
    # Shape (time, input X+,X-,Y+,Y-,Z+,Z-, readout X,Y,Z).
    return np.array([[[np.trace(o@channel(t, s)).real for o in P]
                      for s in STATES] for t in times])


def res(x):
    return x.mean(axis=1, keepdims=True)+1.5*(x-x[:, np.arange(6)^1])


def excess(x):
    y = x[:, :, 2]
    s = y[0].mean()
    w = sum(y[j+1, 2*j]-y[j+1, 2*j+1] for j in range(3))/6
    return w+(2*s-3)/sqrt(3)


def radii(whole, bias):
    assert 0 <= bias <= .0001
    if not whole:
        return (sqrt(22*14/(3*S_SHORT))+C*bias,
                sqrt(2*(7/18)*log(100)/S_SHORT)+(1+2/sqrt(3))*bias)
    R = sqrt(34*2*(14/3)/S_LONG)+C*sqrt(2*M)*bias
    r = sqrt(4*(7/18)*log(100)/S_LONG)+(1+2/sqrt(3))*(E+sqrt(2*M)*bias)
    return R, r


def limits(x, whole, bias):
    R, r = radii(whole, bias)
    desired = target(KNOTS)
    if not whole:
        return float(np.linalg.norm(res(x-desired), axis=2).max()+R), float(excess(x)-r)
    delta = x-target(NODES)
    k = desired+np.einsum('ij,jab->iab', weights(KANGLES), delta)
    vals = np.einsum('ij,jab->iab', weights(GRID), res(delta))
    upper = (np.linalg.norm(vals, axis=2).max()+R)/(1-BETA)+C*E
    return float(upper), float(excess(k)-r)


def score(positive_counts, whole=False, bias=.0001):
    # All cells must contain the specified equal number of independent trials.
    # Whole uses NODES in their printed order (latest first).
    x = np.asarray(positive_counts)
    size = S_LONG if whole else S_SHORT
    if x.shape != (M if whole else 4, 6, 3) or not np.issubdtype(x.dtype, np.integer):
        raise ValueError('Provide positive counts per time, signed input and Pauli output.')
    if x.min() < 0 or x.max() > size or not 0 <= bias <= .0001:
        raise ValueError('Counts or bias outside the specified design.')
    return limits(2*x.astype(float)/size-1., whole, bias)


def main():
    close(weights(THETA), np.eye(M))
    a = np.arange(M)
    w = weights(GRID)
    close(w@np.cos(np.outer(THETA, a)), np.cos(np.outer(GRID, a)), 5e-13)
    assert (w*w).sum(axis=1).max() <= 2
    assert np.abs(w).sum(axis=1).max() < sqrt(2*M)
    assert E < .000136 and BETA < .047
    print(f"Interval remainder={E:.10f}, grid correction={BETA:.10f}.")
    print("Nodes in increasing angle, latest time first:", ' '.join(f"{x:.10f}" for x in NODES))
    print("Use the exact NODES expression for the design, not rounded times.")
    true = excess(target(KNOTS))
    close(true, exact_score([lambda x, t=t: channel(t, x) for t in KNOTS])[2])
    assert true > .029
    for whole, x, z, reps in [(False, KNOTS, 22, S_SHORT), (True, NODES, 34, S_LONG)]:
        nr = 6*(N+1) if whole else 24
        risk = nr*exp(-(z-3-3*log(z/3))/2)+.01
        assert risk < (.022 if whole else .04568)
        R, r = radii(whole, .0001)
        worst = 2*R if not whole else 2*R/(1-BETA)+C*E
        assert worst < .049 and true > 2*r
        print(f"{len(x)*18*reps} launches, risk <= {risk:.8f}, R={R:.8f}, r={r:.8f}.")
        print(f"At target on joint confidence event: norm <= {worst:.8f}, excess >= {true-2*r:.8f}.")
        # Rounded ideal counts for a positive control, flat outputs for a negative control.
        data = np.rint((1+target(x))*reps/2).astype(int)
        upper, lower = score(data, whole)
        assert upper < .049 and lower > 0
        h, l = score(np.full_like(data, reps//2), whole)
        assert h > .049 and l < 0
        # Expansions of the exact squared coefficient sums.
        W = weights(KANGLES) if whole else np.eye(4)
        co = np.zeros((len(x), 6))
        co[:] = (2/sqrt(3))*W[0, :, None]/6
        for j in range(3):
            co[:, 2*j] += W[j+1]/6
            co[:, 2*j+1] -= W[j+1]/6
        assert (co**2).sum() <= (2 if whole else 1)*7/18+1e-12
        close(excess(data[:, :, :] if not whole else np.einsum('ij,jab->iab', W, data)),
              (data[:, :, 2]*co).sum()-sqrt(3), 1e-8)
    print("Both decision functions passed positive and negative synthetic controls.")


if __name__ == '__main__':
    main()
