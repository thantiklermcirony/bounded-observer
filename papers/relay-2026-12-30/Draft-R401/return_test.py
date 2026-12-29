"""R401. Finite return witness. Synthetic tests only, no experiment."""
from math import pi
from fractions import Fraction
import numpy as np
from scipy.stats import binom
from inspection import near, unit

h = (5/8)**2
A = h/(1-(1-h/2)**4)
rng = np.random.default_rng(40103)


def joint_mean(amp, energy):
    energy = np.array(energy).ravel()
    amp = np.array(amp).ravel()
    gap = energy[:, None]-energy[None, :]
    kernel = np.sinc(gap/(2*pi))*np.exp(-.5j*gap)
    return (amp @ kernel @ amp.conj()).real


def trial(k):
    actual, snapped = [np.array([0.])], [np.array([0.])]
    c = [np.array([1.])]
    r = []
    for j in range(2):
        d = 2+(k+j) % 6
        u = unit(d)
        weights = abs(u[0])**2
        c.append(u[1]*u[0].conj())
        e = rng.integers(-7, 9, d)*2*pi+rng.normal(0, 10.**(k % 7-4), d)
        z = weights@np.exp(1j*e)
        r.append(abs(z)**2)
        phase = np.angle(z)
        copy = phase+np.rint((e-phase)/(2*pi))*2*pi
        delta = e-copy
        dev = 2*(1-weights@np.sinc(delta/pi))
        assert dev <= 1-abs(z)+2e-12
        actual.append(e)
        snapped.append(copy)
    amp = np.outer(c[1], c[2])
    p = joint_mean(amp, np.add.outer(actual[1], actual[2]))
    p0 = joint_mean(amp, np.add.outer(snapped[1], snapped[2]))
    back = np.prod(r)
    x = 2-sum(np.sqrt(r))
    assert p0 <= .375+1e-10 and (p-p0)**2 <= x+1e-10
    assert max(0, p-.375)**2 <= A*(1-back)+1e-10
    return p, back


if __name__ == "__main__":
    batch = np.array([trial(k) for k in range(600)])
    for _ in range(40):
        p, r = rng.dirichlet(np.ones(len(batch)))@batch
        assert max(0, p-.375)**2 <= A*(1-r)+1e-10
    print("600 exact-integral branch tests and 40 mixtures passed.")
    for end in [pi, 2*pi/3]:
        amp = np.outer([.5, -.5], [.5, -.5])
        p = joint_mean(amp, np.array([[2., 0.], [0., -2.]])*end)
        r = np.cos(end)**4
        print(f"Independent swap: p={p:.7f} r={r:.7f}")
        assert max(0, p-.375)**2 <= A*(1-r)+1e-10
    near(r, 1/16)
    b = abs(np.exp(2j*pi*np.outer(np.arange(48)/48, np.arange(3))).mean(1))**2
    near(np.mean((1-b)**2), 46/81)
    print("Rank-two independent answers: 46/81 with perfect return.")
    alt = .47625
    print(f"A={A:.8f}  critical return for p={alt}: {1-(alt-.375)**2/A:.8f}")
    n, cut, missed = 4000, 1850, 12

    def low_tail(v, den, m):
        term = (den-v)**n
        total = term
        for i in range(m):
            t, rem = divmod(term*(n-i)*v, (i+1)*(den-v))
            assert rem == 0
            term = t
            total += term
        return Fraction(total, den**n)

    # Exact integer tests of the null limits at the two sides of r=0.994.
    cap = Fraction(25, 64)
    exact = cap/(1-(1-cap/2)**4)
    assert exact*Fraction(6, 1000) < (Fraction(439, 1000)-Fraction(3, 8))**2
    r_tail = low_tail(6, 1000, missed)
    p_tail = low_tail(561, 1000, n-cut)
    assert max(r_tail, p_tail) < Fraction(6, 1000)
    print(f"Decision: at least {cut}/{n} successes and at most {missed}/{n} missed returns.")
    print(f"Null tail bounds (rounded): {float(p_tail):.8f} and {float(r_tail):.8f}")
    for prob in (1., .998, .995):
        power = binom.sf(cut-1, n, alt)*binom.cdf(missed, n, 1-prob)
        print(f"If p={alt}, r={prob:.3f}: rejection probability {power:.8f}")
    print("Synthetic probabilities, no human or laboratory measurements.")
