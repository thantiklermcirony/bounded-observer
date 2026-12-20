"""Operational.md. Deterministic design checks, standard library only."""
from fractions import Fraction as Q
from math import factorial, isqrt, sqrt, pi, sin, asin
from cmath import exp

if not __debug__:
    raise SystemExit("Run with assertions enabled.")


def roots(x):
    scale = 10**12
    low = isqrt(x.numerator*scale**2 // x.denominator)
    return Q(low,scale), Q(low+1,scale)


k0 = Q(811,1000)**2
y_sin = (k0/2-Q(9,1000))/(1-k0)
x = pi/6
y = asin(float(y_sin))


def design():
    # Conservative finite-pointer errors. Compare vectors after the common phase.
    w, modes = Q(1,10**5), 10**12
    tail = 102/(3*modes*w/4)**2
    trunc = (2+12/w)*tail
    path_err = Q(26,100000)
    assert 8*Q(22,7)*w + trunc < path_err
    assert 6*Q(22,7)*w + trunc < Q(2,10000)
    # Six percentage-point tails for K, two for the mean kick difference.
    def exp_upper_minus(a):
        return 1/sum(a**j/factorial(j) for j in range(40))
    n = 50_000
    rad = Q(8,1000)
    zero = Q(11,100000)
    failure = 8*exp_upper_minus(2*n*rad*rad)+4*exp_upper_minus(n*zero)
    assert failure < Q(3,100)
    L, H = Q(6447,10000), Q(6713,10000)
    p = Q(116,10**6)
    assert Q(653,1000)-rad-path_err >= L
    assert Q(663,1000)+rad+path_err <= H
    assert (roots(zero)[1]+path_err)**2 < p
    # For u=p/Kmin and a total angle up to 4 asin sqrt(u),
    # cos >= 1-8u and |sin| <= 4 sqrt(u).
    sxlo, sxhi = roots(Q(3,4))
    cylo, cyhi = roots(1-y_sin**2)
    sylo, syhi = 2*y_sin*cylo,2*y_sin*cyhi
    syabs = abs(1-2*y_sin**2)
    def bounds(low, high, absc, k):
        u = p/k
        assert u < Q(1,100)
        return low*(1-8*u)-absc*4*roots(u)[1], high+absc*4*roots(u)[1]
    xp, xq = bounds(sxlo,sxhi,Q(1,2),L)
    yp, yq = bounds(sylo,syhi,syabs,1-H)
    lo, hi = L*xp-(1-L)*yq, H*xq-(1-H)*yp
    assert lo > Q(283,1000) and hi < Q(400,1000)
    m, q = 4*roots(p)[1], 2*roots(p)[1]/y_sin
    d = roots(L-m*m)[0]
    initial = d-m*q/d
    later = (roots(L)[0]*(1-8*p/L) - roots(1-L)[1]*4*roots(p/L)[1]
             - m*(m+q)/d)
    assert initial > Q(80,100) and later > Q(76,100)
    print("Design only. No measured records.")
    print("Ideal sum weight %.6f, reciprocal response at tick two %.9f" %
          (k0, float(k0)*sin(2*x)-float(1-k0)*sin(2*y)))
    print("Joint failure ceiling < .03. Numerical bound %.10f" % failure)
    print("Conservative reciprocal interval, approximate endpoints %.9f %.9f" % (lo,hi))
    print("Constructed input, contrast lower estimates %.9f %.9f" % (initial,later))


    # Predeclared alternative with at most 100 events per adjacent setting.
    ev = Q(28,10000)
    failure2 = 8*exp_upper_minus(2*n*rad*rad)+4*exp_upper_minus(n*(ev-Q(100,n))**2/(2*ev))
    assert failure2 < Q(27,1000)
    p = Q(283,100000)
    assert (roots(ev)[1]+path_err)**2 < p
    xp, xq = bounds(sxlo,sxhi,Q(1,2),L)
    yp, yq = bounds(sylo,syhi,syabs,1-H)
    lo2,hi2 = L*xp-(1-L)*yq, H*xq-(1-H)*yp
    assert lo2 > Q(118,1000) and hi2 < Q(558,1000)
    print("100-count option. Failure bound %.9f. Interval %.8f %.8f" % (failure2,lo2,hi2))


def dot(a,b):
    return sum(u.conjugate()*v for u,v in zip(a,b))


def rotate(v,z):
    return [z*t for t in v]


def closure(n=2):
    # Two finite unitary completions with identical records through n.
    r = Q(9997,10_000)
    t = sqrt(1-r*r)
    z = [[1.]+[0.]*n]
    for j in range(n):
        nextz = rotate(z[-1],float(r))
        nextz[j+1] += t
        z.append(nextz)
    gram = [[dot(b,c) for c in z] for b in z]
    assert all(abs(gram[i][j]-float(r**abs(i-j))) < 1e-12
               for i in range(n+1) for j in range(n+1))
    # Right and left end innovations. Column and image lists are bases.
    zr = [(b-r*a)/t for a,b in zip(z[-2],z[-1])]
    zl = [(a-r*b)/t for a,b in zip(z[0],z[1])]
    starts = z[:-1]+[zr]
    mass = (1+r)/(1+r+n*(1-r))
    v = [sqrt(mass)] + [sqrt(mass)*(1-float(r))/t]*n
    assert abs(dot(v,v)-1)<1e-12
    for sign in (1,-1):
        ends = z[1:]+[rotate(zl,sign)]
        assert all(abs(dot(starts[i],starts[j])-dot(ends[i],ends[j]))<1e-10
                   for i in range(n+1) for j in range(n+1))
        assert all(abs(dot(v,b)-dot(v,c))<1e-10 for b,c in zip(starts[:-1],ends[:-1]))
        mismatch = abs(dot(v,zr)-dot(v,ends[-1]))
        assert (mismatch<1e-10) == (sign==1)
        final = [float(r)*a+sign*t*b for a,b in zip(z[-1],zl)]
        future = r**(n+1)+sign*(1-r*r)
        assert abs(dot(z[0],final)-float(future))<1e-12
    assert k0*(1-r)/2 < Q(116,10**6)
    print("Through %d ticks both completions agree. At tick %d the rotated" % (n,n+1))
    print("autocorrelations differ by %.9f. Target line weights %.9f and zero." %
          (2*(1-r*r),mass))


def paths():
    # Explicit four-history path summation with local Fourier measurements.
    for angle in (x,y):
        for sign in (1,-1):
            k = float(k0)
            a,b = sqrt(k),sqrt(1-k)
            records = [(a,b),(a,-b),(a*exp(1j*x),b*exp(1j*y)),(a*exp(1j*x),-b*exp(1j*y))]
            c = [-exp(1j*angle),-sign*exp(1j*angle),1,sign]
            total, p = 0.,0.
            for i in range(4):
                for j in range(4):
                    prob = sum(abs(sum(c[h]*records[h][d]*exp(2j*pi*(i+j)*h/4)
                                       for h in range(4))/8)**2 for d in range(2))
                    total += prob
                    if (i+j)%4==0:
                        p += prob
            assert abs(total-1)<1e-12
            expected = (k if sign==1 else 1-k)*sin(((x if sign==1 else y)-angle)/2)**2
            assert abs(p-expected)<1e-12
    print("Local Fourier comparison checked for four phase and sign choices.")


if __name__=='__main__':
    design()
    paths()
    closure()
    closure(12)
