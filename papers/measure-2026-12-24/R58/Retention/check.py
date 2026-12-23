"""R58. Exact rational bounds and independent series checks for retention."""
from fractions import Fraction as Q
from math import comb, isqrt

if not __debug__:
    raise RuntimeError("Enable assertions")

a,b,center,radius = Q("1.23"),Q("1.27"),Q(1,4),Q(1,50)
mass,source_max = Q("2e-6"), Q(".0288")
charge = a*mass
cap = b*(b-a)*2*radius*source_max
assert charge == Q("2.46e-6") and cap == Q("5.85216e-5")
assert b+2*radius == Q("1.31") and b+Q(1,2) == Q("1.77")
unit = 1/(2*b+1)
assert charge*unit > Q("6.94e-7")
print("Nominal |Q_v| range:",float(charge),float(cap))
print("Local / whole-circle horizons:",float(b+2*radius),float(b+Q(1,2)))
print("Unperturbed uniform margin |Q_v| / (1+2b) at minimum charge:",float(charge*unit))

# Early upper bound uses sqrt(s t) >= (16/25)t on a <= s <= t <= 3.
assert 3*Q(16,25)**2 < a
assert 3*(1-Q(6,5)*Q(16,25)) < a-Q(1,2)
# Late lower uses log(x) >= 2(x-1)/(x+1), log(x) <= x-1 for x >= 1.
assert 2*(3-b)/(3+b)>Q(".81")
assert (b-a)/a < Q(1,30)
assert 3*a*Q(".521")**2 > 1
early = unit-Q(6,5)/20
late = Q(19,20)*Q(".81")-Q(1,600)-Q(21,20)*Q(".521")
assert min(early,late)>Q(".22")
threshold,meter = Q("5e-7"),Q("4e-8")
assert charge*Q(".22")-meter>threshold
print("5% weighted contamination: early / late margin per charge",float(early),float(late))
print("Robust field floor",float(charge*Q(".22")),"after readout error",float(charge*Q(".22")-meter))

# Optional earlier crossing under the stronger central source hypothesis.
u,v,h = Q("1.24"),Q("1.26"),Q(".01")
arrival = Q("1.255")
area = 2*h*(arrival-h-u)+h*h
earlymass = Q(".0068")*area
assert area==Q(".0002") and arrival+h/2==v
assert earlymass*u/(arrival+v)>Q("6.7e-7")
assert earlymass*u/(2*v)>Q("6.69e-7")
assert earlymass*u/(Q("1.275")+v)>Q("6.65e-7")
# The whole central rectangle has arrived on the inner strip by 1.275.
assert Q(".0068")*2*h*(v-u)*u*unit>Q("9.52e-7")
inner_charge = Q(".0068")*2*h*(v-u)*u
assert inner_charge == Q("3.3728e-6")
assert inner_charge*Q(".22")-meter > Q("7.02e-7") > threshold+Q("1e-7")
print("At t=1.255, central-rectangle lower bound:",float(earlymass*u/(arrival+v)))

# Bounds for the angular formula. Factor out (1+z)^(-1/2) and expand
# in z/(1+z) against cos(theta)^(2n), including a positive tail enclosure.
digits=10**24
def root(q):
    k=isqrt((q.numerator*digits**2)//q.denominator)
    lo,hi=Q(k,digits),Q(k+1,digits)
    assert lo*lo<=q<hi*hi
    return lo,hi

def log_interval(x):
    w=(x-1)/(x+1)
    assert 0<=w<1
    n=121
    lo=2*sum(w**j/j for j in range(1,n,2))
    return lo,lo+2*w**n/(n*(1-w*w))

N=64
coeff=[Q(comb(2*j,j),4**j)**2 for j in range(N)]
assert coeff[0]==1 and all(0<c<=1 for c in coeff)

def inside(t,s,d):
    # K_line = G_line / s. Every endpoint counted with its interior trace.
    m=(t-s)**2-d*d
    assert m>=0 and 0<s<=t
    z=m/(4*t*s+m)
    lo,hi=root(4*t*s+m)
    series=Q(0)
    for c in reversed(coeff):
        series=c+z*series
    lower=series/hi
    upper=(series+z**N/(1-z))/lo
    assert lower<=upper and upper-lower < Q("1e-14")
    return lower,upper

def periodic(t,s,x):
    D=t-s
    jmax=int(D)+2
    terms=[inside(t,s,x+j) for j in range(-jmax,jmax+1) if abs(x+j)<=D]
    n=len(terms)
    assert 2*D-1<=n<=2*D+1
    lo=sum(v[0] for v in terms)
    hi=sum(v[1] for v in terms)
    if n:
        assert lo+Q("1e-20") >= Q(n)/(t+s)
        assert lo+Q("1e-20") >= unit
    assert hi <= n/(2*root(t*s)[0])+Q("1e-16")
    ll,lh=log_interval(t/s)
    assert max(lh-lo,hi-ll)<1/root(s*t)[1]
    return n,lo,hi

count=0
for s in [a,Q(5,4),b]:
    for t in [b,Q("1.31"),Q("1.77"),Q(2),Q(3),Q(5),Q(8)]:
        for x in [Q(0),Q(1,25),Q(1,8),Q(1,3),Q(1,2)]:
            n,lo,hi=periodic(t,s,x)
            if t>=b+Q(1,2) or (x<=2*radius and t>=b+2*radius):
                assert n>=1 and lo>unit
            if t<=3:
                assert hi <= Q(6,5)
            count+=1
print(count,"periodic kernel enclosures checked against image and log estimates.")
print("All assertions use rationals. Printed decimals are rounded.")
