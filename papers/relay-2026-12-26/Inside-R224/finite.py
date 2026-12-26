"""R224. Synthetic polynomial and spectral checks. No external input."""
from fractions import Fraction as F
from math import prod
import mpmath as p
import numpy as np

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")
p.mp.dps = 100
mp = p.mpf
fmt = lambda v: p.nstr(v, 7)
third = mp(1)/3
tf = lambda q: (q**(-3)-q)/4


def witness(n, two, h=mp(".5")):
    if two:
        s = n-1
        S = [3*k+j for k in range(n) for j in range(2)]
    else:
        s = n
        S = sorted(set(i+3*k for k in range(n+1) for i in range(k+1)))
    m = len(S)
    assert m == (2*n if two else max(3, 4*n-2))
    kappa = max(S)-m+1
    q = [1+h*p.cospi(mp(i)/(m-1)) for i in range(m)]
    z = []
    for x in q:
        roots = p.polyroots([1, 4*tf(x), 0, 0, -1], maxsteps=500, extraprec=80)
        u = max(roots, key=p.im)
        assert p.im(u) > 0 and abs(tf(u)-tf(x)) < mp("1e-80")
        z.append(u)
    V = p.matrix([[x**(j-3*s) for j in S] for x in q])
    W = p.matrix([[x**(j-3*s) for j in S] for x in z])
    A = W*(V**-1)
    assert p.norm(A*V-W, p.inf) < mp("1e-50")
    C = [(1+((x-p.re(u))/p.im(u))**2)**(mp(n-1)/2)/p.im(u)
         for x, u in zip(q, z)]
    row = 1/max(C[i]*sum(abs(A[i, j]) for j in range(m)) for i in range(m))
    T = max(abs(tf(q[0])), abs(tf(q[-1])))
    r = (1+4*T)**(-third)
    d = p.sqrt(3)*r/2
    b = 1+h
    R = p.sqrt(1+((b+mp(".5"))/d)**2)
    coarse = 2*d*R**(1-n)*(r/b)**(3*s)*(1-h)**kappa*(h/(2*(1+b)))**(m-1)
    assert 0 < coarse <= row
    return row, coarse


def nodes(mom, k):
    """Radau rule with a fixed zero for the measure with moments mom."""
    G = p.matrix([[mom[i+j+1] for j in range(k)] for i in range(k)])
    b = p.matrix([-mom[i+k+1] for i in range(k)])
    coeffs = list(p.lu_solve(G, b))+[mp(1)]
    interior = sorted(p.polyroots(coeffs[::-1], extraprec=100, maxsteps=500))
    assert all(0 < x < 1 for x in interior)
    u = [mp(0)]+interior
    V = p.matrix([[x**j for x in u] for j in range(k+1)])
    w = list(p.lu_solve(V, p.matrix(mom[:k+1])))
    assert min(w) > 0
    for j in range(2*k+1):
        assert abs(sum(a*x**j for a, x in zip(w, u))-mom[j]) < mp("1e-65")
    return u, w


def unweighted(k):
    mom = [mp(1)]
    for j in range(2*k):
        mom.append(mom[-1]*(third+j)/(1+j))
    u, w = nodes(mom, k)
    K = k*(k+1)
    assert 9*mp(K)/28+mp(6)/7-mp("1e-67") <= 1/u[1] <= 3*mp(K)/4+mp("1e-67")
    return u, w


def matrix(t, u, w, Y=mp(1)):
    H = p.diag([t+w[0]*Y**(-third)]+[-3*t-Y*(1-x)/x for x in u[1:]])
    for i in range(1, len(u)):
        H[i, 0] = H[0, i] = Y**third*p.sqrt(w[i]/u[i])
    return H


def exact(k):
    """Rational nodes give exact moments before numerical diagonalization."""
    N = 2*k+1
    q = [1-F(j, 6*k) for j in range(N)]
    xi = [x**-3-1 for x in q]
    gaps = [prod(x-y for y in xi if x != y) for x in xi]
    mom = [sum((-1)**j*x**(2*k-j)*z/g for x, z, g in zip(xi, q, gaps))
           for j in range(N)]
    cv = lambda x: mp(x.numerator)/x.denominator
    xi = list(map(cv, xi))
    q = list(map(cv, q))
    gaps = list(map(cv, gaps))
    u, w = nodes(list(map(cv, mom)), k)
    w = [v*prod(1+x*a for x in xi) for a, v in zip(u, w)]
    u0, _ = unweighted(k)
    assert u0[1]/(1+max(xi)) <= u[1] <= u0[1]
    for x in q:
        D, V = p.eigsy(matrix(tf(x), u, w))
        assert abs(D[k]-tf(x)-x) < mp("1e-60")
        assert abs(sum(V[0, i]**2 for i in range(k+1))-1) < mp("1e-60")
    # Use P vanishing at all but the first positive quadrature node.
    a = mp("1.15")*u[1]
    coeff = [-(1+a*x)*prod((x+1/v)**2 for v in u[2:])/g
             for x, g in zip(xi, gaps)]
    margin = p.fdot(coeff, q)
    P = prod(1-u[1]/v for v in u[2:])
    cross = w[1]*u[1]*(a-u[1])*P**2/prod(1+x*u[1] for x in xi)
    assert 0 < margin and abs(margin-cross) < mp("1e-60")
    print("n=%d exact matches %d, max detuning %s, ordinate tolerance %s forces >%s" %
          (k+1, N, fmt(1/u[1]-1), fmt(margin/sum(map(abs, coeff))), fmt(1/a-1)))


def uniform(k, floor):
    """Check actual Hermitian matrices on the same line interval as witness."""
    u, w = unweighted(k)
    lo, hi = mp("1.5")**-3, mp(".5")**-3
    Y = p.sqrt(lo*hi)
    v = (hi-Y)/(hi+Y)
    bound = 2*Y**(-third)*(1+v)/(1-v)*v**(2*k+1)
    H0 = np.array(matrix(mp(0), u, w, Y).tolist(), dtype=float)
    B = np.diag([1.]+[-3.]*k)
    D, V = np.linalg.eigh(H0)
    Z = V[0, -1]**2
    err = 0.
    # Include the exact schedule as well as a finer comparison grid.
    for q in np.r_[np.linspace(.5, 1.5, 401), 1+.5*np.cos(np.linspace(0,np.pi,2*k+2))]:
        t = tf(q)
        est = np.linalg.eigvalsh(H0+t*B)[-1]
        err = max(err, abs(est-t-q))
    assert float(floor) <= err+1e-11 and err < float(bound)+1e-11
    derivative = (np.linalg.eigvalsh(H0+1e-5*B)[-1]-
                  np.linalg.eigvalsh(H0-1e-5*B)[-1])/2e-5
    assert abs(derivative-(4*Z-3)) < 1e-7
    print("n=%d sampled uniform error %.7g, other rest weight %.7g" % (k+1,err,1-Z))


def minimax(n):
    """Exact rational bisection of the first singular endpoint table."""
    count = 2*n
    q = [1-F(j,3*(count-1)) for j in range(count)]
    y = [v**-3 for v in q]
    signs = [(-1)**i for i in range(count)]
    gap = min(y[j+1]-y[j] for j in range(1,count-1,2))/2
    assert gap < F(1,2)

    def positive(e):
        x = [2*(y[i]-signs[i]*e)-1 for i in range(count)]
        b = [(q[i]-signs[i]*e)/prod(x[i]-x[j] for j in range(count) if i != j)
             for i in range(count)]
        # No Y^(1/3) in this table. A positive common scalar cancels.
        moments = [(-1)**r*sum(c*t**(count-1-r) for t,c in zip(x,b))
                   for r in range(1,count)]
        H = [[moments[i+j] for j in range(n)] for i in range(n)]
        for i in range(n):
            if H[i][i] <= 0:
                return False
            for j in range(i+1,n):
                for ell in range(i+1,n):
                    H[j][ell] -= H[j][i]*H[i][ell]/H[i][i]
        return True
    lo, hi = F(0), gap
    assert positive(lo)
    for _ in range(82):
        mid = (lo+hi)/2
        if positive(mid):
            lo = mid
        else:
            hi = mid
    assert lo > 0 and hi < gap and positive(lo) and not positive(hi)
    assert hi-lo < F(1,10**20)
    # Reconstruct the attaining pencil at the first singularity numerically.
    cv = lambda x: mp(x.numerator)/x.denominator
    Y = mp(".5")
    r = [cv(v) for v in q]
    t = [tf(v) for v in r]

    def table(e):
        b = [r[i]-signs[i]*e for i in range(count)]
        x = [(b[i]+4*t[i])/Y-1 for i in range(count)]
        g = [prod(x[i]-x[j] for j in range(count) if i != j) for i in range(count)]
        M = [(-1)**l*sum(d*z**(count-1-l)/w for d,z,w in zip(b,x,g))
             for l in range(1,count)]
        A = p.matrix([[M[i+j] for j in range(n)] for i in range(n)])
        return A,M,b,x

    e = p.findroot(lambda v: p.det(table(v)[0]), (cv(lo), cv(hi)),
                   tol=mp("1e-85"), verify=False)
    assert cv(lo) <= e <= cv(hi)
    A,M,b,x = table(e)
    k = n-1
    poly = list(p.lu_solve(A[:k,:k], -A[:k,k]))+[mp(1)]
    u = sorted(p.polyroots(poly[::-1], extraprec=100, maxsteps=500))
    assert all(0 < z < 1 for z in u)
    V = p.matrix([[z**i for z in u] for i in range(k)])
    w = list(p.lu_solve(V,p.matrix(M[:k])))
    assert min(w) > 0
    amp = [d*prod(1+z*a for a in x)/z for d,z in zip(w,u)]
    shift = b[0]-sum(d/(1+z*x[0]) for d,z in zip(amp,u))
    assert shift > 0
    # Independent sign and quadrature tests for the attaining coefficients.
    for j in range(2*k+1):
        assert abs(sum(d*z**j for d,z in zip(w,u))-M[j]) < mp("1e-45")
    rho = [z**(2*k+1)*p.polyval(poly[::-1], -1/z)**2 /
           prod(z-x[j] for j in range(count) if i != j)
           for i,z in enumerate(x)]
    assert all(d*s < 0 for d,s in zip(rho,signs))
    reference = sum(d*(Y*(1+z))**(-third) for d,z in zip(rho,x))
    constant = p.fdot(rho,b)
    assert constant > reference > 0
    assert abs(constant-shift*poly[0]**2) < mp("1e-45")
    # matrix() uses dimensionless measure weights Y^(1/3)*amplitude.
    weights = [v*Y**third for v in [shift]+amp]
    for i in range(count):
        H = matrix(t[i],[mp(0)]+u,weights,Y)
        top = p.eigsy(H,eigvals_only=True)[k]
        assert abs(top-t[i]-b[i]) < mp("1e-45")
    lower = lo*10**20 // 1
    upper = -((-hi)*10**20 // 1)
    assert upper == lower+1
    print("n=%d rational minimax error inside [0.%020d, 0.%020d]" % (n,lower,upper))


if __name__ == "__main__":
    for n in (1, 2, 3, 4, 6, 8):
        full, cf = witness(n, False)
        two, ct = witness(n, True)
        print("n=%d general row/coarse %s %s, two-speed row/coarse %s %s" %
              (n, fmt(full), fmt(cf), fmt(two), fmt(ct)))
        if n > 1:
            exact(n-1)
            uniform(n-1, two)
    for n in (2, 3, 4, 5):
        minimax(n)
    print("All finite checks passed.")
