"""R53. Positive redshifting species. Exact midpoint bounds and a floating replay."""
from fractions import Fraction as F
from math import comb, cos, factorial, isqrt, pi, sin, sqrt

if not __debug__:
    raise RuntimeError("Enable assertions")

A=104264


def algebra():
    # Derivatives in y of exp(-q(j+1)y) vanish in the signed difference.
    for r in range(2,19):
        q=F(3,r+1)
        for k in range(r+1):
            d=sum((-1)**j*comb(r,j)*(-q*(j+1))**k for j in range(r+1))
            assert d==(0 if k<r else factorial(r)*q**r)
        # Expand (1-t)^(2r) and integrate term by term.
        I=sum(F((-1)**j*comb(2*r,j),r+3+j) for j in range(2*r+1))/q
        assert I==F(1,9*comb(3*r+2,r+2))
    print("Launch derivatives through r and exact integral checked for r = 2,...,18.")


def atan_bounds(k):
    # Alternating series for atan(1/k).
    sums=[sum(F((-1)**j,(2*j+1)*k**(2*j+1)) for j in range(n)) for n in (14,15)]
    return min(sums),max(sums)


def certificate(N):
    # Midpoints x = a/D. For i plus labels and 2-i minus labels,
    # h_i = sqrt(num_i)/(2 D^3) with the integer num_i below.
    D=8*N
    scale=10**12
    lo=[0,0]
    hi=[0,0]
    for j in range(N):
        a=2*N+6*j+3
        base=4*(D**3+a**3)**2
        plus=a*(D*D+a*a)
        minus=2*a*a*D
        roots=[isqrt(base+a**3*(i*plus+(2-i)*minus)) for i in range(3)]
        v=A*D*(D-a)**2*scale
        for i in range(2):
            g=roots[i]+roots[i+1]
            lo[i]+=v//(g+2)
            hi[i]+=v//g+1
    width=F(3,4)
    err=width**3*(203*A)/(24*N*N)
    factor=width/N/scale
    phase=[(lo[i]*factor-err,hi[i]*factor+err) for i in range(2)]
    p,q=atan_bounds(5)
    u,v=atan_bounds(239)
    # Machin identity.
    pl,ph=16*p-4*v,16*q-4*u
    (l0,h0),(l1,h1)=phase
    center=((l0+l1)/2-1046*ph,(h0+h1)/2-1046*pl)
    diff=(l0-h1-ph,h0-l1-pl)
    assert max(map(abs,center))<F(".011")
    assert max(map(abs,diff))<F(".0004")
    contrast=(1-F(".011")**2/2)*(1-F(".0004")**2/8)
    assert contrast>F(".999939")
    print(f"r=2, A={A}, x=1/4. Integer enclosure with {N} cells.")
    print(f"Per-phase midpoint error <= {float(err):.9g}. Enclosure endpoints below are rounded.")
    for name,interval in (("mean - 1046*pi",center),("difference - pi",diff)):
        print(f"{name:20s} {float(interval[0]):+.10f} .. {float(interval[1]):+.10f}")
    print("Unrotated Y contrast > 0.999939. Any common output law misses one input by > 0.4999695.")
    return phase


def direct(N):
    # Independent composite Simpson integration of rationalized gaps.
    sums=[0.,0.]
    for j in range(N+1):
        x=.25+.75*j/N
        plus=x*(1+x*x)/4
        minus=x*x/2
        h=[sqrt((1+x**3)**2+x**3*(i*plus+(2-i)*minus)) for i in range(3)]
        w=1 if j in (0,N) else 2 if j%2==0 else 4
        for i in range(2):
            sums[i]+=w*2*A*(plus-minus)/(x*(h[i]+h[i+1]))
    return [v*.75/(3*N) for v in sums]


if __name__=="__main__":
    algebra()
    intervals=certificate(65536)
    gaps=direct(8192)
    for (lo,hi),val in zip(intervals,gaps):
        assert float(lo)<val<float(hi)
    phi_minus,phi_plus=gaps
    pminus,pplus=[(1-sin(t))/2 for t in gaps]
    assert abs(pplus-pminus-cos(sum(gaps)/2)*sin((phi_minus-phi_plus)/2))<1e-12
    print(f"Simpson P(Y+ | B-)={pminus:.10f}, P(Y+ | B+)={pplus:.10f}.")
    print("r and lower bound for A giving pi mixed phase by infinity, lambda=1 (rounded)")
    for r in (2,3,4,8,12,16):
        print(f"{r:2d}  {18*pi*4**r*comb(3*r+2,r+2):.7g}")
