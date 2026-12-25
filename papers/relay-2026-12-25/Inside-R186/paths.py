"""R186 Paths. Rational square-root bounds and exact finite path tests."""
from cmath import exp
from fractions import Fraction as Q
from math import isqrt, pi, sin, sqrt


def root_bounds(x):
    scale = 10**32
    n = isqrt(x.numerator*scale**2//x.denominator)
    lo, hi = Q(n, scale), Q(n+1, scale)
    assert lo**2 <= x < hi**2
    return lo, hi


def check_continuum():
    def g_bounds(t):
        a, b = root_bounds(1+t)
        c, d = root_bounds(1+2*t)
        return 2*a-1-d, 2*b-1-c

    def h_bounds(t):
        a, b = root_bounds(1+t)
        c, d = root_bounds(1+2*t)
        e, f = g_bounds(t)
        return t*(1/b-1/c)-f, t*(1/a-1/d)-e

    lo, hi = Q("3.43910910685"), Q("3.43910910686")
    assert h_bounds(lo)[0] > 0 and h_bounds(hi)[1] < 0
    # g is increasing. The ratio bound needs no numerical optimization.
    assert Q("0.05917554286") < g_bounds(lo)[0]/(2*hi)
    assert g_bounds(hi)[1]/(2*lo) < Q("0.05917554287")
    print("3.43910910685 < t_star < 3.43910910686")
    print("0.05917554286 < free error / F'(0) < 0.05917554287")
    print("0.11835108572 < empty-patch error / F'(0) < 0.11835108574")


def grid(nx, ny, anchored, wa=1, wb=1):
    # Exactly rational grid data. A rounded shape tests the path algorithm,
    # independently of the continuum square-root interval bounds above.
    scale = 10**7
    f = [Q(isqrt((1+j)*scale**2), scale)-1 for j in range(nx+ny+1)]
    curve = [2*f[j+1]-f[j]-f[j+2] for j in range(nx+ny-1)]
    assert all(x > 0 for x in curve)
    assert all(x > y for x, y in zip(curve, curve[1:]))
    points = [(i, j) for i in range(nx+1) for j in range(ny+1)]
    corners = f[0]+f[nx]+f[ny]+f[nx+ny]
    residual = [f[i+j]-(f[i]+f[i+ny]+f[j]+f[nx+j])/2+corners/4
                for i,j in points]
    assert max(map(abs, residual)) == (f[nx]+f[ny]-f[nx+ny])/4
    # Tolerance pair = (wa,wb) times the smallest feasible common multiplier.
    factor = 1 if anchored else 2
    bound, side = max(((f[i]+f[j]-f[i+j])/(factor*(wa*i+wb*j)), (i, j))
                      for i,j in points if i*j)

    def solve(tol):
        edges = []
        for u in points:
            i, j = u
            if i < nx:
                v = (i+1, j)
                e = 0 if anchored and j == 0 else wa*tol
                edges.extend([(u, v, e), (v, u, e)])
            if j < ny:
                v = (i, j+1)
                d = f[i+j+1]-f[i+j]
                e = 0 if anchored and i == 0 else wb*tol
                edges.extend([(u, v, d+e), (v, u, -d+e)])
        # Bellman-Ford from a zero-cost super-source at every vertex.
        dist = {p: Q(0) for p in points}
        for _ in points:
            changed = False
            for u, v, cost in edges:
                if dist[v] > dist[u]+cost:
                    dist[v] = dist[u]+cost
                    changed = True
            if not changed:
                return {p: dist[p]-dist[0,0] for p in points}
        return None  # A negative cycle.

    b = solve(bound)
    assert b is not None and solve(bound-Q(1,10**14)) is None
    a = {(i,j): f[i+j]-b[i,j] for i,j in points}
    # Check every interval, not only neighboring points.
    errors = []
    for i,j in points:
        assert a[i,j]+b[i,j] == f[i+j]
        if anchored:
            assert a[0,j] == b[i,0] == 0
        for s in range(i+1, nx+1):
            errors.append(abs((a[s,j]-a[i,j])-(f[s+j]-f[i+j]))/((s-i)*wa))
        for t in range(j+1, ny+1):
            errors.append(abs((b[i,t]-b[i,j])-(f[i+t]-f[i+j]))/((t-j)*wb))
    assert max(errors) == bound
    regime = "empty" if anchored else "free "
    print(f"{regime} {nx}x{ny} weights {wa},{wb}  "
          f"critical sides {side}  exact multiplier {bound}")


def phase_test():
    # Binary gaps. Units m = c = hbar = 1.
    f = [sqrt(1+i)-1 for i in range(3)]
    mixed = f[2]-2*f[1]
    duration = pi/abs(mixed)
    for fraction in [0, 0.125, 0.5, 0.8, 1]:
        wrong_way = []
        for i in (0, 1):
            for j in (0, 1):
                a = f[i]+fraction*i*j*mixed
                b = f[j]+(1-fraction)*i*j*mixed
                assert abs(a+b-f[i+j]) < 1e-14
                assert abs(exp(-1j*a*duration)*exp(-1j*b*duration)-
                           exp(-1j*duration*f[i+j])) < 5e-14
        for share in (fraction, 1-fraction):
            z = exp(-1j*share*mixed*duration)
            # Pure qubit trace distance from the unshifted equal superposition.
            wrong_way.append(sqrt(max(0, 1-abs((1+z)/2)**2)))
        assert max(wrong_way) >= sin(pi/4)-1e-14
        if fraction == 0.5:
            assert abs(max(wrong_way)-sin(pi/4)) < 1e-14
    print("Mixed phase pi, minimum worst single-leg trace distance = sin(pi/4).")
    # Coherently copy the labels to separate flags, then condition jointly.
    data = [1/2]*4
    phase = [exp(-1j*duration*f[k]) for k in (0,1,1,2)]
    flag = [z.conjugate()/2 for z in phase]
    post = [x*y.conjugate() for x, y in zip(data,flag)]
    assert abs(sum(abs(z)**2 for z in post)-0.25) < 1e-14
    assert max(abs(2*z-x*u) for z,x,u in zip(post,data,phase)) < 1e-14
    assert abs(8*abs(post[0]*post[3]-post[1]*post[2])-1) < 1e-13
    print("Joint flag filter probability 1/4, conditional concurrence 1.")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled.")
    check_continuum()
    for args in [(2,2,1,1), (8,8,1,1), (6,4,2,1), (4,7,1,3)]:
        nx, ny, wa, wb = args
        for anchored in (False, True):
            grid(nx, ny, anchored, wa, wb)
    print("All grids attain the bound. Lowering each by 1e-14 fails.")
    phase_test()
    print("PASS")
