"""R275. A hidden rotation and two ways to bound its effect.

Work at fixed complex dimension d. G = H + K, H traceless Hermitian,
K skew Hermitian. Write B = exp(tG), X = B B*, Z = tr X, rho = X/Z,
Y = log(X)/2. A star on a scalar denotes the normal model K = 0.
Norms in this argument are Hilbert-Schmidt unless labelled otherwise.

Two differential facts give a bound independent of the size of K.
First, X' = 2 B H B*. Thus Y' = Dlog_X(B H B*) is H passed through
a positive, unital, trace-preserving map. Indeed Dlog_X(A) integrates
(X+uI)^(-1) A (X+uI)^(-1) over u > 0. Both identities follow by
integrating on eigenvalues and using B* X^(-1) B = I. In eigenbases
of input and output this map gives doubly stochastic weights. Hence
||Y'|| <= ||H||. The average map to Y(t)/t has the same properties.
Second, tr(Y Y') = tr(Y H) follows by using X' = G X + X G* in an
eigenbasis of X, where only diagonal terms enter the trace.

Put q(t) = Y(t)/t - H and E(t) = t ||H||^2 - ||Y(t)||^2/t.
The second fact gives E' = ||q||^2 and E(0) = 0. Since Y' - H = q+tq',
integration by parts gives
    integral_0^t s^2 ||q'||^2 ds
    = integral_0^t ||Y' - H||^2 ds - t ||q(t)||^2 <= E(t).
Integrate the derivative of s ||q(s)||^2 and use Cauchy-Schwarz.
Then t E' <= 3 E. In particular E is increasing and E/t^3 decreasing
in the weak sense. Write D(t) = t E(t). The squared error ||Y-tH||^2
is at most 3 D(t), and D(t) <= D(T) max(t/T,(t/T)^4) for all t,T>0.

The expansion Y = tH + t^2 [K,H]/2 + O(t^3) yields
lim E(t)/t^3 = ||[K,H]||^2/12. Thus ||Y-tH|| <= t^2 ||[K,H]||/2.
This constant is sharp. For the scalar tr(H rho) the normal third
derivative at zero minus the actual one equals 2 ||[K,H]||^2/d.
The independent jet calculation below uses raw matrix derivatives.

For P a rank r subprojector of the lowest H eigenspace with eigenvalue h,
p = tr(P rho(T)) is at least r exp(2Th)/Z by norm growth under G*.
Apply convexity of exp(2x)-2 exp(2Th)x^2 on x >= Th to the average
map above. This gives Z_star - Z >= 2 exp(2Th) D(T). Therefore
    D(T) <= r (1 - p_star/p)/(2 p_star).
A single equality certifies every time and forces [K,H] = 0.

For normalized exponentials of 2Y and 2tH, trace distance v is at
most tanh(||Y-tH||/sqrt(2)). Indeed the symmetric relative entropy
is at most 2 v times the spectral width of Y-tH. Projecting on the
positive part of the state difference bounds it below by the binary
value, at least 4 v atanh(v). The spectral width is at most sqrt(2)
times the Hilbert-Schmidt norm. The estimates concern finite matrices
and calibrated observations. No experimental data are used.
"""

from math import comb, sqrt, tanh

import numpy as np
from scipy.linalg import expm


def adj(a):
    return a.conj().T


def hs(a):
    return np.linalg.norm(a, "fro")


def tr(a):
    return np.trace(a).real


def jets(h, k):
    """Derivatives from X' = G X + X G*, then the product rule for Z rho."""
    g = h + k
    d = len(h)
    x = [np.eye(d)]
    rho = [np.eye(d) / d]
    for order in range(1, 4):
        x.append(g @ x[-1] + x[-1] @ adj(g))
        omitted = sum(comb(order, j) * tr(x[j]) * rho[order - j]
                      for j in range(1, order + 1))
        rho.append((x[order] - omitted) / d)
    return rho


def cubic(h, k):
    d = len(h)
    ref, actual = jets(h, 0 * k), jets(h, k)
    np.testing.assert_allclose(actual[1], 2 * h / d, atol=1e-11)
    purity2 = 2 * tr(actual[1] @ actual[1] + actual[0] @ actual[2])
    np.testing.assert_allclose(purity2, 8 * hs(h)**2 / d**2, atol=1e-10)
    delta = tr(h @ (ref[3] - actual[3]))
    np.testing.assert_allclose(delta, 2 * hs(k @ h - h @ k)**2 / d,
                               rtol=5e-9, atol=2e-10)
    return max(0., delta)


def sample(h, k, t):
    """Compute X, Y, D and trace distance from direct exponentials."""
    b = expm(t * (h + k))
    x = b @ adj(b)
    z = tr(x)
    eigen, u = np.linalg.eigh(x)
    assert eigen[0] > 0
    y = (u * (np.log(eigen) / 2)) @ adj(u)
    ref = expm(2 * t * h)
    zstar = tr(ref)
    rho, normal = x / z, ref / zstar
    v = sum(abs(np.linalg.eigvalsh(rho - normal))) / 2
    err = hs(y - t * h)
    deficit = t**2 * hs(h)**2 - hs(y)**2
    lowest = np.linalg.eigvalsh(h)[0]
    assert zstar - z + 2e-9 >= 2 * np.exp(2 * t * lowest) * deficit
    assert err**2 <= 3 * deficit + 2e-9
    assert v <= tanh(err / sqrt(2)) + 2e-10
    return rho, normal, err, deficit, v


def witness(h, k, p, T):
    rho, normal, _, deficit, _ = sample(h, k, T)
    r = tr(p)
    assert hs(h @ p - np.linalg.eigvalsh(h)[0] * p) < 1e-10
    prob, target = tr(rho @ p), tr(normal @ p)
    bound = r * (1 - target / prob) / (2 * target)
    assert target <= prob + 2e-10 and deficit <= bound + 2e-9
    return prob, target, max(0., bound)


def verify(h, k, p, T):
    delta = cubic(h, k)
    prob, target, bound = witness(h, k, p, T)
    last = None
    for factor in (.05, .25, .7, 1., 1.25, 2.):
        t = T * factor
        _, _, err, deficit, v = sample(h, k, t)
        est1 = t**2 * sqrt(len(h) * delta / 8)
        est2 = sqrt(3 * bound * max(factor, factor**4))
        assert err <= min(est1, est2) + 2e-8
        if last is not None:
            prev, s = last
            assert deficit / t >= prev / s - 2e-9
            assert deficit <= prev * (t / s)**4 + 2e-8
        last = deficit, t
        if factor == 1.:
            at_T = v, tanh(est1 / sqrt(2)), tanh(est2 / sqrt(2))
    return (target, prob, delta, *at_T)


def main():
    h = np.diag([1., -1., 0.])
    j = np.array([[0., 1., 0.], [-1., 0., 0.], [0., 0., 0.]])
    low = np.diag([0., 1., 0.])
    rho, normal, *_ = sample(h, j, 1.)
    np.testing.assert_allclose(rho[0, 0], 5 / 7, atol=1e-14)
    np.testing.assert_allclose(normal[0, 0], np.exp(2) / (1 + 2 * np.cosh(2)))
    print("All initial slopes agree. First-coordinate probabilities at t=1")
    print("normal %.9f   nilpotent %.9f" % (normal[0, 0], rho[0, 0]))
    print("Sharp small-time constants with a nonzero commutator")
    print("t          log error / cubic bound    log error^2 / (3D)")
    for t in (.5, .1, .02, .005):
        _, _, err, deficit, _ = sample(h, j, t)
        a, b = err / (t**2 * hs(j @ h - h @ j) / 2), err**2 / (3 * deficit)
        print("%5.3f          %.9f               %.9f" % (t, a, b))
    assert min(a, b) > .9999

    print("One rank-one test at T=.45. Distances and upper bounds at T")
    print("case        p_normal  p_actual   cubic_deficit   distance   cubic    finite")
    two = np.diag([-2., 1., 1.])
    p = np.diag([1., 0., 0.])
    rate = len(two) * tr(p @ jets(two, j)[1]) / 2
    assert abs(hs(two)**2 - len(two) * rate**2 / (len(two) - 1)) < 1e-12
    for tag, H, K, P in [
            ("commuting", two, np.roll(j, (1, 1), (0, 1)), p),
            ("split", two, .3 * j, p),
            ("nilpotent", h, j, low),
            ("weak", h, .01 * j, low),
            ("fast", h, 1j * np.diag([100., -100., 0.]) + 10 * j, low),
            ("faster", h, 1j * np.diag([1000., -1000., 0.]) + sqrt(1000) * j, low)]:
        result = verify(H, K, P, .45)
        print("%-10s  %.6f  %.6f  %13.6f   %.6f  %.6f  %.6f" % (tag, *result))

    rng = np.random.default_rng(275)
    runs = 0
    for d in (3, 4, 6):
        def matrix():
            return rng.normal(size=(d, d)) + 1j * rng.normal(size=(d, d))

        for r in range(1, min(d, 4)):
            u, _ = np.linalg.qr(matrix())
            vals = np.sort(rng.uniform(-.6, .6, d))
            vals[:r] = -.75
            H = (u * (vals - vals.mean())) @ adj(u)
            P = u[:, :r] @ adj(u[:, :r])
            for scale in (.001, .1, 1., 20., 500.):
                raw = matrix()
                K = (raw - adj(raw)) * scale / hs(raw - adj(raw))
                verify(H, K, P, .7)
                runs += 1
    print("%d complex cases at six times each, including after calibration." % runs)
    print("Equal-rank splits require probabilities directly. Their clock scores are constant.")


if __name__ == "__main__":
    main()
