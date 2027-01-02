"""R584. Second-order reserve controls. No simulations of nature."""
from fractions import Fraction as F
from math import cos, exp, log, pi, sin, sqrt, tan, tanh
import numpy as np


def zero(f, l, r):
    assert f(l) <= 1.e-12 and f(r) >= -1.e-12
    for i in range(64):
        t = (l+r)*.5
        if f(t) >= 0:
            r = t
        else:
            l = t
    return .5*(l+r)


def phase(y):
    return sin(y/2)**2


class Support:
    """Independently recompute an active ladder via stationarity in y."""
    def __init__(self, r, D, m, fixed_p=None):
        self.K = (1-r**(D-1))/(1-r**D)
        self.d = 1+r
        self.m = m
        y0 = zero(lambda y: 1-y/tan(y/2), 1, pi)
        self.y0 = y0
        R = (m-1)/self.K
        self.on = (sqrt(R)+sqrt(R+self.d))**2/4*y0/phase(y0)
        if fixed_p is not None:
            self.b = zero(lambda t: self.action(t)[0]-fixed_p, self.on, 4*self.on)
            p, C, _, _ = self.action(self.b)
            self.h = self.b*p-C
        else:
            self.h = 1.
            def residual(t):
                p, C, _, _ = self.action(t)
                return t*p-C-self.h
            self.b = zero(residual, self.on, 4*self.on)
        b = self.b
        self.p, C, y, a = self.action(b)
        self.y, self.a = y, a
        assert abs(self.h+C-self.p*b) < 1.e-12
        K = self.K
        grad = np.array([2*K*a*(1-a)*sin(y), 4*K*(1-2*a)*phase(y)])
        cross = self.d*K-2*b*K*(1-2*a)*sin(y)
        H = np.array([[-2*b*K*a*(1-a)*cos(y), cross],
                      [cross, 8*b*K*phase(y)]])
        assert np.linalg.eigvalsh(H).min() > 0
        self.g = b*grad@np.linalg.solve(H, grad)
        dp = (self.action(b*1.00001)[0]-self.action(b*.99999)[0])/.00002
        assert abs(dp-self.g) < 1.e-7
        self.s2 = self.p*(1-self.p)
        self.k = 1-2*self.p
        self.A = self.g*self.k*self.k/(2*self.s2)
        self.d0 = 4+abs(self.k)/(1-self.on/self.b)

    def action(self, t):
        def tilt(y):
            return .5*(1-self.d*y/(4*t*phase(y)))
        def crit(y):
            a = tilt(y)
            return self.m-1+self.d*self.K*a-2*t*self.K*a*(1-a)*sin(y)
        y = zero(crit, self.y0, pi)
        a = tilt(y)
        return 4*self.K*a*(1-a)*phase(y), y*(self.m-1+self.d*self.K*a), y, a

    def choose(self, center):
        t = self.b*(1-.5*self.k*exp(-center))
        assert t > self.on
        p, C, y, a = self.action(t)
        # Evaluate cost-p by cancelling the exact stationary linear terms.
        # Direct subtraction at very small tilts loses the second-order residue.
        da, dy = a-self.a, y-self.y
        df = sin(self.y+.5*dy)*sin(.5*dy)
        d2f = .5*sin(self.y)*(sin(dy)-dy)+cos(self.y)*sin(.5*dy)**2
        delta = (self.d*self.K*da*dy/self.b - 4*self.K*(
            self.a*(1-self.a)*d2f+(1-2*self.a)*da*df-da*da*phase(y)))
        assert delta >= -1.e-15 and abs(delta-(C+self.h)/self.b+p)<1.e-13
        return p, delta


def grid(start, T, J):
    edges = np.linspace(start, start+T, J+1)
    return edges, np.logaddexp(edges[1:], edges[:-1])-log(2.)


def menus():
    # Compare equal log widths to exact envelope integration for other centers.
    def area(start, T, centers):
        # Uniform switches satisfy exp(z-c_left)+exp(z-c_right)=2.
        c = np.sort(centers)
        points = log(2.)-np.logaddexp(-c[1:], -c[:-1])
        x = np.clip(np.r_[start,points,start+T], start, start+T)
        prim = lambda z: 2*np.exp(z)-.5*np.exp(2*z)
        return np.sum(prim(np.minimum(log(2.),x[1:]-c))-
                      prim(np.minimum(log(2.),x[:-1]-c)))
    rng = np.random.default_rng(58444)
    count = 0
    for T in (.2, 2., 8., 24.):
        for J in (1, 2, 3, 8, 16):
            target = 2*J*tanh(T/(2*J))
            x,c = grid(0., T, J)
            assert abs(area(0., T, c)-target) < 1.e-12
            for _ in range(100):
                assert area(0., T, rng.uniform(-2,T+2,J)) <= target+1.e-11
                count += 1
    print("Exact-form envelope areas in floating point: 20 optimal cases,", count, "other menus")


def controls(M):
    # Check the one-step conditional potential drift on both sides of p*=1/2.
    T = 16.
    xg, wg = np.polynomial.legendre.leggauss(24)
    r = (xg+1)*.5
    wg = (1-r)*wg/2
    print("p*=%.8f G=%.8f A=%.8f"%(M.p, M.g, M.A))
    print("settings  min x test    largest scaled absolute drift error")
    for J in (1, 3, 12, 64):
        z0 = log(M.d0)
        edges, c = grid(z0, T, J)
        actions = [M.choose(j) for j in c]
        # Integral and profile of the clipped-parabola envelope.
        def env(t):
            a = np.maximum(0, 2*np.exp(t[..., None]-c)-np.exp(2*(t[..., None]-c)))
            return np.max(a, axis=-1)
        worst = 0.
        for z in np.linspace(z0+1.5, z0+T, 403):
            j = min(int((z-z0)*J/T), J-1)
            p, delta = actions[j]
            cost = p+delta
            t = exp(z)
            x = t-M.d0
            y = np.array([cost,cost-1])
            weight = np.array([1-p,p])
            prim = lambda u: 2*exp(u)-.5*exp(2*u)
            integral = 2*j*tanh(.5*T/J) + prim(z-c[j])-prim(edges[j]-c[j])
            w1 = 2*x+M.A*integral
            # Exact first derivative, quadrature of the second-order remainder.
            nxt = t+y[:,None]*r
            second = (2+M.A*env(np.log(nxt))/nxt)@wg
            drift = w1*delta+(weight*y*y)@second
            err = abs(drift-M.s2)*t*t/log(t)
            worst = max(err,worst)
        print("%8d %11.3f %22.7f"%(J,M.d0*(exp(1.5)-1),worst))
        assert worst < 10
    print("Menu fraction at log-range 8, J=1,4,16,64")
    print(" ".join("%.6f"%(J*tanh(4/J)/4) for J in (1,4,16,64)))


def finite():
    # A distinct finite illustration. Reserve units are one quarter of a rebate.
    # Full capacity n+1/32. A premium attempt only at full charge consumes
    # the extra 1/32. On failure both premium and base land at floor n-3.
    M = Support(.5,3,2,.75)
    p, C, y, a = M.action(M.b)
    t = M.K*phase(y)
    alpha = 1/(4*t*(1-2*a)**2)
    assert alpha < 64
    a2 = (1-sqrt(1-(.75+1/256)/t))/2
    extra = M.b/128 - y*M.K*M.d*(a2-a)
    assert 0 < extra < .1 and a < a2 < .5
    print("Two-action illustration, tilt loss factor %.8f, extra count coefficient %.8f"%
          (alpha, extra))

    # Unknown lifetime at reserve 3. For indices i=3,...,n, solve forward
    # for T[i+1]. Index n+1 represents the actual full bank n+1/32.
    def solve(n, top):
        a, c = [F(0)]*3+[F(1)], [F(0)]*4
        for i in range(3,n+1):
            a.append((4*a[i]-a[i-3])/3)
            c.append((4*c[i]-c[i-3]-4)/3)
        # T_full=1/(1-top)+T[n-3]
        v = (1/(1-top)+c[n-3]-c[-1])/(a[-1]-a[n-3])
        q = [h*v+k for h,k in zip(a,c)]
        assert q[-1] == 1+top*q[-1]+(1-top)*q[n-3]
        assert all(q[i]==1+(3*q[i+1]+q[i-3])/4 for i in range(3,n+1))
        return q[-1]
    print("n    base expected rounds   feedback expected rounds   gain")
    for n in (12,48,192,768):
        a = solve(n,F(3,4))
        b = solve(n,F(193,256))
        assert b > a
        print("%3d %23.7f %26.7f %12.7f"%(n,a,b,b-a))


if __name__ == "__main__":
    menus()
    controls(Support(.5, 3, 2))
    controls(Support(.95, 2, 2))
    finite()
    print("PASS")
