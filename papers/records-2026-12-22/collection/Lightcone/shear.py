"""Exact sky multipoles, a shear/redshift consistency test and uniform bounds.

Run with Python 3.9+ and its standard library. No external data or network.
"""
from fractions import Fraction as Q
from math import comb, factorial, isqrt

A = Q('0.00080594')
C = Q('0.00034124')
W = Q('1e-7')
EPS = Q('3e-5')
STEPS = 2**15
SCALE = 10**18


def angular_projection(n, s, c):
    """Covariances on a shell, via polynomial projection in cos(sky angle).

    The two arrays are for Y and (d_radial^2 + ell/3)Y. Unit point variance.
    Differentiate at both radii independently before setting the radii equal.
    """
    assert s*s+c*c == 1
    ell = n*(n+2)
    raw = [Q(0)]*(n+1)
    rr = [Q(0)]*(n+1)
    for j in range(n//2+1):
        k = n-2*j
        u = Q((-1)**j*2**k*comb(n-j,j),n+1)
        for q in range(k+1):
            p = k-q
            a = u*comb(k,q)
            y = c**p*s**q
            d = (Q(ell,3)-p-q-2*p*q)*y
            if p>=2:
                d += p*(p-1)*c**(p-2)*s**(q+2)
            if q>=2:
                d += q*(q-1)*c**(p+2)*s**(q-2)
            raw[q] += a*y*y
            rr[q] += a*d*d

    def odd_even(k):
        v = 1
        for i in range(k,0,-2):
            v *= i
        return v

    def legendre(pol):
        return [sum(pol[q]*Q((2*l+1)*factorial(q),
                              odd_even(q-l)*odd_even(q+l+1))
                    for q in range(l,n+1,2)) for l in range(n+1)]

    return legendre(raw),legendre(rr)


def jet(n,s,c,f,fp,h,hp):
    """Use any wave amplitude and conformal derivative at one event."""
    ell = n*(n+2)
    y,rr = angular_projection(n,s,c)
    assert all(v>=0 for v in y+rr) and sum(y)==1
    r0 = sum(rr)
    r1 = sum(l*(l+1)*a for l,a in enumerate(rr))
    spin = sum((l-1)*l*(l+1)*(l+2)*a/4 for l,a in enumerate(y))
    assert r0==Q(4*ell*(ell-3),45)
    assert r1==(6*c*c+Q(10*ell-66,21)*s*s)*r0
    assert spin==Q(2*ell*(ell-3),15)*s**4
    # Compute angular observations before using a background wave equation.
    v = (3*fp/ell)**2*r0
    u = (3*fp/ell)**2*r1
    g = (2*(f+3*h*fp/ell))**2*spin/s**4
    t = (21*u+(66*s*s-126*c*c)*v)/(10*s*s)
    assert t==ell*v
    fpp = -2*h*fp-ell*f
    fppp = -2*hp*fp-2*h*fpp-ell*fp
    vpp = Q(18,ell**2)*r0*(fpp*fpp+fp*fppp)
    assert 3*g == vpp + (4*hp+2*h*h)*v + 2*t
    return v,u,g,vpp


def check_sky():
    cases = 0
    for n in range(2,16):
        for i in (2,10,250):
            s,c = Q(2*i,i*i+1),Q(i*i-1,i*i+1)
            for f,fp in ((Q(1),Q(0)),(Q(-2,7),Q(3,5))):
                jet(n,s,c,f,fp,Q(13,4),Q(-5,9))
                cases += 1
    s,c = Q(3,5),Q(4,5)
    for n in (0,1):
        y,_ = angular_projection(n,s,c)
        assert all(l<2 or a==0 for l,a in enumerate(y))
    print("Exact sky and radial projections:",cases,"nontrivial jets plus degrees 0,1.")
    v=u=g=vpp=Q(0)
    h,hp=Q(7,3),Q(-2,5)
    for n,p,f,fp in [(2,Q(1,3),Q(-1,5),Q(2,7)),(5,Q(2,3),Q(2,9),Q(-1,3))]:
        a,b,d,e = jet(n,s,c,f,fp,h,hp)
        v += p*a
        u += p*b
        g += p*d
        vpp += p*e
    t = (21*u+(66*s*s-126*c*c)*v)/(10*s*s)
    assert vpp+(4*hp+2*h*h)*v+2*t==3*g
    print("Mixed spectrum 2,5. Unit Y variances before weighting. Synthetic local test.")
    print("V =",v," U =",u," G =",g)
    print("Consistency residual =",3*g-vpp-(4*hp+2*h*h)*v-2*t)
    # Static synchronous strain uses Weyl sum f, no redshift gradient.
    y,_ = angular_projection(2,s,c)
    stat = sum((l-1)*l*(l+1)*(l+2)*a/4 for l,a in enumerate(y))/s**4
    assert 3*stat==16
    print("Static degree-2 unit-amplitude countermodel, 3G minus prediction =",3*stat)


def up_sqrt(num,den):
    r = isqrt((num*SCALE*SCALE)//den)
    return r+1


def upper_time_integral():
    """Right endpoint sum bounding Hcal a^-2 int a^2 d eta."""
    a,c = int(10**8*A),int(10**8*C)
    e = int(EPS*10**5)
    s = sum(up_sqrt((10**5+e)*(a+c)*i**3,
                    (10**5-e)*(c*STEPS**3+a*i**3)) for i in range(1,STEPS+1))
    return Q(s,SCALE*STEPS)


def upper_radius(y):
    """Extend lower limit downwards, then sum decreasing function from left."""
    v = isqrt((STEPS*STEPS*y.denominator)//y.numerator)
    a,c = int(10**8*A),int(10**8*C)
    e = int(EPS*10**5)
    w = int(W*10**8)
    s = sum(up_sqrt(4*w*10**5*STEPS**6,
                    c*(10**5-e)*STEPS**6+a*10**5*i**6) for i in range(v,STEPS))
    return Q(s,SCALE*STEPS)


def upward(q,decimals):
    k = -((-q*10**decimals)//1)
    return f"{k//10**decimals}.{k%10**decimals:0{decimals}d}"


def check_bounds():
    i = upper_time_integral()
    assert i<Q('.534')
    norm = Q(up_sqrt(64,75),SCALE)*(1+3*i)
    print("Standing-wave history integral <=",upward(i,9))
    print("Local rms spin-2 tide / initial rms log-volume <=",upward(norm,8))
    print("1+z    upper radius    upper rms shear / initial rms log-volume")
    for value in ("1.1","1.38","1.5","1.51","1.61","1.75","2","3","1060","10600"):
        y = Q(value)
        x = upper_radius(y)
        ratio = norm*x*x/(6-x*x)
        assert x<Q('.031') and ratio<Q('.000377')
        print(f"{value:>5s}    {upward(x,9)}     {upward(ratio,11)}")
    last = Q(7,4)
    assert max((A/y**2+C*(1+EPS)*y)/W for y in (1,last)) < 108**2
    assert (3*108*(last/10600)**2)**2 < 8*Q('.0000032')**2
    x = upper_radius(last)
    any_velocity = (norm+Q('.0000032'))*x*x/(6-x*x)
    print("Arbitrary initial velocity. Joint norm to rms shear for z<=0.75 <=",
          upward(any_velocity,11))


if __name__=="__main__":
    check_sky()
    check_bounds()
