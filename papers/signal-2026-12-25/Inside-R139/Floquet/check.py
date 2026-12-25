"""Two independent transverse Floquet calculations. NumPy, no data files."""
import os
for key in ("OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "OMP_NUM_THREADS"):
    os.environ[key] = "1"

import numpy as np
from math import pi, exp, log


class Shoot:
    def __init__(self, kappa, n=32, radius=8, h=6, periodic=False, wall=None):
        self.kappa, self.periodic, self.wall = kappa, periodic, wall
        self.n, self.radius, self.h = n, radius, h
        self.m = np.arange(-2*h+1, 2*h, 2) if not periodic else np.arange(-2*h, 2*h+1, 2)
        self.x = np.arange(radius*n+1)/n
        samples = 128
        z = np.cos(2*pi*np.arange(samples)/samples)/np.cosh(2*self.x[:, None])
        s = 4*z*(1-z*z)/(1+z*z)**2
        v = 2*s+kappa*8*z*z/(1+z*z)**2
        def conv(t):
            d = np.fft.fft(t, axis=1).real/samples
            return d[:, (self.m[:, None]-self.m[None, :])//2]
        self.v, self.s = conv(v), conv(s)

    def run(self, sigma, full=False):
        d = (sigma+1j*self.m)**2
        d = np.r_[d, d+4]
        n = self.n
        length = len(d)
        w = length//2
        mat = np.zeros((len(self.x), length, length), dtype=complex)
        mat[:, :w, :w] = self.v
        mat[:, :w, w:] = mat[:, w:, :w] = self.s
        mat[:, np.arange(length), np.arange(length)] += d
        mat = mat/(n*n) + 2*np.eye(length)
        # In the exterior use the decaying root of the discrete free equation.
        rho = np.exp(-2*np.arcsinh(np.sqrt(d)/(2*n)))
        assert np.max(abs(rho)) < 1.
        if self.wall:
            distance = (self.wall-self.radius)*n
            past = np.diag((rho+rho**(2*distance-1))/(1+rho**(2*distance)))
        else:
            past = np.diag(rho)
        now = np.eye(length, dtype=complex)
        if full:
            trail = [now]
        for j in range(len(self.x)-1, 0, -1):
            past, now = now, mat[j]@now-past
            if full:
                trail.append(now)
        residual = n*(.5*mat[0]@now-past)
        scale = np.linalg.norm(residual, axis=0)
        sign, value = np.linalg.slogdet(residual/scale)
        if full:
            return residual, np.array(trail[::-1]), rho, scale
        return sign.real*np.exp(value)


def root(f, a, b):
    y, z = f(a), f(b)
    assert y*z < 0, (a, b, y, z)
    for _ in range(38):
        # Secant with bisection fallback.
        x = (a*z-b*y)/(z-y)
        if not a < x < b:
            x = (a+b)/2
        w = f(x)
        if abs(w) < 1e-13*max(abs(y), abs(z)) or b-a < 1e-12:
            return x
        if y*w < 0:
            b, z = x, w
        else:
            a, y = x, w
    assert abs(w) < 1e-7*max(abs(y), abs(z)) or b-a < 1e-10
    return x


def find(c, near, span=.0007):
    sigma = root(c.run, near-span, near+span)
    assert c.run(sigma-1e-7)*c.run(sigma+1e-7) < 0
    return sigma


def initial(c, sigma, box):
    # Find the harmonic profile, then synthesize real initial data.
    mat, trail, rho, scale = c.run(sigma, True)
    _, singular, vh = np.linalg.svd(mat/scale)
    vector = vh[-1].conj()/scale
    assert singular[-1] < 1e-8 and singular[-2] > 1e-4
    coeff = trail@vector
    extension = (box-c.radius)*c.n
    assert not c.wall
    tail = rho[None, :]**np.arange(1, extension+1)[:, None]*vector[None, :]
    coeff = np.concatenate((coeff, tail)).reshape(-1, 2, len(c.m))
    mirror = coeff[:, :, ::-1].conj()
    # Projection onto a real solution using the larger of its two quadratures.
    coeff = max((coeff+mirror, (coeff-mirror)/1j), key=np.linalg.norm)
    coeff /= np.linalg.norm(coeff[0])
    q = coeff.sum(axis=-1)
    p = (coeff*(sigma+1j*c.m)).sum(axis=-1)
    assert max(np.max(abs(q.imag)), np.max(abs(p.imag))) < 1e-12
    return np.array([q.real.T, p.real.T])


def evolve(c, sigma, box, cycles=1, pulse=False):
    # Direct time-domain propagation with no temporal Fourier projection.
    n = c.n
    x = np.arange(box*n+1)/n
    steps = (12 if pulse else 10)*n
    dt = pi/steps
    start = (np.array([[np.exp(-(x/.6)**2), x*0], [x*0, x*0]])
             if pulse else initial(c, sigma, box))
    q, p = start.copy()
    # Only neglect the known exponentially small potential beyond x=14.
    use = n*14+1
    z = (np.sin if pulse else np.cos)(2*dt*np.arange(steps+1))[:, None]/np.cosh(2*x[None, :use])
    s = 4*z*(1-z*z)/(1+z*z)**2
    v = 2*s+c.kappa*8*z*z/(1+z*z)**2

    def acc(j):
        a = -2*q
        a[:, 1:] += q[:, :-1]
        a[:, :-1] += q[:, 1:]
        a[:, 0] += q[:, 1]
        a[:, -1] += q[:, -2]
        a *= n*n
        a[1] -= 4*q[1]
        a[0, :use] -= v[j]*q[0, :use]+s[j]*q[1, :use]
        a[1, :use] -= s[j]*q[0, :use]
        return a

    def norm(y):
        q, p = y[:, :, :12*n+1]
        return np.sqrt((q*q+p*p).sum()+n*n*(np.diff(q)**2).sum())

    mult = exp(sigma*pi)*(1 if c.periodic else -1)
    signal = np.linalg.norm(start[:, :, :n+1])
    record = []
    for count in range(1, cycles+1):
        p += .5*dt*acc(0)
        for j in range(1, steps+1):
            q += dt*p
            p += (dt if j < steps else .5*dt)*acc(j)
        if pulse:
            record.append(q[0, 0])
    if pulse:
        return np.array(record)
    final = np.stack([q, p])
    residual = norm(final-mult**cycles*start)/(abs(mult)**cycles*norm(start))
    gain = np.linalg.norm(final[:, :, :n+1])/signal
    return residual, gain


def report():
    print("Even spatial sector, decaying exterior. Kappa, sign, growth, multiplier.")
    for g, neg, pos in [(0,.116,.064), (.5,.1914,.031), (1,.162,.0188),
                        (1.5,.0805,.0128), (1.8,.0152,.0105), (2,None,.00932)]:
        for pp, near in [(False,neg), (True,pos)]:
            if near is None:
                continue
            c = Shoot(g, 32, 8, 8, pp)
            r = find(c, near, .0015)
            print(f"{g:.1f}  {'+' if pp else '-'}  {r:.7f}  {(1 if pp else -1)*exp(pi*r):+.7f}")
    print("Convergence. Kappa n R H sigma, one-period relative residual if evaluated.")
    for g, pp, near in [(0,False,.116), (2,True,.00932)]:
        values = []
        for n, rad, harmonics in [(32,8,12), (64,8,12), (128,8,12),
                                  (64,6,12), (64,9,12), (64,8,6), (64,8,14)]:
            c = Shoot(g, n, rad, harmonics, pp)
            r = find(c, near)
            values.append(r)
            label = "-"
            if len(values) <= 3:
                error, _ = evolve(c, r, 32)
                assert error < .00012
                if n == 128:
                    assert error < .000012
                label = f"{error:.6f}"
            print(f"{g}  {n:3}  {rad}  {harmonics:2}  {r:.8f}  {label}")
        assert 3.8 < (values[0]-values[1])/(values[1]-values[2]) < 4.2
        assert abs(values[1]-values[-1]) < 1e-8
        assert abs(values[1]-values[4]) < 5e-8
        c = Shoot(g, 24, 8, 12, pp)
        r = find(c, near)
        err, gain = evolve(c, r, 112, 24)
        assert err < .01
        print(f"24 periods: predicted norm gain {exp(24*pi*r):.3f}, observed {gain:.3f}, relative residual {err:.5f}")
    print("Kappa 2 positive branch. Reflecting wall radius vs growth.")
    for wall, near in [(48,.0078), (96,.00994), (192,.00928), (384,.00931), (None,.00932)]:
        c = Shoot(2,24,7,6,True,wall)
        print(f"{str(wall):>4}  {find(c, near):.7f}")
    print("Kappa 2 original pulse. n and centre r at periods 24, 36, 72, 120, 180. Late slope.")
    for n in (8,16,32):
        c = Shoot(2,n,7,6,True)
        seq = evolve(c, .00932, 620, 180, True)
        slope = log(abs(seq[179]/seq[155]))/(24*pi)
        assert .0092 < slope < .0097 and seq[23] > 0 > seq[71] > seq[179]
        print(f"{n:2}",*(f"{seq[j-1]:+.6f}" for j in [24,36,72,120,180]), f"{slope:.7f}")


if __name__ == "__main__":
    report()
