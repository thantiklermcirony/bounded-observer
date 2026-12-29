"""R401. Independent visits. Synthetic checks with NumPy and SciPy."""
from math import log
import numpy as np
from scipy.linalg import dft
from scipy.optimize import brentq

rng = np.random.default_rng(401)
tol = 2e-10


def near(a, b):
    np.testing.assert_allclose(a, b, atol=tol, rtol=0)


def unit(d):
    return np.linalg.qr(rng.normal(size=(d, d))+1j*rng.normal(size=(d, d)))[0]


def diag(u, r):
    return (u.conj().T @ r @ u).diagonal().real


def g(c, p):
    return np.log1p(c*p/(1-p))


def touch(c):
    if c <= 2:
        return 0.
    return brentq(lambda t: c*t/((1-t)*(1+(c-1)*t)) - g(c, t),
                  (c-2)/(2*c-2), 1-1e-9)


def cost(c, p):
    t = touch(c)
    return p*g(c, t)/t if p < t else g(c, p)


def basis(u, r, e):
    # Energy degeneracy is kept. Resolve the preparation within each block.
    q, mean = [], np.zeros_like(r, dtype=complex)
    for j in np.unique(e):
        b = u[:, e == j]
        t = b.conj().T @ r @ b
        mean += b @ t @ b.conj().T
        q.append(b @ np.linalg.eigh(t)[1])
    return np.hstack(q), mean


def trials():
    for case in range(180):
        m = 2+case % 4
        ell = 1+(case//4) % m
        c = m/ell
        d = m+2+case % 6
        b = 1+case % (d-m)
        k = 1+(case//3) % b
        n = d*m
        e = rng.integers(0, max(2, n//3), n)
        u = unit(n)
        r = np.zeros(b)
        r[:k] = rng.dirichlet(np.full(k, 1.2))
        j = log(d) + r[:k] @ np.log(r[:k])
        means, budget, lg, div = [], 0., 0., 0.
        for s in range(m):
            blank = s*d+np.arange(b)
            out = np.array([a*d+i for a in ((np.arange(ell)+s) % m)
                            for i in range(b+s, d, m)])
            sig = np.zeros((n, n))
            sig[blank, blank] = r
            h, avg = basis(u, sig, e)
            v = (abs(h[blank, :])**2).sum(0)
            w = (abs(h[out, :])**2).sum(0)
            a = r @ (abs(h[blank, :])**2)
            means.append(a@w)
            near(avg[out, out].sum(), a@w)
            assert np.max(v+w) <= 1+tol
            z = 1+c*w/(1-w)
            budget += v@z
            lg += a@np.log(z)
            x = d*r[:, None]
            losses = x*(np.log(np.maximum(x, 1e-300))-np.log(z))-x+z
            assert np.min(losses) > -tol
            div += (losses * abs(h[blank, :])**2).sum()
            # Exact integral over an independently chosen interval.
            t = 71.23
            diff = e[:, None]-e[None, :]
            mult = np.sinc(diff*t/(2*np.pi))*np.exp(-.5j*diff*t)
            finite = u @ ((u.conj().T @ sig @ u)*mult) @ u.conj().T
            assert abs(finite[out, out].sum()-a@w) <= 2*np.sqrt(len(out)*(r@r))/t+tol
        p = np.mean(means)
        near(j-lg/m, (div-budget)/(m*d)+1)
        assert budget <= m*d+tol and cost(c, p) <= lg/m+tol <= j+2*tol
    print("180 joint trials with degenerate energies and arbitrary preparations passed.")

def always():
    for case in range(250):
        m = 2+case % 6
        d = m+1+case % 10
        k = 1+(case//2) % d
        a = k/d
        p = unit(d)[:, :k]
        p = p @ p.conj().T
        success = []
        for s in range(m):
            w = np.diag((np.arange(d) % m != s)*1.)
            u, avg = basis(unit(d), p, rng.integers(0, d//2+1, d))
            a1, a2 = p+w-np.eye(d), p-w
            x, y, z = diag(u, a1), diag(u, a2), diag(u, a1@a1)
            prod = diag(u, p)*diag(u, w)
            assert np.min(4*z*prod-(z+x)**2) > -tol
            loss = np.trace(w@avg).real
            near(prod.sum(), loss)
            assert 4*loss*z.sum() >= (z.sum()+x.sum())**2-tol
            success.append(1-loss/k)
        assert np.mean(success) <= (m-a)/(m*(1+(m-2)*a))+tol
    print("250 noncommuting forced-answer trials passed.")


def sharp():
    count = 0
    for m in (2, 3, 4, 6):
        for ell in range(1, m+1):
            for k in (1, 2, 4):
                for q in (1, 3, 5):
                    n = k+ell*q
                    u = dft(n, scale="sqrtn")
                    v = abs(u[:k])**2
                    w = abs(u[k:])**2
                    p = v.sum(0) @ w.sum(0)/k
                    near(g(m/ell, p), log(1+m*q/k))
                    assert cost(m/ell, p) <= g(m/ell, p)+tol
                    count += 1
        for n in range(1, 7):
            k = m
            d = k*(1+n*(m-1))
            u = dft(n+1, scale="sqrtn")
            first = u[:, 0]
            succ = []
            for t in np.arange(0, n+1):
                amp = u.conj().T @ (np.exp(-2j*np.pi*t*np.arange(n+1)/(n+1))*first)
                succ.append(1-(m-1)/m*abs(amp[0])**2)
            near(succ[1:], np.ones(n))
            near(np.mean(succ), (m-k/d)/(m*(1+(m-2)*k/d)))
    print(count, "uniform blank designs and 24 optimal forced-answer cycles passed.")
    for c in (1, 2, 4, 8):
        t = touch(c)
        print(f"c={c} contact={t:.6f} bits at p=.50 and .99: "
              f"{cost(c, .5)/log(2):.6f} {cost(c, .99)/log(2):.6f}")
        if t > 0:
            near(cost(c, .4*t), .4*g(c, t))
            assert cost(c, .4*t) < g(c, .4*t)


if __name__ == "__main__":
    trials()
    always()
    sharp()
