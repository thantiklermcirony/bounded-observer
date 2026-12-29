"""R401. Multiple readers. Synthetic bounds and two identical tick operators."""
from math import exp, expm1, log, pi
import numpy as np
from scipy.linalg import expm
from scipy.optimize import brentq, minimize_scalar
from inspection import cost, near, unit


def fixed(b, q, p):
    """The fixed-blank problem in nats. All test probabilities are interior."""
    if p <= q/(q+b)+1e-13:
        return -log(b)
    def params(z):
        y = 1+expm1(-z)/z
        x = q*(1-y)/y
        r = x/(x+(b-x)*exp(-z))
        return x, y, r
    def error(z):
        x, y, r = params(z)
        return y*r-p
    lo = brentq(lambda z: params(z)[1]-p, 1e-7, 200.)
    z = brentq(error, lo, 400., xtol=1e-13)
    x, y, r = params(z)
    near(y*r, p)
    assert 0 < x < b+1e-10
    lam = z/y
    dual = lam*p-log(b-x+x*exp(z))
    if 0 < r < 1 and x < b:
        near(dual, r*log(r/x)+(1-r)*log((1-r)/(b-x)))
    u = np.r_[np.linspace(0., 1.-1e-9, 70), y]
    assert np.min((1+expm1(z)*(1-y)/y*u/(1-u))/np.exp(lam*u)) >= 1-1e-9
    return dual


def scan(d, m, ell, p):
    # Boundary = full active blank, at larger blank fractions use the tangent.
    fmin = 1/(1+m*(p/(ell*(1-p)))**(1/d))
    def candidate(f):
        return fixed(f**d, ell*((1-f)/m)**d, p)
    trial = -d*log(fmin)
    grid = np.linspace(fmin, 1-1e-6, 121)
    vals = np.array([candidate(f) for f in grid])
    best = trial
    for j in range(1, len(grid)-1):
        if vals[j-1] > vals[j] < vals[j+1]:
            best = min(best, minimize_scalar(candidate, bounds=(grid[j-1], grid[j+1]),
                                             method="bounded", options={"xatol": 1e-12}).fun)
    if d == 1:
        near(best, cost(m/ell, p))
    return best/log(2), trial/log(2)


def layouts():
    for m, ell in [(2, 1), (3, 3), (4, 1), (6, 2), (8, 1)]:
        for p in (.03, .25, .5, .88):
            scan(1, m, ell, p)
    print("20 optimizations with one reader matched the convex envelope.")
    print("Two letters, intact source. Bits for a candidate and the uniform optimum")
    for d in [1, 2, 3, 4]:
        for p in [.05, .25, .5, .9]:
            best, uniform = scan(d, 2, 1, p)
            print(f"{d}  {p:.2f}   {best:9.5f}   {uniform:9.5f}")

def swaps():
    # Reader basis is blank, A, B. Both source blocks can run in parallel.
    for a in (1, 2):
        x = np.zeros((3, 3))
        x[0, a] = x[a, 0] = 1.
        local = pi/2*(np.kron(x, np.eye(3))+np.kron(np.eye(3), x))
        direct = local.copy()
        sel = [0, a, 3*a, 4*a]
        direct[np.ix_(sel, sel)] = pi/2*(np.eye(4)+np.fliplr(np.eye(4)))
        near(expm(-1j*direct), expm(-1j*local))
        means = []
        for h, power in [(direct, 2), (local, 4)]:
            ts = np.arange(128)/32
            prob = np.array([abs(expm(-1j*t*h)[4*a, 0])**2 for t in ts])
            near(prob, np.sin(pi*ts/2)**power)
            means.append(prob.mean())
        near(means, [.5, .375])
        w = np.ptp(np.linalg.eigvalsh(local))
        assert means[1] < .5-pi**2/(8*w*w)
        assert local[4*a, 0] == 0
    print("Same full tick operator on both letters. Joint means 0.500 and 0.375.")
    print("At WT = 2pi the locality upper bound at the minimum is 0.468750.")


def stages():
    # Arbitrary rotations of the energy basis test the commutator chain.
    for j in range(120):
        n, k = 1+j % 5, 1+j % 3
        d = (1+n)*k+1+j % 4
        u = unit(d)
        e = np.arange(d) % (d//2+1)
        h = (u*e) @ u.conj().T
        v = (abs(u[:k])**2).sum(0)
        w = (abs(u[k:(1+n)*k])**2).sum(0)
        a, b = n/(n+1), 1/(n+1)
        loss = k*a-v@w
        leak = (1-v-w)@(v+w)
        near(loss, np.sum((a*v-b*w)**2+(1-v-w)*(a*a*v+b*b*w)))
        assert loss >= b*b*leak-1e-10
        rate = np.linalg.norm(h[(1+n)*k:, :(1+n)*k])**2
        assert 2*rate <= (np.ptp(e)**2)*leak+1e-10
    # Scheduled local copies on the synchronized product of d independent cycles.
    for n in range(1, 6):
        for d in range(2, 7):
            l = n+1
            ts = np.arange(256)*l/256
            blank = abs(np.exp(2j*pi*np.outer(ts, np.arange(l))/l).mean(1))**2
            wt = d*2*pi*n/l
            # Here the actual joint target/blank ratio is n**d.
            ratio = n**d
            bound = ratio/(1+ratio)-pi**2/(2*(1+ratio)**2*wt**2)
            assert np.mean((1-blank)**d) <= bound+1e-10
            amps = np.exp(2j*pi*np.outer(np.arange(1, l), np.arange(l))/l).mean(1)
            near(amps, 0.)
    print("120 variance/commutator tests and 25 scheduled local cycles passed.")


if __name__ == "__main__":
    layouts()
    swaps()
    stages()
