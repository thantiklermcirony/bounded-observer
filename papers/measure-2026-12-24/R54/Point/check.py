"""R54, point limit on the 4 x 4 x 4 torus. Python with NumPy, no files read."""
from collections import defaultdict
from fractions import Fraction as Q
from math import comb, factorial, pi, sqrt
import numpy as np

if not __debug__:
    raise RuntimeError("Enable assertions")

N = 1536
P = pi / 2
SCALE = 2*pi*45045/1024


def endpoint_check():
    # Rational bounds for v+2 log(v) from log(v)=2 atanh((v-1)/(v+1)).
    def interval(v):
        t = (v-1)/(v+1)
        low = v+4*sum(t**j/j for j in range(1,32,2))
        return low,low+4*t**33/(33*(1-t*t))

    v0,v1 = (Q(23,10),Q(58,25)),(Q(83,20),Q(104,25))
    for (lo,hi),target in ((v0,4),(v1,7)):
        assert interval(lo)[1]<target<interval(hi)[0]
    for v in (v0[0],v1[1]):
        assert v*((24-2*v)/25)**3 >= 1
    def c6(v):
        return 8*v**4/(v+2)**3
    def m3(v):
        return 8**3*(v+2)**24/v**4
    assert c6(v0[0])>1 and c6(v1[1])<Q(3,2)**6
    assert m3(v0[1])<320000**3 and 2400000**3<m3(v1[0])<m3(v1[1])<2500000**3
    # Uses 3.14 < pi < 22/7 and sqrt(3)/2 < 1.
    n = 10000
    assert Q(2,3)*2400000-320000-Q(7500000000,15000)>700000
    assert 2*Q(628,100)*45045/1024*Q(2,3)/Q(11,7)**5>36
    assert Q(628,100)*Q(n-1,n)**5/(n+1)**2 > Q(6,10**8)
    assert 36*700000**2*Q(6,10**8)>10**6


def coefficient_check():
    # Rational majorant for D = B(B(F)), B(G) = ((v+2)^2 G')'/b.
    # Terms v^(i/3) (v+2)^j f^(r), prime = d/dz.
    def derivative(q):
        out = defaultdict(int)
        for (i,j,r),c in q.items():
            out[i,j-1,r] += i*c
            out[i+3,j-2,r] += 3*j*c
            out[i,j,r+1] += c
        return {key:x for key,x in out.items() if x}

    def B(q):
        tmp = derivative({(i,j+2,r):c for (i,j,r),c in derivative(q).items()})
        return {(i-4,j+3,r):c/2 for (i,j,r),c in tmp.items()}

    def upper(q,s,width):
        # v''>0. Tangent below and secant above, from endpoint brackets.
        lo = Q(23,10)+Q(8,5)*s
        hi = Q(58,25)+Q(46,25)*(s+width)
        u = 2*s+width-1
        # Taylor around midpoint in u. f=u - 3u^3 + 3u^5 - u^7.
        poly = {1:1,3:-3,5:3,7:-1}
        coef = [abs(sum(c*comb(n,i)*u**(n-i) for n,c in poly.items() if n>=i))
                for i in range(8)]
        sup = [2**r*sum(coef[i]*factorial(i)*width**(i-r)/factorial(i-r)
                       for i in range(r,8)) for r in range(6)]
        bound = 0
        for (i,j,r),c in q.items():
            assert (i+2)%3==0 and j>=0
            power = (i+2)//3
            # v^(-1/3) <= (24-2v)/25 by convexity on [2.3,4.2].
            bound += (abs(c)*sup[r]*(hi if power>=0 else lo)**power
                      *((24-2*lo)/25)**2*(hi+2)**j)
        return bound

    D = B(B({(0,1,0):Q(1,24)}))
    val = upper(D,Q(0),Q(0))+upper(D,Q(1),Q(0))
    val += sum(upper(derivative(D),Q(i,128),Q(1,128)) for i in range(128))/128
    assert val < 5*10**9
    return float(val)


def counts(n):
    # Exact signed, ordered shell degeneracies by sums of squares.
    # r2 <= 2(2n+1), r3 <= 2(2n+1)^2, including sign and zero multiplicity.
    assert 4*(2*n+1)<2**15 and 2*(2*n+1)**2<2**31
    x = np.arange(n+1,dtype=np.int32)**2
    stop = n*n+1
    r2 = np.zeros(stop,dtype=np.int16)
    r2[x] = 2
    r2[0] = 1
    for i in x[1:]:
        r2[i] += 2
        r2[i+x[1:np.searchsorted(x,stop-i)]] += 4
    r3 = r2.astype(np.int32)
    r2 *= 2
    for i in x[1:]:
        r3[i:] += r2[:-i]
    assert list(r3[:10])==[1,6,12,8,6,24,24,0,12,30]
    return r3


def run(steps,k):
    s = np.linspace(0.,1.,2*steps+1)
    v = 2+2*s
    for _ in range(6):
        v -= (v+2*np.log(v)-4-3*s)*v/(v+2)
    assert max(abs(v+2*np.log(v)-4-3*s)) < 1e-13
    C = v[0]**(2/3)*sqrt(2/(v[0]+2))
    u = 2*s-1
    F = (v+2)*u*(1-u*u)**3/24
    a = C/(v+2)**2
    b = 2*v**(4/3)/(v+2)**3/C
    g = np.ones_like(k,dtype=complex)
    p = -1j*g
    I = np.zeros_like(g)
    h = 1/steps

    def rhs(i,x,y):
        return k*a[i]*y,-k*b[i]*x,C*b[i]*F[i]*x

    for i in range(0,2*steps,2):
        a1,b1,c1 = rhs(i,g,p)
        a2,b2,c2 = rhs(i+1,g+h/2*a1,p+h/2*b1)
        a3,b3,c3 = rhs(i+1,g+h/2*a2,p+h/2*b2)
        a4,b4,c4 = rhs(i+2,g+h*a3,p+h*b3)
        g += h/6*(a1+2*a2+2*a3+a4)
        p += h/6*(b1+2*b2+2*b3+b4)
        I += h/6*(c1+2*c2+2*c3+c4)
    drift = max(abs((g*p.conj()).imag-1))
    M = 8*(v+2)**8/v**(4/3)
    remainder = max(k*abs(k**4*I - (M[-1]*g-M[0])))
    return k**4*I,C,drift,remainder


def radial(Y,r):
    # Degree 11 interpolation in |n| with support +/- 6 around target.
    # Y(-k)=conj(Y(k)).
    lo = np.floor(r).astype(int)-5
    t = r-lo
    out = np.zeros_like(r,dtype=complex)
    for j in range(12):
        w = np.ones_like(r)
        for i in range(12):
            if j!=i:
                w *= (t-i)/(j-i)
        a = lo+j
        q = Y[abs(a)]
        out += w*np.where(a<0,q.conj(),q)
    return out


def sums(Y,C,r3):
    part = np.zeros_like(r3,dtype=float)
    for lo in range(1,len(r3),65536):
        hi = min(lo+65536,len(r3))
        n = np.flatnonzero(r3[lo:hi])+lo
        r = np.sqrt(n)
        part[n] = 2*SCALE/C*r3[n]*abs(radial(Y,r))**2/(P*r)**5
    return np.cumsum(part)


def tail(n):
    # C0 > 1, and the ball-to-cube comparison in README.
    d = sqrt(3)/2
    envelope = 2.9e6+7.5e9/(P*n)
    return 2*SCALE*envelope**2/P**5 * 2*pi*(1+d/n)**5/(n-d)**2


def main():
    print("R54 three spatial dimensions, |n|<=N, no homogeneous oscillator")
    endpoint_check()
    print("Exact rational upper for endpoint magnitudes plus variation of D,")
    print(f"rounded here: {coefficient_check():.4e} < 5e9")
    print("Endpoint and variation inequalities imply Gamma(point) > 1e6 independently.")
    r3 = counts(N)
    print("All signed modes excluding zero:",int(r3.sum(dtype=np.int64))-1)
    radii = np.arange(N+7)
    test = np.sqrt(np.array([2,3,10,101,7003,220001,959905,1750779]))
    k = P*np.r_[radii,test]
    print("Time grid     partial Gamma      Wronskian drift   radial check |dY|    max k|remainder|")
    old = None
    for steps in (2048,4096,8192):
        all_y,C,drift,rem = run(steps,k)
        Y = all_y[:len(radii)]
        delta = max(abs(radial(Y,test)-all_y[len(radii):]))
        g = sums(Y,C,r3)
        print(f"{steps:6d}   {g[-1]:19.5f}    {drift:.4e}         {delta:.4e}          {rem:.4e}")
        if old is not None:
            change = abs(g[-1]/old-1)
        old = g[-1]
    assert change<1e-7 and drift < 1e-7 and delta < 1e-2 and rem < 7.5e9
    print(" Radius         Gamma partial        analytic tail bound (excludes solver error)")
    for n in (16,32,64,128,256,512,1024,N):
        print(f"{n:6d}    {g[n*n]:19.5f}           {tail(n):.5e}")
    print(f"Rescaling for Gamma ~ 1 from partial sum: {1/sqrt(g[-1]):.7e}")
    print("Tail bounds evaluated in floating point. Evolution and radial checks are numerical.")


if __name__ == '__main__':
    main()
