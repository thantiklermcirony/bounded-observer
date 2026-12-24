"""R78 terminal chapter. Run python -B check.py with NumPy and assertions on."""
from fractions import Fraction as F
from math import cos, hypot, isqrt, pi, sqrt

import numpy as np

if not __debug__:
    raise RuntimeError("Please enable assertions.")

K = sqrt(2)
I = np.eye(2)
X = np.diag([1., -1.])
Z = np.array([[0., 1.], [1., 0.]])
Y = -1j * Z @ X


def close(x, y):
    np.testing.assert_allclose(x, y, atol=2e-11, rtol=2e-11)


def budget(L):
    x, y, z, w = L
    p = x*x + np.r_[y[1:]**2, 0]
    close(p, w*w + np.r_[0, z[:-1]**2])
    close([y[0], z[-1], sum(p)], [0, 0, 1])
    assert np.min(L) >= 0
    return p


def scores(L):
    x, y, z, w = L
    return x@z + y@w, x@y + z@w, (x@x + w@w - y@y - z@z)/2


def ladder(N, t, flat=False):
    """Support optimizer for R + t*v. N counts energy steps."""
    assert N >= 1 and t >= 0 and (not flat or t == 0)
    s = hypot(1, t)
    m = N//2
    odd = N % 2
    size = m+1 if odd else N+1
    A = np.diag(np.full(size-1, .5), 1)
    A += A.T.copy()
    A[m, m] = (t+s)/2 if odd else t
    vals, columns = np.linalg.eigh(A)
    mu = vals[-1]
    u = abs(columns[:, -1])
    if odd:
        u = np.r_[u, u[::-1]]/K
    else:
        u = (u+u[::-1])/2
        u /= np.linalg.norm(u)
    # cos(phase) and sin(phase) split each column by the final sign.
    c = np.zeros(N+2)
    c[m+1:] = 1
    if odd:
        c[m+1] = sqrt((1+t/s)/2)
    if flat:
        c[1:-1] = 1/K
    d = np.sqrt(1-c*c)
    x, y = u*c[1:], np.r_[0., u[:-1]*d[1:-1]]
    L = np.array([x, y, y[::-1], x[::-1]])
    close(budget(L), u*u)
    R, W, v = scores(L)
    close(R+t*v, mu)
    if t == 0:
        close(R, cos(pi/(N+2)))
    if not flat:
        close(v, u[m]**2 * (1+odd*t/s))
        if m:
            ratios = u[:m]/u[1:m+1]
            close(u[1:m+1], 2*mu*u[:m]-np.r_[0, u[:m-1]])
            assert max(ratios)*(max(ratios)+2*t) < 1+1e-9
        if odd:
            a, b = c[m+1], d[m+1]
            close(W, 2*(a*(u[m-1] if m else 0)*u[m]+b*u[m]**2))
        else:
            close(W, 2*u[m-1]*u[m])
    return mu, L


def minimax(N):
    lo, hi = 0., 4.
    if N <= 2:
        return 0., ladder(N, 0.)[1]
    for _ in range(60):
        t = (lo+hi)/2
        mu, L = ladder(N, t)
        R, W, v = scores(L)
        if R > K*v:
            lo = t
        else:
            hi = t
    close(v, mu/(K+t))
    close(R, K*v)
    return t, L


def meter(L, angle):
    """Check all signed operators and random phase flips in both locations."""
    x, y, z, w = L
    R, W, v = scores(L)
    dim = len(x)
    V = np.zeros((2, dim, 2, 2), complex)
    phase = np.exp(1j*angle)
    V[0, :, 0, 0] = x
    V[1, :, 1, 0] = phase*y
    V[0, :, 1, 1] = phase*z
    V[1, :, 0, 1] = w
    H = np.arange(dim)[None, :] + np.array([[1], [0]])
    p = budget(L)
    for k in range(dim+1):
        sector = V[H == k].reshape(-1, 2)
        close(sector.conj().T@sector, np.diag([
            p[k-1] if k else 0., p[k] if k < dim else 0.]))
    V = V.reshape(-1, 2)

    def read(A, B=Z):
        return V.conj().T @ np.kron(A, np.kron(np.eye(dim), B)) @ V

    c, s = phase.real, phase.imag
    close(read(I), R*c*Z)
    close(read(X), R*s*Y)
    close(read(Z), W*c*I)
    close(read(Y), -W*s*X)
    close(read(X, I), v*X)
    for sign in [-1, 1]:
        for end in [-1, 1]:
            close(read((I+end*X)/2, (I+sign*Z)/2),
                  (I+end*v*X+sign*R*c*Z+sign*end*R*s*Y)/4)

    def dephase(A, strength):
        return ((1+strength)*A+(1-strength)*X@A@X)/2

    r = min(R, W)
    for A in (I, X, Y, Z):
        equal = dephase(read(dephase(A, r/W)), r/R)
        close(equal, r*(c*(Z@A+A@Z)-1j*s*(Z@A-A@Z))/2)
        # Complete dephasing of output hides any write signal from this test.
        close(read(dephase(A, 0)), read(A) if A is I or A is X else 0)


def random_check():
    rng = np.random.default_rng(7803)
    count = 0
    for N in range(1, 16):
        for t in (0., .125, .5, 1., 2.):
            bound, _ = ladder(N, t)
            for _ in range(20):
                u = np.sqrt(rng.dirichlet(np.ones(N+1)))
                xi = np.r_[rng.random(N), 1.]
                eta = np.r_[0., rng.random(N)]
                L = np.array([u*np.sqrt(xi), np.r_[0., u[:-1]*np.sqrt(1-xi[:-1])],
                              np.r_[u[1:]*np.sqrt(eta[1:]), 0.], u*np.sqrt(1-eta)])
                budget(L)
                R, W, v = scores(L)
                assert R+t*v <= bound+1e-12
                sym = np.sqrt((L*L+L[::-1, ::-1]**2)/2)
                budget(sym)
                displacement(sym)
                RR, WW, vv = scores(sym)
                close(v, vv)
                assert RR+1e-12 >= R and WW+1e-12 >= W
                count += 1
    print(f"Arbitrary squared profiles, support and reflection checks passed for {count} draws.")


def displacement(L):
    x, y, z, w = L
    N = len(x)-1
    R, W, v = scores(L)
    k = sqrt(max(0., 1-v*v))
    if k < 1e-7:
        return
    h = np.arange(N+1)-N/2
    e, f = (x*x)@h/(x@x), (y*y)@h/(y@y)
    close((1+v)*e+(1-v)*f, 1-v)
    assert (e+f)**2 <= N*N*(1-(R/k)**2)+1e-9
    assert (e-f)**2 <= N*N*(1-(W/k)**2)+1e-9
    if v >= 0:
        assert (1-v)**2 <= N*N*(1+v)**2*(1-(min(R,W)/k)**2)+1e-8


def rates():
    for N in range(2, 32):
        m = N//2
        c = cos(pi/(N+2))
        target = c/sqrt(2+c*c)
        u = sqrt(2/(N+2))*np.sin(pi*np.arange(1, N+2)/(N+2))
        x, y = u*sqrt((1+target)/2), np.r_[0., u[:-1]*sqrt((1-target)/2)]
        x[-1] = u[-1]
        L = np.array([x, y, y[::-1], x[::-1]])
        budget(L)
        displacement(L)
        R, W, v = scores(L)
        close(R, K*target)
        assert R <= W+1e-12 and v >= target-1e-12
        assert N*N*(1-3*target*target) > 1/98
        if N < 12:
            meter(L, pi/4)
        rho = sqrt(2-sqrt(3))
        u = rho**abs(np.arange(2*m+1)-m)
        u /= np.linalg.norm(u)
        P = u[m]**2
        close(u[1:]@u[:-1], K*P*(1-rho**(2*m)))
        assert P > 1/sqrt(3)
        if N < 20:
            t, A = minimax(N)
            R, W, v = scores(A)
            assert min(R/K, v) >= P*(1-rho**(2*m))-1e-12
            mu, _ = ladder(N, 1/K)
            assert min(R/K, v) <= mu/(K+1/K)+1e-12
            deficit = 1/sqrt(3)-mu/(K+1/K)
            assert deficit >= rho**(2*m+1)*(1-rho*rho)**2/(3*K)-1e-12
    print("Sine and geometric resource constructions checked for 2 through 31 steps.")


def three():
    for m in (.05, .3, .49, .4999, .5):
        ceiling = sqrt(.5-m*m)
        t = sqrt(1-4*m*m)/(K*m)
        mu, L = ladder(2, t)
        R, W, v = scores(L)
        close([R, W, v, mu], [K*m, K*m, (1+sqrt(1-4*m*m))/2, (t+hypot(t, K))/2])
        for a, b in ((m, ceiling), (ceiling, m)):
            close(hypot(a, b), 1/K)
            meter(ladder(2, 0)[1], np.arctan2(b, a))
    print("Three levels, sharp retention and gain endpoints checked at five floors.")


def exact_terminal():
    # Positive root in [0.44, 0.45], strictly decreasing polynomial there.
    def poly(u):
        return (1-u*u)**4-2*u*u

    def tau(u):
        return 1/(2*u)-u/(1-u*u)

    def retention(u):
        return 1/(1+2*(u/(1-u*u))**2*(1+u*u))

    l, h = F(44, 100), F(45, 100)
    assert poly(l) > 0 > poly(h)
    for _ in range(65):
        x = (l+h)/2
        if poly(x) > 0:
            l = x
        else:
            h = x
    assert tau(h) > 0 and poly(l) > 0 > poly(h)
    low, high = F(566586576252, 10**12), F(566586576253, 10**12)
    assert low < retention(h) < retention(l) < high
    print("Exact five-level terminal minimax bracket (0.566586576252, 0.566586576253).")
    return low, high


def leading_minors(D):
    """Fraction-free elimination. Each pivot is the next leading minor."""
    M = [row.copy() for row in D]
    n = len(M)
    last = 1
    pivots = []
    for k in range(n):
        pivot = M[k][k]
        assert pivot > 0
        pivots.append(pivot)
        for i in range(k+1, n):
            for j in range(k+1, n):
                M[i][j], rem = divmod(pivot*M[i][j]-M[i][k]*M[k][j], last)
                assert rem == 0
        last = pivot
    return pivots


def exact_universal():
    S = 10**14
    xx = [72338611947, 5970988032799, 47330500531421, 20870216504665, 3926454287736]
    yy = [0, 3854115675789, 15019055368886, 2836504089737, 119826897020]
    p = [xx[j]+(yy[j+1] if j < 4 else 0) for j in range(5)]
    assert p == p[::-1] and sum(p) == S and min(xx+yy) >= 0 and yy[0] == 0
    lo, hi = 56340995937000, 56340995937200
    R = 2*sum(isqrt(xx[i]*yy[4-i]) for i in range(5))
    W = 2*sum(isqrt(xx[i]*yy[i]) for i in range(5))
    V = sum(xx)-sum(yy)
    assert min(R, W)**2 > 2*lo**2 and V > lo
    print(f"Five-level primal scaled floors R >= {R}, W >= {W}, v = {V} over {S}.")
    a, b, c = 43909941871293, 7399308183705, 27437762697030
    d, e = 27610621786099, 7305831084088
    assert 2*(a+b)**2 >= (S-c)**2 and min(a, b, c) > 0
    g = [d, e, 0, -e, -d]
    D = [[0]*9 for _ in range(9)]
    for i in range(5):
        D[i][i] = hi-c+g[i]
    for j in range(1, 5):
        k = 4+j
        D[k][k] = hi+c+g[j-1]
        for l, weight in [(4-j, a), (j, b)]:
            D[l][k] -= weight
            D[k][l] -= weight
    pivots = leading_minors(D)
    print("Positive leading minors of the integer dual, decimal lengths", [len(str(x)) for x in pivots])
    print("Exact five-level universal minimax bracket (0.563409959370, 0.563409959372).")
    x, y = np.sqrt(np.array([xx, yy])/S)
    meter(np.array([x, y, y[::-1], x[::-1]]), pi/4)
    return F(lo, S), F(hi, S)


if __name__ == "__main__":
    print("N counts steps. Data at terminal minimax. R and W precede any phase randomization.")
    print(" N      tau          v          R          W          q")
    for n in [1, 2, 3, 4, 5, 6, 9, 12, 17]:
        t, L = minimax(n)
        R, W, v = scores(L)
        print(f"{n:2} {t:10.7f} {v:10.7f} {R:10.7f} {W:10.7f} {min(v,R/K):10.7f}")
    for n in range(1, 18):
        _, L = ladder(n, 0, flat=True)
        R, W, v = scores(L)
        assert W >= R-1e-12
        meter(L, .371)
        for t in [.025, .1, .8, 1., 2.]:
            mu, L = ladder(n, t)
            R, W, v = scores(L)
            if n >= 4:
                assert W < R-1e-10
            else:
                assert W >= R-1e-12
            meter(L, pi/4)
            if (n, t) == (4, 1.):
                close((mu-1)*(4*mu**2-1), 2*mu)
                print(f"Five-level tau=1 terminal support {mu:.12f}, R={R:.9f}, W={W:.9f}.")
    print("Finite isometries, four effects, four signed operators and dephasing controls passed.")
    # An alternative objective can remove the equal-priority gap.
    mu, L = ladder(4, 0., flat=True)
    R, W, v = scores(L)
    close(budget(L), np.array([1., 3., 4., 3., 1.])/12)
    close([R, v], [sqrt(3)/2, 1/12])
    assert W >= R and 10*v > R/K
    meter(L, pi/4)
    close(min(R/K, 10*v), mu/K)
    print("Five levels, min(a,b,10v): both tasks attain sqrt(3/8).")
    random_check()
    rates()
    three()
    l1, h1 = exact_terminal()
    l2, h2 = exact_universal()
    assert l1-h2 >= F(317661688, 10**11) and h1-l2 < F(317661689, 10**11)
    print("Strict minimax separation lies in (0.00317661688, 0.00317661689).")
