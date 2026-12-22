"""An arithmetic certificate for the scalar radial-filter exclusion.
The coefficients are witnesses, not unknowns solved during verification.
Run alongside moments.py with Python 3 and assertions enabled.
"""
from fractions import Fraction as F
from math import factorial, isqrt
from moments import (B, DELTA, D, ERROR, N, P, check_pi, sine_table, tilt)

# (number of factor coefficients, 10000*gamma, 10000*v)
CASES = [
    (253, 11020, [
        3675, -5093, -3725, -279, -1729, -1158, 456, -881, 1005, 785,
        418, 2167, 1727, 3166, 3059, 1987, 3716, 2366, 3143, 3977,
        1837, 3596, 5993, -2632, 10000]),
    (336, 11470, [
        4507, -5455, -2310, -3613, -130, -2465, 602, -1310, 848, -1030,
        1501, -391, 1211, 216, 2295, 578, 2076, 952, 2386, 1647,
        2106, 1723, 2919, 2498, 2428, 2463, 2951, 2645, 2648, 3279,
        3097, 3136, 3620, 4985, -3110, 9993])
]
UNIT = 10**68   # rounded cosines
SCALE = 10**72  # integer entries of the trial Cholesky factor
Q = SCALE**2


def local(m):
    """Y_n times D^2, using two copies of each of the five shifts."""
    from moments import T
    sin = sine_table()
    sinc = [D]+[(N*D*sin[n % (2*N)])//(P*n) for n in range(1, B+3)]
    assert all(abs(x) <= D for x in sinc)
    amp = [0]*N
    for j in range(3, B+1):
        v = sinc[j-2]*sinc[j-1]*sinc[j]*sinc[j+1]*sinc[j+2]
        amp[j % N] += (3*tilt(j)*v**2)//(j*T*D**9)
    # Same tail bound as moments.py since the four extra factors have
    # magnitude at most 1. Fractional power and ten sinc errors plus floors.
    assert F(1, 2)*F(N, 3*(B-2))**6 < F(12, 10**6)
    assert F(B*(B+1), 2*10**12) < F(20, 10**6)
    assert F(30*N, 3*D) + F(1, 3*D) + F(1, D) < F(1, 10**12)
    assert F(12+20, 10**6) + B*(F(12, 10**12)+F(31,D)) < ERROR
    return [sum(a*sin[(N//2+2*r*n) % (2*N)] for r, a in enumerate(amp))
            for n in range(m+1)]


def cosine(ell):
    """Return integer c with |c/UNIT - cos(2*pi*ell/N)| < 2/UNIT."""
    def arc(q,n):
        return sum(F((-1)**i, (2*i+1)*q**(2*i+1)) for i in range(n))
    p = 16*arc(5,56)-4*arc(239,19)
    upper = 16*arc(5,57)-4*arc(239,18)
    assert 0 < upper - p < F(1, 4*UNIT)
    x = 2*ell*p/N
    assert 0 < x < F(1,200) and 2*ell < N
    assert x**24 / factorial(24) < F(1,4*UNIT)
    c = sum((-1)**(i//2)*x**i/factorial(i) for i in range(0,24,2))
    assert 0 < c < 1
    return (c.numerator*UNIT)//c.denominator


def gram(gamma, v):
    """First row of rounded Gram matrix, with Q as denominator."""
    t = [2*gamma]+[-x for x in v]
    assert abs(t[0])+2*sum(abs(x) for x in t[1:]) < 100*10000
    coeff = [1,-1]
    for ell in (1,2):
        w = [UNIT,-2*cosine(ell),UNIT]
        nxt = [0]*(len(coeff)+2)
        for i,a in enumerate(coeff):
            for j,b in enumerate(w):
                nxt[i+j] += a*b
        coeff = nxt
    assert sum(abs(a) for a in coeff) <= 32*UNIT**2
    out = []
    for d in range(len(v)+6):
        s = 0
        for i,a in enumerate(coeff):
            for j,b in enumerate(coeff):
                k = abs(d+i-j)
                if k < len(t):
                    s += a*b*t[k]
        out.append(s*Q//(10000*UNIT**4))
    return out


def positive(k,gamma,v):
    """Bound the full row residual of an integer factor L*L^T + epsilon I."""
    a = gram(gamma,v)
    m = k-5
    width = len(a)-1
    epsilon = Q//10**40
    a[0] -= epsilon
    L = [[0]*m for _ in range(m)]
    # Construct a lower triangular banded integer matrix.
    for i in range(m):
        start = max(0,i-width)
        for j in range(start,i+1):
            z = a[i-j]-sum(L[i][l]*L[j][l] for l in range(start,j))
            if i == j:
                assert z > 0
                L[i][i] = isqrt(z)
            else:
                L[i][j] = z//L[j][j]
    # Check the proposed factor directly. Both matrices are banded.
    worst = 0
    for i in range(m):
        err = 0
        for j in range(max(0,i-width),min(m,i+width+1)):
            val = sum(L[i][l]*L[j][l] for l in range(max(0,i-width,j-width),min(i,j)+1))
            err += abs(a[abs(i-j)]-val)
        worst = max(worst,err)
    assert worst < Q//10**50
    assert F(worst+m,Q)+F(64*64*100,UNIT) < F(epsilon,Q)
    return F(worst,Q)


def prove(samples,k,gamma,v):
    m = len(v)
    assert k>m and len(samples)>m
    length = 60 if m==25 else 82
    assert F(2*(m+5)*(P+1),D*N) < F(length,1000)
    trial = [gamma]+[-a for a in v]
    local_value = F(sum(a*b for a,b in zip(trial,samples)),10000*D**2)
    rounding = ERROR*F(sum(abs(t) for t in trial),10000)
    uncertainty = DELTA*F(sum(2*(n+5)*abs(t) for n,t in enumerate(trial)),10000)
    upper = local_value+rounding+uncertainty
    assert upper < 0
    worst = positive(k,gamma,v)
    cutoff = F(2*P*(k-5),N*D)
    r = isqrt((cutoff**2*10**7)//4)
    assert F(4*r*r,10**7) < cutoff**2
    print('m',m,'K',k,'verified rows',k-5)
    print('gram row error %.4g  diagonal margin 1e-40'%float(worst))
    print('local %.8f  rounding %.8f  tolerance %.8f  upper %.8f' %
          tuple(map(float,(local_value,rounding,uncertainty,upper))))
    print('support > %.8f rad  independent radius > %d rulers' %
          ((cutoff*10**8//1)/10**8,r))


if __name__=='__main__':
    if not __debug__:
        raise SystemExit('Verification requires assertions.')
    check_pi()
    y = local(36)
    for case in CASES:
        prove(y,*case)
