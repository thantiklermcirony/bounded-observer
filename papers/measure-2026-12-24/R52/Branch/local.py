"""Exact 128-spin tails from two global moments. Python standard library.

The displayed decimals are rounded. Rational inequalities, integer square-root
enclosures and exhaustive interval covers do all the certification.
"""
from fractions import Fraction as F
from math import comb, isqrt

if not __debug__:
    raise RuntimeError("Enable assertions")

J = 10**8
m = 128
c = F(".0016")
delta = F(".00028")
S = 10**12
den = S**m
choose = [comb(m,i) for i in range(m+1)]
moment = (delta+F(1,J))**2 + (c+delta+F(1,J))/J
factor = F(J+1,J-m+1)

# name, threshold, upper-mode event weight, majorant intercept and slope,
# two mass points for the near-saturating real-spinor example
tests = [
    ("early blank 10",119,F(3,4),".000006967","152.25",".001626586",".06265416"),
    ("early arrival 60",60,F(1,4),".00000855","208.95",".001627663",".05085292"),
    ("late missing 10",11,F(1,2500),".000000000003","101.93",".0016",".07934715"),
    ("late missing 60",61,F(1,2500),".00000000000001","3.496",".0016",".51286524"),
]


def probability(t,g,upper):
    """t in units of 1/S, g rational. Return an outward-rounded grid index."""
    G,D=g.numerator,g.denominator
    assert 0<=t<=S
    if D*t>=(D-G)*S:
        assert upper
        return S
    rad=4*G*(D-G)*t*(S-t)
    root=isqrt(rad)
    if upper and root*root<rad:
        root+=1
    num=G*(S-t)+(D-G)*t+root
    return min(S,(num+D-1)//D if upper else num//D)


def tail(q,k):
    """Integer numerator of Bin(m,q/S) upper tail, denominator S**m."""
    out=0
    power=1
    for i in range(m,k-1,-1):
        out=out*q+choose[i]*power
        power*=S-q
    return out*q**k


def cover(k,g,a,b,joint=False):
    """Upper probability at right endpoint vs minimum quadratic on closed interval."""
    pending=[(0,S)]
    intervals=0
    while pending:
        l,h=pending.pop()
        rhs=a+b*max(F(0),F(l,S)-c)**2
        def numerator():
            q=probability(h,g,True)
            if not joint:
                return tail(q,k)
            if k==11:
                return tail(q,11)+tail(q,61)
            assert k==60
            lo=S-probability(h,F(3,4),True)
            return max(tail(p,60)+tail(S-p,119) for p in (lo,q))
        if rhs>=1 or numerator()*rhs.denominator<=den*rhs.numerator:
            intervals+=1
        else:
            mid=(l+h)//2
            assert l<mid<h, (k,l,h)
            pending.extend(((l,mid),(mid,h)))
    return intervals


def example(k,g,t0,t1):
    def var(t):
        return (t-c)**2+t*(1-t)/J
    u=(delta**2-var(t0))/(var(t1)-var(t0))
    assert 0<u<1 and (1-u)*var(t0)+u*var(t1)==delta**2
    assert (1-u)*t0+u*t1<=F(".044")**2
    def lower(t):
        assert (S*t).denominator==1
        return F(tail(probability(int(S*t),g,False),k),den)
    return (1-u)*lower(t0)+u*lower(t1)


if __name__=="__main__":
    # Check the Horner implementation directly at two grid values.
    for q in (S//2,S//7):
        for k in (11,60,61,119):
            assert tail(q,k)==sum(choose[i]*q**i*(S-q)**(m-i) for i in range(k,m+1))
    print(f"J >= {J}, local m = {m}. Finite factor {float(factor):.12f}.")
    print(f"Coherent second moment <= {float(moment):.12g}.")
    print("Event                leaves      example lower      uniform upper    upper/lower")
    bounds=[]
    examples=[]
    for name,k,g,a,b,t0,t1 in tests:
        a,b,t0,t1=map(F,(a,b,t0,t1))
        pieces=cover(k,g,a,b)
        ub=factor*(a+b*moment)
        lb=example(k,g,t0,t1)
        assert 0<lb<=ub<F("1.001")*lb
        bounds.append(ub)
        examples.append(lb)
        print(f"{name:20} {pieces:6}     {float(lb):.10e}   {float(ub):.10e}   {float(ub/lb):.7f}")
    print(f"Early two-event union bound {float(sum(bounds[:2])):.10e}.")
    print(f"Late two-event union bound  {float(sum(bounds[2:])):.10e}.")
    print("Direct two-track checks on the 256-spin marginal:")
    pair_bounds=[]
    for j,a,b in ((1,F(".000008552"),F("208.95")),(2,F(".000000000003"),F("101.93"))):
        _,k,g,*_=tests[j]
        pieces=cover(k,g,a,b,joint=True)
        bound=F(J+1,J-2*m+1)*(a+b*moment)
        assert examples[j]<=bound<F("1.001")*examples[j]
        pair_bounds.append(bound)
        which="early" if j==1 else "late"
        print(f"{which}  {pieces} leaves, upper {float(bound):.10e}, ratio to example {float(bound/examples[j]):.7f}.")
    early,late=pair_bounds
    cap=F(".00008612")
    assert cap>2*early+late and (cap-2*early-late)**2>4*early*late
    print("One early projection and one late read under common unitary: failure below 0.00008612.")
