"""R403 inverse. Operator, probability and finite-sampling checks. NumPy only."""
from itertools import product
from math import pi, sqrt

import numpy as np
from loops import I, X, Z, Motion, comm, near, q, route, spectrum


rng = np.random.default_rng(403331)
labels = list(product((1, -1), repeat=2))
T = pi/2
Y = np.array([[0, -1j], [1j, 0]])
z1, z2 = np.kron(Z, I), np.kron(I, Z)
x1, x2 = np.kron(X, I), np.kron(I, X)


def sectors(a, b):
    eye = np.eye(len(a))
    return {(r, s): (eye+r*a)@(eye+s*b)/4 for r, s in labels}


def double_odd(x, a, b):
    e = (x-a@x@a)/2
    return (e-b@e@b)/2


def tr(x):
    return np.trace(x).real/len(x)


def rows(a, b, proj, operator):
    """Individual means and product mean by sector, including Taylor coefficients."""
    aa, bb, ab = operator(a), operator(b), operator(a@b)
    return np.array([[r*tr(p@aa), s*tr(p@bb), r*s*tr(p@ab)] for (r, s), p in
                     proj.items()])/np.array([tr(p) for p in proj.values()])[:, None]


def covariance(h, a, b, r):
    proj = sectors(a, b)
    motion = Motion(h)
    for t in (.131, .77, 1.15):
        at = motion.at(t)
        ca, cb, pp = rows(a, b, proj, at).T
        delta = np.mean(pp-ca*cb)
        x, y = double_odd(at(a)@a, a, b), double_odd(at(b)@b, a, b)
        near(delta, tr(x.conj().T@y))
        assert abs(delta) <= sqrt(q(b, at(a))*q(a, at(b)))+1e-9
        # Verify the reciprocal branch with the exact reverse evolution.
        for i, p in proj.items():
            for j, v in proj.items():
                w = p@at(v)@p
                weight = tr(w)/tr(p)
                near(w, weight*p)
                near(v@motion.at(-t)(p)@v, weight*v)
                near(tr(w@w)/tr(p), weight**2)

    # Compute the Taylor coefficients by matrix recurrence, not finite differences.
    def derivative(x, degree):
        for k in range(1, degree+1):
            x = 1j*comm(h, x)/k
        return x

    values = np.array([rows(a, b, proj, lambda x: derivative(x, k))
                       for k in range(2*r+1)])
    for k in range(r):
        near(q(b, derivative(a, k)), 0.)
    ma, mb = derivative(a, r), derivative(b, r)
    odd_a = (ma-b@ma@b)/2
    odd_b = (mb-a@mb@a)/2
    near(odd_a@a, (-1)**(r+1)*odd_b@b)
    near(odd_a, double_odd(ma, a, b))
    lead = q(b, ma)
    assert lead > 1e-11
    for k in range(2*r+1):
        product_coeff = sum(values[j, :, 0]*values[k-j, :, 1] for j in range(k+1))
        coef = np.mean(values[k, :, 2]-product_coeff)
        near(coef, 0. if k < 2*r else (-1)**(r+1)*lead)


def random_pairs():
    # Rank-one joint sectors make the pair record Markov for every generator.
    for order in (1, 2, 3):
        for _ in range(12):
            g = rng.standard_normal((4, 4))+1j*rng.standard_normal((4, 4))
            h = (g+g.conj().T)/5
            if order == 2:
                h[np.arange(4), np.arange(3, -1, -1)] = 0
            if order == 3:
                h = sum(rng.uniform(.3, .9)*v for v in (x1, x2, z1, z2, z1@z2))
            covariance(h, z1, z2, order)


def lower_bound(motion, a, b, t, full=False):
    """Use probability sums from forward joint reads, ignoring both inner answers."""
    proj = sectors(a, b)
    step, end = motion.at(t), motion.at(2*t)
    mid = {i: step(p) for i, p in proj.items()}
    last = {i: end(p) for i, p in proj.items()}
    parity = 0.
    raw = np.zeros(2)
    unread = np.zeros(2)
    for i, p in proj.items():
        after = sum(z@p@z for z in mid.values())
        for j in labels:
            change = np.multiply(i, j)
            parity += change.prod()*tr(p@mid[j])
            raw += change*tr(p@last[j])
            unread += change*tr(after@last[j])
    near(parity, tr(a@b@step(a@b)))
    for v, w, r, s in zip((a, b), (b, a), raw, unread):
        k = 2*s-r
        assert max(abs(r), abs(k)) <= 1+1e-10
        upper = (1+r*k+sqrt(max(0., (1-r*r)*(1-k*k))))/2
        bound = parity**2-upper
        assert q(w, step(v)) >= bound-1e-10
        if full:
            near(bound, 1.)


def hidden_pairs():
    for m in (2, 3):
        a, b = np.kron(z1, np.eye(m)), np.kron(z2, np.eye(m))
        for _ in range(16):
            g = rng.normal(size=a.shape)+1j*rng.normal(size=a.shape)
            motion = Motion((g+g.conj().T)/sqrt(8*m))
            for t in (.31, .87, 1.23):
                lower_bound(motion, a, b, t)


def finite_menu(d, alt):
    h, signs, left, right, _ = route(d, 2, alternate=alt, mix=True)
    a, b = signs[left[0]], signs[right[0] if right else left[1]]
    if d <= 4 and not alt:
        covariance(h, a, b, d)
    proj = sectors(a, b)
    motion = Motion(h)
    # A faithful input with coherences and nonuniform eigenvalues.
    g = rng.normal(size=h.shape)+1j*rng.normal(size=h.shape)
    rho = np.eye(len(a))+g@g.conj().T
    rho /= np.trace(rho)
    mu = spectrum(d, alt)
    omega = np.array(sorted(mu))
    c = lambda t: sum(w*np.cos(f*t) for f, w in mu.items())
    target = lambda t: c(t)**2-c(t-T)*c(t+T)
    sigma = (-1)**d
    n = len(omega)
    lam = sorted({f+g for f, g in product(mu, repeat=2)
                  if f+g >= 0 and (-1)**((f+g)//2) == -sigma})
    m = len(lam)
    lag = max(n, m-1)
    delta = 2*T*sqrt(.5)/(lag+1)
    atT, at2T = motion.at(T), motion.at(2*T)
    near(atT(a@b), -sigma*a@b)
    near(q(a, atT(b)), 1.)
    near(q(b, atT(a)), 1.)
    lower_bound(motion, a, b, T, full=True)
    for (r, s), p in proj.items():
        near(at2T(proj[sigma*r, sigma*s]), p)
    moments = [[1., 1., 1.]]
    for k in range(1, lag+1):
        t = k*delta
        at = motion.at(t)
        means = []
        for (r, s), p in proj.items():
            state = p@rho@p
            state /= np.trace(state)
            final = at2T(proj[sigma*r, sigma*s])
            mean = np.zeros(3)
            for (x, y), v in proj.items():
                u, w = r*x, s*y
                pred = (1+(u+w)*c(t)+u*w*target(t))/4
                obs = at(v)
                first = np.trace(obs@state).real
                path = np.trace(final@obs@state@obs).real
                near(first, pred)
                near(path, first**2)
                near(p@obs@p, first*p)
                mean += first*np.array([u, w, u*w])
            means.append(mean)
        moments.append(np.mean(means, axis=0))
    moments = np.array(moments)
    # Infer both positive measures and the cosine weights of the product.
    points = np.exp(1j*delta*omega)
    coeff = np.poly(points)[::-1]
    for index in (0, 1):
        toeplitz = moments[abs(np.subtract.outer(np.arange(n+1), np.arange(n+1))), index]
        near(coeff.conj()@toeplitz@coeff, 0.)
        weights = np.linalg.solve(points[None, :]**np.arange(n)[:, None], moments[:n, index])
        near(weights, [mu[x] for x in omega])
    pweights = np.linalg.solve(np.cos(delta*np.outer(np.arange(m), lam)), moments[:m, 2])
    for t in (.71, 1.81, 4.75):
        near(np.cos(t*np.array(lam))@pweights, target(t))
        near(tr(a@b@motion.at(t)(a@b)), target(t))
    return lag


def failures():
    # Reset the hidden bit at each reading. No cross influence at any wait.
    r0, r1 = np.diag([1., 0.]), np.diag([0., 1.])
    h = np.kron(x1, r0)+np.kron(x2, r1)
    a, b = np.kron(z1, I), np.kron(z2, I)
    proj = sectors(a, b)
    motion = Motion(h)
    for t in (0., .23, .57, T, 2*T, 3.2):
        at = motion.at(t)
        near(q(b, at(a))+q(a, at(b)), 0.)
        for (r, s), p in proj.items():
            state = p/2  # Exactly the state prepared by the reset.
            for (x, y), v in proj.items():
                expected = (1+(r*x+s*y)*np.cos(t)**2+r*s*x*y*np.cos(2*t))/4
                near(np.trace(state@at(v)), expected)
    p, v = proj[1, 1], proj[-1, 1]
    effect = p@motion.at(T)(v)@p
    near(tr(effect@effect)/tr(p), .5)
    near((tr(effect)/tr(p))**2, .25)

    # A small double flip changes the exact onset without changing the width.
    for eps in (0., .1, .01, .001):
        h = np.cos(eps)*(x1+z1@x2)/sqrt(2)+np.sin(eps)*np.kron(Y, X)
        near(h@h, np.eye(4))
        proj = sectors(z1, z2)
        near(q(z2, 1j*comm(h, z1)), 4*np.sin(eps)**2)
        for t in (.12, .91, T, 2*T):
            at = Motion(h).at(t)
            for (r, s), p in proj.items():
                tv = 0.
                for (x, y), v in proj.items():
                    baseline = (1+(r*x+s*y)*np.cos(t)**2+r*s*x*y*np.cos(2*t))/4
                    tv += abs(np.trace(p@at(v)).real-baseline)/2
                near(tv, np.sin(eps)**2*np.sin(t)**2)


if __name__ == "__main__":
    random_pairs()
    print("36 random pairs passed reciprocal paths and signed onset orders 1, 2, 3.")
    lengths = [finite_menu(d, False) for d in range(1, 7)]
    print("Uniform spectra d=1..6. Number of grid lags:", lengths)
    lengths = [finite_menu(d, True) for d in (3, 4)]
    print("Uneven spectra d=3,4. Number of grid lags:", lengths)
    print("Faithful inputs, branch squares, phase moments, product interpolation passed.")
    hidden_pairs()
    print("Three-setting bound passed 192 random hidden-sector directions and 16 exact endpoints.")
    failures()
    print("Hidden-bit model: no influence. Repeated branch 1/2 with Lüders, 1/4 with reset.")
    print("Four perturbation sizes passed the onset coefficient and row-distance tests.")
