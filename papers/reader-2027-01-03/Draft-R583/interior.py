"""R583. Static and evolving spherical echo geometries. Synthetic controls only.
Python 3.11, NumPy. Run with assertions enabled. No external data.
"""
from math import pi, log, exp, sqrt
import numpy as np


def quad(a, b, fn, n=24):
    z, w = np.polynomial.legendre.leggauss(n)
    a = np.asarray(a)[..., None]
    b = np.asarray(b)[..., None]
    return ((b-a)*.5*fn(.5*(a+b)+.5*(b-a)*z)*w).sum(axis=-1)


def chi2(x):
    return 32-48*x+12*x*x


def clocks():
    """Only the forward simulation sees the original optical coordinate."""
    E, ell, L = 2.5, .7, 4.

    def f(x):
        return 1+.15*(1-np.cos(pi*x))+.10*np.sin(.5*pi*x)

    def radius(x):
        return .7+.08*np.sin(.5*pi*x)+.04*(1-np.cos(pi*x))

    def flight(x):
        s = np.sqrt(E**2-f(x)*(1+(ell/radius(x))**2))
        return f(x)/s, E/s

    # Exact inverse evaluated at analytically generated rates.
    xs = np.linspace(0., L, 1001)
    d_tau, dt = flight(xs)
    a, b = (dt-1)/d_tau, (dt+1)/d_tau
    energy = .5*(a[0]+b[0])
    ff = 2*energy/(a+b)
    rr = ell/np.sqrt(ff*a*b-1.)
    assert abs(energy-E) < 2.e-15
    assert np.max(abs(ff-f(xs))) < 2.e-14
    assert np.max(abs(rr-radius(xs))) < 2.e-14
    print('Static exact inversion of f and r at 1001 events passed')

    # Split integration into fixed panels and use local inversion for arrivals.
    grid = np.linspace(0, L, 129)
    z, w = np.polynomial.legendre.leggauss(16)

    def panel(l, u):
        l, u = l[:, None], u[:, None]
        d, t = flight((l+u)/2+(u-l)/2*z)
        return ((u-l)*d*w/2).sum(axis=1), ((u-l)*t*w/2).sum(axis=1)

    ts = [np.r_[0., np.cumsum(t)] for t in panel(grid[:-1], grid[1:])]
    D = ts[0][-1]

    def forward(n):
        tags = np.linspace(0., D, n+1)
        j = np.clip(np.searchsorted(ts[0], tags)-1, 0, len(grid)-2)
        lo, hi = grid[j], grid[j+1]
        for _ in range(46):
            x = (lo+hi)/2
            keep = ts[0][j]+panel(grid[j], x)[0] <= tags
            lo, hi = np.where(keep, x, lo), np.where(keep, hi, x)
        t = ts[1][j]+panel(grid[j], x)[1]
        return t-x, t+x

    # The estimator uses only the noisy pairs at uniform proper times and E, ell.
    target = -quad(grid[:-1], grid[1:], lambda x: chi2(x)*np.log(f(x))).sum()
    print('Static noisy reconstruction, eps=(.25/N)^3')
    print('intervals   max f error    max r error    weak R2 error')
    for n in (16, 32, 64, 128, 256, 512):
        u, v = forward(n)
        eps = (.25/n)**3
        noise = np.arange(1, n)
        u[1:-1] += eps*np.sin(noise*2.7)
        v[1:-1] += eps*np.sin(noise*1.3)
        # Piecewise quadratic panels, local coordinates -1,0,1.
        def at(y, x):
            l, mid, right = y[:-1:2, None], y[1::2, None], y[2::2, None]
            c1, c2 = (right-l)/2, (right+l)/2-mid
            return mid+x*(c1+x*c2), (n/D)*(c1+2*x*c2)

        def infer(x):
            uu, a = at(u, x)
            vv, b = at(v, x)
            pos, dx = (vv-uu)/2, (b-a)/2
            assert np.all(dx > 0)
            value = 2*E/(a+b)
            rad = ell/np.sqrt(value*a*b-1)
            return pos, dx, value, rad

        pos, _, val, rad = infer(np.linspace(-1, 1, 65))
        ef = np.max(abs(val-f(pos)))
        er = np.max(abs(rad-radius(pos)))
        pos, dx, val, _ = infer(z)
        observed = -(D/n)*np.sum(w*dx*chi2(pos)*np.log(val))
        ew = abs(observed-target)
        print(f'{n:9d}   {ef:.7e}  {er:.7e}  {ew:.7e}')
        assert n*n*ef < 18 and n*n*er < 50 and n**3*ew < 3000


def aliases():
    """Reversing an asymmetric bump in each cell, including endpoint integrals."""
    c = log(2)/4
    assert 60*pi*pi*c < 500 and 15*log(2)*pi*pi < 500

    def b(q):
        return np.where(q <= .5, np.sin(2*pi*q)**6, 0.)

    def profile(q, h, right):
        return np.exp(c*h*h*b(1-q if right else q))

    assert abs(quad(0., .5, b)-5/32) < 2.e-15
    assert abs(quad(0., .5, lambda q: q*b(q))-5/128) < 2.e-15
    print('Flipped cells on [1,1.5], scaled errors and unscaled curvature gap')
    print('cells  f/h^2    echo/h^3    weak/h^3   local R2')
    for M in [2, 4, 8, 16, 32, 64]:
        h = .5/M
        p = 1+h*np.arange(M)

        def weak(q, right):
            t = (1-q) if right else q
            return -h**3*c*chi2(p[:, None]+h*t)*b(q)

        weights = [quad(0., .5, lambda q: weak(q, rev)).sum() for rev in (0, 1)]
        weakgap = abs(weights[1]-weights[0])
        exact = (5*c/64)*h**4*np.sum(48-24*(p+h/2))
        assert abs(weakgap-exact) < 1.e-14*h*h
        # Interpolate the same scaled proper times at launches from either
        # side. The left and right profiles exchange when changing direction.
        gap = 0.
        z = np.linspace(0, 1, 2049)
        for e in (sqrt(2)+1.e-8, 1.8, 2.5, 10., 1.e4):
            v, u = [], []
            for right in (0, 1):
                f = profile(z, h, right)
                rate = 1/np.sqrt(1-f/(e*e))
                # Integrate E d(tau)/dx and dt/dx, avoiding loss at high E.
                def integrate(y):
                    return np.r_[0., np.cumsum(y[:-1]+y[1:])*h/(2*(len(y)-1))]
                tags, t = integrate(f*rate), integrate(rate)
                if not right:
                    common, total = np.linspace(0, tags[-1], 2001), t[-1]
                assert abs(tags[-1]-common[-1]) < 3.e-14 and abs(t[-1]-total) < 3.e-14
                v.append(np.interp(common, tags, t+h*z))
                u.append(np.interp(common, tags, t-h*z))
            gap = max(gap, np.max(abs(v[1]-v[0])), np.max(abs(u[1]-u[0])))
        df = exp(c*h*h)-1
        curvature = 24*pi*pi*c/(1+df)
        print(f'{M:5d}  {df/h**2:.6f}  {gap/h**3:.6f}    {weakgap/h**3:.6f}   {curvature:.6f}')
        assert c <= df/h**2 < .2 and curvature > 34
        assert .05 < gap/h**3 < 2 and .08 < weakgap/h**3 < .2


def curvature_scale():
    """Flip hidden cells only where the third derivative of the window is positive."""
    sigma = .125
    center = 1.125
    c = log(2)/4
    def d2(v):
        return (315/256)*8*(1-v*v)**2*(7*v*v-1)
    print('Localized averages, sigma=1/8')
    print('cells  flips     gap     gap/(h/sigma)^3')
    for M in (16, 32, 64, 128, 256):
        h = .5/M
        p = 1+h*np.arange(M)
        p = p[(p>=center+sigma/4)&(p+h<=center+sigma/2)]
        assert len(p)*16 == M
        def change(q):
            front = (p[:,None]-center+h*q)/sigma
            back = (p[:,None]-center+h*(1-q))/sigma
            return np.sin(2*pi*q)**6*(d2(back)-d2(front))
        scaled = c*quad(0., .5, change).sum()
        gap = scaled*(h/sigma)**3
        print(f'{M:5d}  {len(p):5d}  {gap:.6e}   {scaled:.6f}')
        assert .03 < scaled < .2


def evolving():
    """Synthetic nonstationary field in a regular radar region."""
    ell = .9

    def truth(t, x):
        P, Q = 2.5+.1*x, .7-.1*t
        F = 1+.1*x*(1+.3*t)
        r = ell/np.sqrt((P*P-Q*Q)/F-1)
        return F, r

    def seen(t, x):
        P, Q = 2.5+.1*x, .7-.1*t
        F = truth(t, x)[0]
        return np.array([(P-Q)/F, (P+Q)/F])

    def deriv(g, t, x):
        h = 1.e-5
        return ((g(t+h, x)-g(t-h, x))/(2*h), (g(t, x+h)-g(t, x-h))/(2*h))

    def check(t, x):
        A, B = seen(t, x)
        F, r = truth(t, x)
        assert abs(F*A*B-1-(ell/r)**2) < 5.e-14
        wt, wx = deriv(seen, t, x)
        ut, ux = deriv(lambda t, x: np.log(truth(t, x)[0]), t, x)
        mt, mx = deriv(lambda t, x: 1+(ell/truth(t, x)[1])**2, t, x)
        drift = .5*((A+B)*wt+(B-A)*wx)
        resid = drift+.5*np.array([(ut-ux)*A*A-(mt+mx)/F, (ut+ux)*B*B-(mt-mx)/F])
        assert np.max(abs(resid)) < 1.e-8

    def flow(t, x):
        A, B = seen(t, x)
        wt, wx = deriv(seen, t, x)
        D = .5*(wt[0]-wx[0]-wt[1]-wx[1])
        return np.array([(B-A)/(B+A), 2*D/(A+B)])

    err = 0.
    for x in np.linspace(.1, 1., 10):
        for t in (.5, 1., 1.5, 2., 2.5):
            check(t, x)
            y = np.array([t, 0.])
            step = -x/32
            for j in range(32):
                xx = x+j*step
                k1 = flow(y[0], xx)
                k2 = flow(y[0]+step*k1[0]/2, xx+step/2)
                k3 = flow(y[0]+step*k2[0]/2, xx+step/2)
                k4 = flow(y[0]+step*k3[0], xx+step)
                y += step*(k1+2*k2+2*k3+k4)/6
            A, B = seen(t, x)
            F = exp(-y[1])
            r = ell/sqrt(F*A*B-1)
            err = max(err, max(abs(np.array(truth(t, x))-np.array([F, r]))))
            # The first field predicts the product of rates at the same
            # event for every second launch, independently of radial speed.
            for ell2 in (0., .25, .55, 1.2):
                F0, r0 = truth(t, x)
                obs = (1+(ell2/r0)**2)/F0
                assert abs(obs-(1+(ell2/r)**2)/F) < 1.e-8
    assert err < 1.e-8
    print('Evolving metric, 50 crossings, geodesic residuals and inverse errors below 1e-8')
    print('200 second-launch rate-product identities passed')


if __name__ == '__main__':
    clocks()
    aliases()
    curvature_scale()
    evolving()
    print('PASS')
