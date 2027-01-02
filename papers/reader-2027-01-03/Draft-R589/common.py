"""Independent intercept and loop checks. Python 3.11 + NumPy only."""
from math import cos, sin, sqrt, pi, atanh, log
from fractions import Fraction as Q
import numpy as np

rng = np.random.default_rng(589301)


def ray(gauge, drift, displacement):
    """Intersect the receiver line with the front by order bisection."""
    lo, hi = 0., 1.
    def after(t):
        return t >= gauge(displacement + t * drift)
    assert gauge(drift) < 1
    while not after(hi):
        hi *= 2
        assert hi < 2**20
    for _ in range(60):
        mid = (lo + hi) / 2
        if after(mid):
            hi = mid
        else:
            lo = mid
    return hi


def delta(f, v, x):
    return ray(f, v, x) - ray(f, v, -x)


def triangle(f, v, x, y):
    return delta(f, v, x) + delta(f, v, y) - delta(f, v, x+y)


def mixed(f, g, v, x):
    return delta(f, v, x) - delta(g, v, x)


def ell(A):
    return lambda x: sqrt(x @ A @ x)


def mixed_check():
    # Single-clock pair tests and quantitative bound, tied to no axis convention.
    count = 0
    for d in range(2, 6):
        for _ in range(6):
            R, S = rng.normal(size=(2,d,d))
            A, B = R.T@R + np.eye(d), S.T@S + np.eye(d)
            f, g = ell(A), ell(B)
            V = np.linalg.qr(rng.normal(size=(d,d)))[0]
            V = np.array([v * rng.uniform(.1, .85) / max(f(v),g(v)) for v in V])
            for v in V:
                for x in V:
                    gap = mixed(f, g, v, x)
                    diag = mixed(f, g, v, v)
                    expect = 2 * (v@A@x/(1-v@A@v) - v@B@x/(1-v@B@v))
                    assert abs(gap-expect) < 1.e-11
                    assert abs(v@(A-B)@x) <= (abs(gap)+abs(diag))/2+1.e-11
                    count += 1
    print(f'{count} mixed legs in dimensions 2 to 5 agree with the row bound')
    # A hidden transverse speed. v=(0,1/4), x=(0,1).
    first = Q(4,3)+Q(4,3)
    second = Q(4,1)+Q(4,5)
    A, B = np.eye(2), np.diag([1.,4.])
    f, g = ell(A), ell(B)
    h, u = np.eye(2)
    assert abs(mixed(f,g,h/4,u)) < 1.e-12
    assert abs(mixed(f,g,u/4,u)-float(first-second)) < 1.e-12
    print(f'Mixed return times {first} vs {second}, absolute gap {second-first}')


def split():
    # Two shared drift directions, two transverse coordinates, skew synchronization.
    C = np.array([[1.,.18], [.18,1.3]])
    b = np.array([.05,-.04,.08,.06])
    P = np.array([[1.,-.1,.2,.3], [0.,1.,.2,.3], [0.,0.,1.,.3], [0.,0.,0.,1.]])
    def f(x, expo):
        y = P @ x
        return sqrt(y[:2]@C@y[:2] + (sum(abs(y[2:])**expo))**(2/expo)) + b@x
    F = lambda x: f(x,1)
    G = lambda x: f(x,4)
    # t_sync = t - b.x. Both physical velocities lie along the shared plane.
    maxerr = 0.
    count = 0
    for v in (np.zeros(4), np.array([.3,.11,0.,0.]),np.array([-.26,.23,0.,0.])):
        for _ in range(12):
            x, y = rng.normal(size=(2,4))
            for res in (mixed(F,G,v,x), triangle(F,v,x,y), triangle(G,v,x,y)):
                maxerr = max(maxerr,abs(res))
                assert abs(res)<1.e-11
                count += 1
    print(f'{count} mixed and triangular split-body ties, including resynchronization, error < 1e-11')
    # Along the third direction loops generally fail.
    v = np.array([0.,0.,.23,0.])
    failures = 0
    for _ in range(50):
        x,y = rng.normal(size=(2,4))
        failures += abs(mixed(F,G,v,x)) > 1.e-5
    print(f'Extra transverse drift separates the two families in {failures}/50 mixed tests')
    assert failures > 40


def square():
    # F is a square gauge on velocities. At v=(1/3,0), x=(1,0), y=(0,1),
    # T(x)-T(-x)=3/4, T(y)-T(-y)=0, T(x+y)-T(-x-y)=1/2.
    f = lambda x: max(abs(x))
    x,y = np.eye(2)
    gap = triangle(f,x/3,x,y)
    assert abs(gap-.25)<1.e-12
    print(f'Square front moving triangle gap {gap:.6f}')


def periodic():
    # Boundary profile in the t=1 section. Use direct cone membership.
    freq, eps = 2*pi/log(3), .02
    assert eps*(1+freq**2)<1
    def height(x):
        if abs(x)>=1:
            return 0.
        return sqrt(1-x*x)*(1+eps*cos(freq*atanh(x)))
    def intercept(v, x):
        lo, hi = 0., 32.
        def inside(t):
            r = x[0]/t+v
            return abs(r)<=1 and abs(x[1])<=t*height(r)
        assert inside(hi)
        for _ in range(60):
            t = (lo+hi)/2
            if inside(t):
                hi=t
            else:
                lo=t
        return hi
    def diff(v, x):
        return intercept(v,x)-intercept(v,-x)
    def gap(v,x,y):
        return diff(v,x)+diff(v,y)-diff(v,x+y)
    trials = rng.normal(size=(120,2,2))
    for v in [0.,.5,.8]: # factors 1,3,9
        assert max(abs(gap(v,x,y)) for x,y in trials)<1.e-11
    g = gap(1/3, *np.eye(2))
    assert abs(g)>1.e-3
    print('Periodic profile passes 360 triangles at factors 1, 3, 9 to 1e-11')
    print(f'Factor 2 breaks the tie, signed triangle gap {g:.6f}')


def finite_spoof():
    x,y=np.eye(2)
    vs = [np.zeros(2),x/3,y/3]
    pairs=rng.normal(size=(10,2,2))
    f = ell(np.eye(2))
    points = []
    for v in vs:
        for a,b in pairs:
            for r in (a,-a,b,-b,a+b,-a-b):
                points.append(v+r/ray(f,v,r))
    points = np.array(points)
    # Clip a pair of opposite caps, preserving every sampled boundary point.
    angles = np.sort(np.arctan2(points[:,1],points[:,0]) % pi)
    angles = np.r_[angles,angles[0]+pi]
    j = np.argmax(np.diff(angles))
    mid = (angles[j]+angles[j+1])/2
    u = np.array([cos(mid),sin(mid)])
    h = (1+max(abs(points@u)))/2
    assert .999999999999>h>0
    clipped = lambda r: max(f(r), abs(r@u)/h)
    assert max(abs(triangle(clipped,v,a,b)) for v in vs for a,b in pairs) < 1.e-11
    assert clipped(u)>f(u)+1.e-12
    # Aim an untested leg at the concealed cap.
    v = x/3
    gap = triangle(clipped,v,u-v,y)
    assert abs(gap)>1.e-10
    print(f'Clipped disk ties on 30 sampled triangles, targeted gap {gap:.9f}')


def bracket():
    # Exact nonsmooth test with unknown off-axis rates. Coordinate labels have F(e_i)<=1.
    d = 3
    E = np.eye(d)
    delta_v = .01
    x_start = rng.normal(size=(24,d))
    X = np.concatenate((x_start/np.abs(x_start).sum(axis=1)[:,None], E))
    for f in (lambda x: sum(abs(x)), lambda x:max(abs(x)),
              lambda x:sum(x**4)**.25, lambda x:sqrt(x@x)):
        L = np.array([[delta(f, delta_v*u, z)/delta_v for z in E] for u in E])
        for x in X:
            worst = 0.
            low, high = [], []
            for u in E:
                v = delta_v * u
                for sign in (-1,1):
                    y = x + sign*v
                    endpoint = delta(f, v, y)/delta_v
                    (high if sign==1 else low).append(endpoint)
                    for k in range(1,d):
                        worst = max(worst,abs(triangle(f,v, y[:k]@E[:k],y[k]*E[k])))
            low,high = np.array(low),np.array(high)
            assert np.all(low <= high + 1.e-10)
            assert sum(np.minimum(x*low,x*high)) <= 2*f(x)**2 + 1.e-10
            assert sum(np.maximum(x*low,x*high)) >= 2*f(x)**2 - 1.e-10
            error = abs(f(x)**2 - x@L@x/2)
            assert error <= delta_v/(1-delta_v**2)+(d-1)*worst/(2*delta_v)+1.e-10
    print('108 finite quadratic bounds passed including cube and octahedron')
    delta_v, eps, rho = .005, 2.5e-5, .0005
    B = delta_v/(1-delta_v**2)+d*eps/(2*delta_v)
    net = 2*rho*(1+1/(1-delta_v))
    print(f'Hypothetical d=3 simultaneous tolerance, common form bound {B+net:.6f}')
    print(f'Hypothetical reconstructed form bound {4*B+net:.6f}')


def echo():
    # Displacement at departure is v_j-v_i. Each arrival time multiplies by (1+delay).
    V = np.array([[0.,0.,0.],[.45,0.,0.],[0.,-.25,0.],[0.,0.,.55],[.4,.32,.36]])
    f = ell(np.eye(3))
    R = np.array([[(1+ray(f,w,w-v))*(1+ray(f,v,v-w)) for w in V] for v in V])
    def gram(r):
        return (np.sqrt(r)+1/np.sqrt(r))/2
    B = 1-V@V.T
    d = np.sqrt(np.diag(B))
    assert np.max(np.abs(gram(R)-B/np.outer(d,d)))<1.e-11
    spec = np.linalg.eigvalsh(gram(R))
    assert spec[2]<-1.e-4 and spec[4]>1 and abs(spec[3])<1.e-11
    R[0,1] *= 1.02
    R[1,0] *= 1.02
    changed = min(abs(np.linalg.eigvalsh(gram(R))))
    assert changed>1.e-5
    print(f'Five echoes, smallest singular value < 1e-11, after 2% pair change {changed:.8f}')


if __name__=='__main__':
    mixed_check()
    split()
    square()
    periodic()
    finite_spoof()
    bracket()
    echo()
