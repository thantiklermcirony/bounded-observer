"""Integer certificates for the rotor infimum in Cost.md."""
from fractions import Fraction as F

# Pivot, trial coefficient and spectral grids. Values stored in units 1/S.
S = 10**30
N = 64


def pivots(t, lam):
    """Positive downward-rounded Schur pivots, or None on failure."""
    b = (N+1)**2*S - lam - t
    if b <= 0:
        return None
    square = t*t
    d = [0]*(N+1)
    for j in range(N, 0, -1):
        # Python // on the negative term rounds the pivot down.
        b = j*j*S - lam + (-square)//(4*b)
        if b <= 0:
            return None
        d[j] = b
    d[0] = -lam + (-square)//(2*b)
    return d if d[0] > 0 else None


def trial(t):
    lo, hi = -t, 0
    while hi-lo > 1:
        mid = (lo+hi)//2
        if pivots(t, mid) is None:
            hi = mid
        else:
            lo = mid
    d = pivots(t, lo)
    assert d is not None
    # Approximate the positive half of an even ground state.
    a = [S]
    for j in range(1, N+1):
        a.append((t*a[-1])//(2*d[j]))
    norm = a[0]**2 + 2*sum(x*x for x in a[1:])
    vis = F(2*sum(x*y for x,y in zip(a,a[1:])), norm)
    cost = F(2*sum((j*x)**2 for j,x in enumerate(a)), norm)
    return lo, vis, cost


def bound(v):
    # Search only generates candidates. Validity never uses monotonicity
    # of rounded visibility or an assumption on the minimizing t.
    lo, hi = 0, 2000*S
    while hi-lo > 1:
        t = (lo+hi)//2
        if trial(t)[1] < v:
            lo = t
        else:
            hi = t
    t = hi
    lam, achieved, upper = trial(t)
    assert min(pivots(t, lam)) > 0 and t >= 0 and achieved >= v
    lower = (lam + t*v)/S
    return t, lam, achieved, lower, upper


def gaussian(v):
    z = (1-v)/(1+v)
    m = 40
    a = 2*sum(z**(2*j+1)/(2*j+1) for j in range(m))
    b = a + 2*z**(2*m+1)/((2*m+1)*(1-z*z))
    return 1/(8*b), 1/(8*a)


def bracket(lo, hi, digits=18):
    scale = 10**digits
    def fmt(integer):
        q,r = divmod(integer, scale)
        return f"{q}.{r:0{digits}d}"
    return "[" + fmt(lo*scale//1) + ", " + fmt(-((-hi*scale)//1)) + "]"


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    print("N =", N, " S =", S)
    for v in (F(1,2), F(3,4), F(9,10), F(99,100)):
        t, lam, achieved, lower, upper = bound(v)
        gl, gu = gaussian(v)
        assert 0 < lower <= upper < gl <= gu
        assert upper-lower < F(1,10**22)
        print("\nv =", v)
        print("  t*S =", t, " lambda*S =", lam)
        print("  feasible overlap", bracket(achieved, achieved, 24))
        print("  K", bracket(lower, upper))
        print("  squeezed", bracket(gl, gu))
        print("  saving (%)", bracket(100*(1-upper/gl), 100*(1-lower/gu), 12))
