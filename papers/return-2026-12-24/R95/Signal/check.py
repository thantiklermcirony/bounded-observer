"""First-order proper-time signal. Python 3 and NumPy. Set L=1, divide out 4GM/c²."""
from math import sqrt

import numpy as np

I = np.eye(3)
ETA = np.diag([-1., 1., 1., 1.])
X, W = np.polynomial.legendre.leggauss(12)


def unit(v):
    return np.array(v)/np.linalg.norm(v)


def integrate(f, a, b):
    pts = a+(X+1)*((b-a)/2)
    return np.tensordot(W*(b-a)/2, f(pts), axes=1)


def decay(i, j):
    E, F = i/25, j/25
    ct = 1-(E+F-15/32)/(E*F)
    assert abs(ct) < 1
    p, q = np.array([E, 0., 0.]), F*np.array([ct, sqrt(1-ct**2), 0.])
    four = np.array([np.r_[E, p], np.r_[F, q], np.r_[1-E-F, -p-q], [1., 0., 0., 0.]])
    assert np.max(abs(four[:3].sum(0)-four[3])) < 1.e-14
    return four


class Event:
    def __init__(self, i, j):
        self.P = decay(i, j)
        self.mass2 = np.array([0., 0., 1/16, 1.])
        assert np.max(abs(np.diag(self.P@ETA@self.P.T)+self.mass2)) < 2.e-15
        self.sign = np.array([1., 1., 1., -1.])
        self.E, self.p = self.P[:, 0], self.P[:, 1:]
        # Trace-unreverse, lower both indices. Subtract the continuing parent.
        down = self.P@ETA
        self.kernels = (down[:, :, None]*down[:, None, :] +
                        self.mass2[:, None, None]*ETA/2)*self.sign[:, None, None]

    def sky(self, n):
        nu = self.E-self.p@n
        assert min(nu) > 0
        jumps = self.P.T@((self.sign/nu)[:, None]*self.P)
        assert max(abs(np.r_[-1., n]@jumps)) < 1.e-12
        proj = I-np.outer(n, n)
        H = proj@jumps[1:, 1:]@proj
        H -= np.trace(H)*proj/2
        assert np.linalg.norm(H@n) < 1.e-12 and abs(np.trace(H)) < 1.e-12
        assert max(abs(np.linalg.eigvalsh(H))) <= 15/32+1.e-12
        return H

    def post(self, t, x, derivative=False):
        """Smooth coefficient of the post-front step, with optional grad h00."""
        t, x = np.atleast_1d(t), np.atleast_2d(x)
        A = t[:, None]*self.E-x@self.p.T
        r = np.linalg.norm(x, axis=1)
        D = np.sqrt(A*A-((t-r)*(t+r))[:, None]*self.mass2)
        D[:, 3] = r
        h = np.einsum("ij,jkl->ikl", 1/D, self.kernels)
        if not derivative:
            return h
        numerator = A[:, :, None]*self.p-x[:, None, :]*self.mass2[:, None]
        grad = np.einsum("ij,ijk,j->ik", 1/D**3, numerator, self.kernels[:, 0, 0])
        return h, grad

    def shift(self, T, x):
        """Free endpoint with identical pre-front initial data."""
        r = np.linalg.norm(x)
        if T <= r:
            return np.zeros(3)

        def integrand(t):
            f, grad = self.post(t, x, True)
            return (T-t[:, None])*grad/2-f[:, 0, 1:]

        front = -(T-r)*(x/r)*self.post(r, x)[0, 0, 0]/2
        return front+integrate(integrand, r, T)

    def path(self, start, x, b):
        """Integrate along one light segment after clipping to the future cone."""
        if start+1 <= np.linalg.norm(x+b):
            return 0.
        r = np.linalg.norm(x)
        lo = 0. if start >= r else (r-start)*(r+start)/(2*(start-x@b))
        assert 0. <= lo <= 1.+1.e-12
        k = np.r_[1., b]

        def integrand(s):
            return k@self.post(start+s, x+s[:, None]*b)@k

        return integrate(integrand, lo, 1.)

    def radar(self, R, n, b, u):
        # Return R times the fractional timing residual, normalized by 4GM/c².
        A, B = R*n, R*n+b
        T = R+u
        motion = b@(2*self.shift(T-1, B)-self.shift(T-2, A)-self.shift(T, A))
        light = self.path(T-2, A, b)+self.path(T-1, B, -b)
        clock = integrate(lambda t: self.post(t, A)[:, 0, 0], max(R, T-2), T) if u > 0 else 0.
        return R*(motion+(light-clock)/2)/2

    def window(self, R, n, b, lo, hi):
        # Split integration at the exact reception times of all three front crossings.
        corners = [0., 1+np.linalg.norm(R*n+b)-R, 2.]
        edges = [lo]+[v for v in corners if lo < v < hi]+[hi]
        f = lambda ts: np.array([self.radar(R, n, b, u) for u in ts])
        return sum(integrate(f, a, z) for a, z in zip(edges, edges[1:]))/(hi-lo)


def avg_ramp(lo, hi, length):
    def integral(t):
        if t <= 0:
            return 0.
        if t >= length:
            return t-length/2
        return t*t/(2*length)
    return (integral(hi)-integral(lo))/(hi-lo)


def plane(H, n, b, lo, hi):
    d = 1+n@b
    return (b@H@b)/4*(avg_ramp(lo, hi, d)+avg_ramp(lo-d, hi-d, 2-d))


def gauge():
    # Add a pure coordinate change with arbitrary temporal and spatial components.
    rng = np.random.default_rng(9503)
    for _ in range(48):
        b, x = unit(rng.normal(size=3)), rng.normal(size=4)
        k, v = rng.normal(size=(2, 4))
        out, back = np.r_[1., b], np.r_[1., -b]
        y, z = x+out, x+out+back

        def null(point, direction):
            def integrand(s):
                return -2*(k@direction)*(direction@ETA@v)*np.cos(point@k+s*(k@direction))
            return integrate(integrand, 0, 1)

        light = null(x, out)+null(y, back)
        motion = (b@v[1:])*(2*np.sin(y@k)-np.sin(x@k)-np.sin(z@k))
        clock = integrate(lambda s: 2*v[0]*k[0]*np.cos(x@k+s*k[0]), 0, 2)
        assert abs(motion+(light-clock)/2) < 1.e-12
    print("PASS 48 pure gauges cancel with both endpoint motion and the local clock.")


def main():
    gauge()
    rng = np.random.default_rng(2026)
    for i in range(6, 10):
        for j in range(i, 10):
            event = Event(i, j)
            for _ in range(60):
                n, b = (unit(v) for v in rng.normal(size=(2, 3)))
                H = event.sky(n)
                assert abs(plane(H, n, b, 2., 3.)-b@H@b/2) < 1.e-13
                assert plane(H, n, b, -3., -1.) == 0.
    print("PASS 600 sky samples, conservation, Ward identity, TT, cap and plateau.")
    event = Event(6, 9)
    n = unit([1., 2., 3.])
    H = event.sky(n)
    arms = [unit([2., -1., 0.]), unit([1., 0., 1.]), unit([-3., -1., 1.])]
    windows = [(-.8, -.2), (-.2, .8), (.35, 1.6), (1.5, 2.3), (2.2, 3.1)]
    # Independent gradient and retarded-denominator checks for the exact field.
    x, t = 19*n, 21.
    _, analytic = event.post(t, x, True)
    for axis, expected in zip(I, analytic[0]):
        fd = (event.post(t, x+1.e-4*axis)-event.post(t, x-1.e-4*axis))/(2.e-4)
        assert abs(fd[0, 0, 0]-expected) < 1.e-11
    for E, p, m2 in zip(event.E, event.p, event.mass2):
        A, B = E*t-p@x, t*t-x@x
        D = sqrt(A*A-m2*B)
        birth = E*B/(A+D)
        sep = x-birth*p/E
        assert abs(t-birth-np.linalg.norm(sep)) < 1.e-12
        assert abs(D-E*(t-birth)+p@sep) < 1.e-12
    print("PASS exact retarded distances and post-front gradient.")
    theory = np.array([[plane(H, n, b, *w) for w in windows] for b in arms])
    print("First arm, normalized plane averages:", " ".join(f"{v:.7f}" for v in theory[0]))
    previous = None
    for R in [32, 128, 512, 2048]:
        computed = np.array([[event.window(R, n, b, *w) for w in windows] for b in arms])
        residual = np.max(abs(computed-theory))
        assert max(abs(computed[:, 0])) == 0.
        if previous is not None:
            assert residual < previous/3.5, (residual, previous)
        print(f"R/L={R:4d}  worst normalized residual={residual:.7f}, R/L times residual={R*residual:.6f}")
        previous = residual
    assert previous < .003
    print("PASS 60 finite-distance windows vs plane limit for the (6,9) event.")


if __name__ == "__main__":
    main()
