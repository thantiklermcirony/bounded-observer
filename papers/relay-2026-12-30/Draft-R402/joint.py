"""R402. Joint spectrum and preparation. Synthetic checks, no measurements."""
from math import pi, sqrt, log, exp
import numpy as np
from scipy.linalg import block_diag, expm
from scipy.optimize import linprog
from scipy.special import xlogy
from route import bases, frame, near, Evolution, influence, dot


def residual(mu, t):
    freq = np.array(sorted(mu), dtype=float)
    p = np.array([mu[w] for w in freq])
    a = np.vander(1j*freq, len(p)-1, increasing=True)
    s = np.sqrt(p)
    v = np.exp(1j*t*freq)
    r = np.linalg.lstsq(s[:, None]*a, s*v, rcond=None)[0]
    value = np.linalg.norm(s*(v-a@r))**2
    weights = np.array([1/np.prod(w-freq[freq != w]) for w in freq])
    near(value, abs(weights@v)**2/np.sum(weights**2/p))
    return value


def f(a, b, r):
    m, x = a*a+b*b, 2*a*b*np.sqrt(r)
    return (np.cosh(np.sqrt(m+x))+np.cosh(np.sqrt(m-x)))/2


def chain(mu, t, a, b):
    d = len(mu)-1
    p, x, z = frame(d+1, True)
    h = sum(.5j*v*p[i]@p[i+1] for i, v in enumerate(bases(mu)))
    evo = Evolution(h)
    final = evo.move(p[0], t)
    r = residual(mu, t)
    near(influence(x, final), r)
    e = expm(a*x+b*z@final)
    near(np.trace(e)/len(x)/f(a, b, r), 1.)
    for s in [0., .3, 1.1]:
        near(dot(p[0], evo.move(p[0], s)), sum(y*np.cos(w*s) for w, y in mu.items()))
    return h, p[0], x, z


def instances():
    rng = np.random.default_rng(40271)
    for n in range(2, 9):
        for j in range(10):
            weights = rng.random(n)+.5
            weights = (weights+weights[::-1])/(2*weights.sum())
            freqs = np.arange(n)-(n-1)/2
            mu = dict(zip(freqs, weights))
            a, b = rng.uniform(.5, 2.5, size=2)
            chain(mu, .3+.37*j, a, b)
    print("70 minimal-spectrum devices passed the residual and trace-exponential identities.")


def test_mixtures():
    def family(theta, a):
        if theta == 0:
            _, b, x, z = family(.5, a)
            return np.zeros_like(b), b, x, z
        return chain({-1: theta/2, 0: 1-theta, 1: theta/2}, pi, a, a)
    for a in (1., 12.):
        print(f"Field a=b={a:.0f}, return weights (.05,.90,.05)")
        for fractions in [[.1], [.5, 0, 0, 0, 0]]:
            blocks = [family(theta, a) for theta in fractions]
            h, b, x, z = [block_diag(*seq) for seq in zip(*blocks)]
            ev = Evolution(h)
            for s in [0., .7, pi, 3.9]:
                near(dot(b, ev.move(b, s)), .9+.1*np.cos(s))
            target = ev.move(b, pi)
            e = expm(a*x+a*z@target)
            press = np.trace(e).real/len(x)
            theory = np.mean([f(a, a, 4*r*(1-r)) for r in fractions])
            near(press/theory, 1.)
            rho = e/np.trace(e)
            c = np.trace(rho@x).real
            g = np.trace(rho@z@target).real
            vals = np.maximum(np.linalg.eigvalsh(rho), 0.)
            order = log(len(x))+sum(xlogy(vals, vals))
            near(order, a*(c+g)-log(press))
            near(c, g)
            print(f"  {len(fractions)} sectors, q={influence(x, target):.3f}, "
                  f"log pressure={log(press):.7f}, c=g={c:.7f}, J={order/log(2):.7f} bits")
            if len(fractions)==5:
                good = np.eye(4)+.95*x[:4, :4]
                good = good@(np.eye(4)+.95*(z@target)[:4, :4])/4
                test = block_diag(good, np.zeros((16, 16)))
                near(np.trace(test@x), .95)
                near(np.trace(test@z@target), .95)
                assert np.linalg.eigvalsh(test)[0] > -1e-10
        theta = np.arange(2001)/2000
        raw = f(a, a, 4*theta*(1-theta))
        fit = linprog(-raw/raw.max(), A_eq=np.vstack((np.ones_like(theta), theta)),
                      b_eq=[1., .1], method="highs")
        assert fit.success
        best = -fit.fun*raw.max()
        if a == 1:
            near(best, f(a, a, .36))
        else:
            assert f(a, a, .36) < exp(24)/20 < best
        print(f"  Grid lower bound on maximum log pressure {log(best):.7f}")
    for a, b in ((1., 1.), (2., 3.), (2., 5.), (4., 2.5)):
        y = f(a, b, 4*theta*(1-theta))
        assert np.max(np.diff(y, 2)) < 0
    print("Four weak-field concavity grids and the strong sector counterexample passed.")


def boundary():
    count = 0
    for t in [pi, pi/3, .7]:
        # Bob uses (-1,0,1), the maximizing spectral fractions are (1/4,1/2,1/4).
        # Prescribed theta=.1 -> maximizing fraction 1/5. Remaining four fifths idle.
        h, b, x, z = chain({-1: .25, 0: .5, 1: .25}, t, 1., 1.)
        fop = z@Evolution(h).move(b, t)
        s = np.sin(t/2)**2
        for a, w in [(1., 1.), (2., -1.), (-.5, 2.), (-3., -.7)]:
            vals, vecs = np.linalg.eigh(a*x+w*fop)
            top = vecs[:, -1]
            radius = sqrt(a*a+w*w+2*abs(a*w)*s)
            near(vals[-1], radius)
            assert vals[-1]-vals[-2] > 1.e-7
            near(np.vdot(top, x@top), (a+np.sign(a*w)*w*s)/radius)
            near(np.vdot(top, fop@top), (w+np.sign(a*w)*a*s)/radius)
            count += 1
        for ctrl, remote in [(x, fop), (fop, x)]:
            _, vecs = np.linalg.eigh(ctrl)
            proj = vecs[:, 2:]
            near(np.linalg.eigvalsh(proj.conj().T @ remote @ proj), [-s, s])
            count += 1
    print(f"{count} boundary tests, spectral mass 1/5, edge endpoint {log(20, 2):.7f} bits.")


if __name__ == "__main__":
    instances()
    test_mixtures()
    boundary()
