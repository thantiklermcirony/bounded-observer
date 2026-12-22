"""Exact spherical product checks and a positive lower bound on all pair responses.
Python 3.9 or later. No network, random draws, or external packages.
"""
from fractions import Fraction as F
from math import isqrt, factorial, comb

C = F('0.00034124')
A = F('0.00080594')
Y = 10600
H2 = 4 / (C * Y)
DEG = 64
SCALE = 10**240
PREC = 10**40


def endpoints(scale):
    """Intervals for R=sqrt(10) and log R=atanh(9/11)."""
    a = isqrt(10 * scale**2)
    n = 1500
    p, q = 9, 11
    lo = 0
    for i in range(n):
        lo += (scale*p) // (q*(2*i+1))
        p *= 81
        q *= 121
    assert scale*p*121 < q*(2*n+1)*40    # remaining geometric tail < 1/scale
    return (F(a,scale), F(a+1,scale)), (F(lo,scale), F(lo+n+1,scale))


def integral_moments(deg, scale):
    """Bounds times scale on int_1^R (x-1)^i * (x^-9 - R^-5 x^-4) dx."""
    (r0,r1),(l0,l1) = endpoints(scale)
    inv0,inv1 = r0/1000,r1/1000
    def endpoint(k,r,l,inv):
        if k == 8:
            return l - (1-inv)/5
        if k == 3:
            return (1-inv)/5 - inv*l
        s,t = divmod(k-8, 2)
        y = F(10)**s * (r if t else 1)
        return (y-1)/(k-8) - (y-inv)/(k-3)
    table = []
    for k in range(4*deg+11):
        vals = [endpoint(k,r,l,inv)*scale
                for r in (r0,r1) for l in (l0,l1) for inv in (inv0,inv1)]
        table.append((min(vals)//1, -(max(vals)//-1)))
    out = []
    while table:
        out.append(table[0])
        table = [(c-b,d-a) for (a,b),(c,d) in zip(table,table[1:])]
    assert all(0 < l <= h for l,h in out)
    return out


def kernel_coeffs(deg, prec):
    """Lower power coefficients at scale prec in u=(b/15)^2,v=(c/15)^2."""
    mom = integral_moments(deg, SCALE)
    # Store P_i in increasing powers of (x-1), with integer coefficients.
    def poly(i):
        d = (2*i+3)*(2*i+5)
        g = 3*(2*i+5)
        return [d, 2*d, d+g, g, 3], d
    def coeff(i,j):
        pi,di = poly(i)
        pj,dj = poly(j)
        k = i+j
        s = sum(x*y*mom[2*k+2+a+b][k%2] for a,x in enumerate(pi)
                for b,y in enumerate(pj))
        return (F(6,5)*H2 * (-225*H2)**k *
                F(s*prec,SCALE*di*dj*factorial(2*i+1)*factorial(2*j+1))) // 1
    return [[coeff(i,j) for i in range(deg+1)] for j in range(deg+1)]


def transform(rows):
    """Change to Bernstein form along one axis and transpose. Round down."""
    n = len(rows)-1
    b = [comb(n,i) for i in range(n+1)]
    return [[sum(row[j]*comb(k,j)//b[j] for j in range(k+1))
             for row in rows] for k in range(n+1)]


def positivity():
    # Prime is d/dx here. F_j'' - (4/x)F_j' = F_{j-1}.
    # Check coefficients of x F_j'' - 4 F_j' = x F_{j-1} in powers of x-1.
    prev = {}
    for j in range(DEG+1):
        g, h = 2*j+3, 2*j+5
        p = [1, 2, 1+F(3,g), F(3,g), F(3,g*h)]
        f = {2*j+1+k: F(t, factorial(2*j+1)) for k,t in enumerate(p)}
        for k in range(2*j+7):
            assert ((k+1)*(k+2)*f.get(k+2,0)+(k+1)*(k-4)*f.get(k+1,0)
                    == prev.get(k,0)+prev.get(k-1,0))
        prev = f
    assert H2 < F('1.052')**2 and 10 < F('3.17')**2
    assert 15*F('1.052')*F('2.17') < 35
    (r0,r1),(_,log_hi) = endpoints(SCALE)
    assert 2*log_hi < F("2.31")
    assert 9 - F(4,3)*(1-r0**-3) + F(1,4)*(1-r1**-4) < 8
    assert 3*35**(2*DEG+2) * 10**20 < factorial(2*DEG+3)
    # Unit-square tensor Bernstein coefficients, with outward rounding.
    matrix = transform(transform(kernel_coeffs(DEG,PREC)))
    lower = min(map(min,matrix))
    assert lower > 1586*(PREC//10**7)
    print("Bernstein coefficients checked:", (DEG+1)**2)
    print("Minimum lower bound, rounded down in units 1e-12:",lower*10**12//PREC)
    # Transfer errors on the entire interval Y >= y >= 1060.
    eps = F('4.4e-7')
    assert A/(C*1060**3) < F('2e-9')
    e = 8*eps + F('2e-9')
    assert H2*e**2/(4*(1-e)**3) < F('2e-6')**2
    assert F(9) - 4*(F('3.16')-1) + F('2.31') < 3
    assert F('3.16')**2 < 10
    assert (F('0.54')/F('2.5'))**2*8 < F('.374') < F('.612')**2
    assert F('2e-6')**2*3 < F('3.5e-6')**2
    assert F('.6')*2*F('.612')*F('3.5e-6') < F('2.6e-6')
    err = F('.374') * (F('.00009') + F('1e-8')) + F('2.6e-6') + F('1e-18')
    assert F('.0001586') - err > F('.00012')
    print("For all allowed pairs, response / (b_n b_m) > 0.00012 at y=1060.")


def ell(n):
    return n*(n+2)


def channels(n,m):
    return range(abs(n-m),n+m+1,2)


def weight(n,m,j):
    return F(j+1,(n+1)*(m+1)) if j in channels(n,m) else F(0)


def coupling(n,m,j):
    """B divided by sqrt(ell_n ell_m), rational in the log-volume convention."""
    assert j in channels(n,m)
    a,b = ell(n),ell(m)
    g = (a+b-ell(j))//2
    return F(9*g*g + 2*(a*b-3*a-3*b)*g - 3*a*b, a*b*(a-3)*(b-3))


def jet(n,m,j):
    """Initial quartic time coefficient, with common v_i^2/(12 e_i a_i^4) removed."""
    return coupling(n,m,j)*ell(n)*ell(m)


def power(p):
    return {j:sum(2*pn*pm*weight(n,m,j)*jet(n,m,j)**2
                  for n,pn in p.items() for m,pm in p.items()
                  if j in channels(n,m)) for j in range(1,2*max(p)+1)}


def sqrt_q(x):
    q = F(isqrt(x.numerator),isqrt(x.denominator))
    assert q*q==x
    return q


def invert(s):
    N = max(i for i,q in s.items() if q)//2
    p = {N:sqrt_q(s[2*N]/(2*weight(N,N,2*N)*jet(N,N,2*N)**2))}
    for j in range(N-1,1,-1):
        rem = s[N+j]-power(p)[N+j]
        p[j] = rem/(4*p[N]*weight(N,j,N+j)*jet(N,j,N+j)**2)
    return {n:q for n,q in p.items() if q}


def zonal(n):
    # Coefficients in t=cos(angle), normalized to 1 at t=1.
    return {n-2*i: F((-1)**i*2**(n-2*i)*comb(n-i,i),n+1)
            for i in range(n//2+1)}


def sphere(e):
    """Probability integral of x_0^e0 ... x_3^e3 on S^3."""
    if any(i%2 for i in e):
        return F(0)
    q = F(1)
    for i in e:
        for a in range(1,i,2):
            q *= a
    for a in range(4,4+sum(e),2):
        q /= a
    return q


def mono(*idx):
    return tuple(idx.count(i) for i in range(4))


def basis():
    """Unnormalized orthogonal bases in the embedding coordinates."""
    for i in range(4):
        for j in range(i):
            yield 2,{mono(i,j):1}
        if i:
            yield 2,{**{mono(j,j):1 for j in range(i)},mono(i,i):-i}
        j,k,l = [a for a in range(4) if a != i]
        yield 3,{mono(j,k,l):1}
        yield 3,{mono(i,j,j):1,mono(i,k,k):-1}
        yield 3,{mono(i,j,j):1,mono(i,k,k):1,mono(i,l,l):-2}
        yield 3,{mono(i,j,j):1,mono(i,k,k):1,mono(i,l,l):1,mono(i,i,i):-1}


def integrate(f,g,k=0):
    return sum(a*b*sphere(tuple(x+y+z for x,y,z in zip(i,j,mono(*([0]*k)))))
               for i,a in f.items() for j,b in g.items())


def check_wick():
    p = {2:F(1,3),3:F(2,5)}
    data = [(n,f,p[n]/((n+1)**2*integrate(f,f))) for n,f in basis()]
    assert len(data)==25
    for i,(n,f,v) in enumerate(data):
        assert all(integrate(f,g)==0 for _,g,_ in data[:i])
    for n in p:
        assert sum(v*f.get((n,0,0,0),0)**2 for i,f,v in data if i==n)==p[n]
    total = power(p)
    print("Exact test. Input p2=1/3, p3=2/5. Initial time jet, common scale removed.")
    for j in range(7):
        value = F(0)
        weights = {}
        for n,f,v in data:
            for m,g,u in data:
                if (n+m-j)%2 or j>n+m:
                    continue
                proj = (j+1)**2 * sum(h*integrate(f,g,k) for k,h in zonal(j).items())
                if j not in channels(n,m):
                    assert proj==0
                    continue
                weights[n,m] = weights.get((n,m),0)+v*u*proj**2
                value += 2*v*u*(jet(n,m,j)*proj)**2
        for (n,m),v in weights.items():
            assert v==p[n]*p[m]*weight(n,m,j)
        if j:
            assert value==total[j] and value>0
            print("degree",j,"variance",value)
        else:
            assert value==sum(2*q*q*jet(n,n,0)**2/(n+1)**2 for n,q in p.items())
            print("Product monopole test only, excluded from response:",value)
    for v in (p,{2:F(5,7),5:F(1,5),7:F(11,13)}):
        s = power(v)
        assert invert(s)==v and bool(s[1])==(3 in v)
    print("Orthogonal-basis Wick sums, monopole removal and two inversions passed.")


def check_geometry():
    assert ell(47433)<=225*10**7<ell(47434)
    for n in range(2,24):
        for m in range(n,24):
            js = channels(n,m)
            assert sum(weight(n,m,j) for j in js)==1
            assert all(coupling(n,m,j) for j in js)
            a,b = ell(n),ell(m)
            assert sum(weight(n,m,j)*coupling(n,m,j)**2*a*b for j in js)==(
                    F(4,3)+F(36,5*(a-3)*(b-3)))
            if n==m:
                assert coupling(n,n,0)==F(2,a-3)
            if m==n+1:
                assert coupling(n,m,1)==F(2*(n*(n+3)+3),a*b)
    print("Product multiplicities and derivative multipliers passed through degree 23.")


if __name__=="__main__":
    check_geometry()
    check_wick()
    positivity()
