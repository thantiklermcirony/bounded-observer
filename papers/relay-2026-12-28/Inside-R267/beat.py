"""Two angle branches at first contact. Direct sites versus limiting integrals."""

from math import acos, cos, pi, sin, sqrt

import numpy as np


def coin(a):
    s = sqrt(1-a*a)
    return np.array([[a, s], [s, -a]])


def flight(L, a, b, h, sign):
    # x1 = -L-t+2i, x2 = L-t+2j. Four rows in RR, RL, LR, LL order.
    T = 3*L
    mu = acos(a) + sign*h/(2*L)
    C = np.kron(coin(cos(mu)), coin(b))
    xi = np.kron(np.array([1., -1j])/sqrt(2), [0., 1.])
    state = xi[:, None, None]
    hits = []
    for t in range(1, T+1):
        z = np.einsum("ij,jxy->ixy", C, state)
        state = np.zeros((4, t+1, t+1), dtype=complex)
        for d, (p, q) in enumerate(((1, 1), (1, 0), (0, 1), (0, 0))):
            state[d, p:p+t, q:q+t] = z[d]
        if t >= L:
            j = np.arange(t-L+1)
            meet = state[:, j+L, j]
            assert not meet[[0, 2, 3]].any()
            site = -L-t+2*(j+L)
            assert np.array_equal(site, L-t+2*j)
            assert np.all((site+L-t) % 2 == 0)
            hits.append(meet[1])
            state[:, j+L, j] = 0.
    y = np.concatenate(hits)
    assert abs(np.sum(abs(y)**2) + np.sum(abs(state)**2) - 1) < 2e-12
    return y


def observed(L, a, b, h):
    minus, plus = (flight(L, a, b, h, sign) for sign in (-1, 1))
    p, q = abs(minus)**2, abs(plus)**2
    mass = (p.sum()+q.sum())/2
    coherence = np.vdot(minus, plus)/mass
    assert abs(coherence) <= 1+1e-13
    assert abs(np.sum(abs(minus+plus)**2)/(4*mass)-(1+coherence.real)/2) < 1e-12
    tv = (np.sum(abs(p-q)) + abs(p.sum()-q.sum()))/2
    return np.array([mass, coherence.real, coherence.imag, tv])


def limit(a, b, h, n):
    # Scalar velocity measure via decreasing u and increasing v.
    def angle(c, speed):
        return np.arccos(np.clip(speed*sqrt(1-c*c)/(c*np.sqrt(1-speed**2)), -1, 1))

    # Here 2/3 is larger than |a-b| and smaller than a+b.
    assert abs(a-b) < 2/3 < a+b
    x, w = np.polynomial.legendre.leggauss(n)
    x, w = (x+1)/2, w/2
    top = angle(a, 2/3-b)
    k = (top*(1-x*x))[:, None]
    u = a*np.cos(k)/np.sqrt(1-(a*np.sin(k))**2)
    cap = angle(b, 2/3-u)
    l = cap*x[None, :]
    v = -b*np.cos(l)/np.sqrt(1-(b*np.sin(l))**2)
    assert (u-v > 2/3).all()
    tau = 2/(u-v)
    kernel = 2*(u-v)/((1+u)*(1-v))
    weights = (2*top*x*w)[:, None]*cap*w[None, :]*kernel*(1-v)/pi**2
    D = np.sqrt(1-(u/a)**2)
    phase = h*tau*D
    mass = weights.sum()
    avg = lambda z: (weights*z).sum()/mass
    return np.array([mass, avg(np.cos(phase)), avg(-D*np.sin(phase)),
                     avg(np.cos(h*tau*np.sqrt(1-u*u))), avg(np.cos(h*tau))])


def checks():
    # Differentiate the actual eigenphases of both bands.
    def phase(mu, k, band):
        f = np.arcsin(np.cos(mu)*np.sin(k))
        return f if band == 1 else pi-f

    eps = 1e-5
    count = 0
    for a in (.4, .6, .8):
        mu = acos(a)
        for band in (-1, 1):
            for k in np.linspace(-pi, pi, 41):
                u = (phase(mu, k+eps, band)-phase(mu, k-eps, band))/(2*eps)
                d = (phase(mu+eps, k, band)-phase(mu-eps, k, band))/(2*eps)
                assert abs((u/a)**2 + d*d-1) < 2e-9
                assert abs(d + band*sin(mu)*sin(k)/sqrt(1-(a*sin(k))**2)) < 2e-9
                count += 1
    print(count, "signed dispersion checks across the two bands")


def main():
    checks()
    a, b = .6, .8
    pair = [cos(acos(a)+eps)**2 * (1-b*b) for eps in (-.05, .05)]
    assert pair[0] > pair[1]
    print("Finite split, L=1, RR launch, two first-hit rates", *(f"{p:.8f}" for p in pair))
    h = pi/2
    for a, b, sizes in ((.6, .8, (4, 8, 16, 32, 64, 96)), (.6, .6, (8, 24, 48))):
        answer = limit(a, b, h, 80)
        assert np.max(abs(limit(a, b, h, 48) - answer)) < 2e-10
        print(f"a={a} b={b} h=pi/2 deadline 3L")
        print("L    hit mass     Ramsey X      Ramsey Y       fine TV")
        for L in sizes:
            result = observed(L, a, b, h)
            print(f"{L:2d}", *(f"{v:12.8f}" for v in result))
        print("inf", *(f"{v:12.8f}" for v in answer[:3]))
        print("Predicted X for unit cone and spectator", *(f"{v:.8f}" for v in answer[3:]))
        assert np.max(abs(answer[:3]-result[:3])) < .04
    print("At u=0.48, v=-0.52, a=0.6. Limiting plus probabilities at this ray")
    for name, rate in (("angle", .6), ("unit cone", sqrt(1-.48**2)), ("spectator", 1.)):
        print(name, f"{(1+cos(pi*rate))/2:.8f}")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    main()
