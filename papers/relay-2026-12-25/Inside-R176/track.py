"""Single scalar clock comparison. Synthetic examples only."""
from fractions import Fraction as F
from math import log, exp, sqrt, prod

assert __debug__

def ab(p,A):
    # m, c, D along a homogeneous track
    if A is None:
        return 1+p*p/2,1/p,1.
    return sqrt((p*p+A)*(4+A))-1-A,sqrt((p*p+A)/(4+A))/p,A/(p*p+A)

def simpson(f,a,b,n=512):
    h=(b-a)/n
    return h/3*sum(f(a+i*h)*(1 if i in (0,n) else 4 if i%2 else 2)
                   for i in range(n+1))

total=0
errors=[]
drift=[]
for A in [None,.125,.25,.5,1.,2.,4.,8.,32.]:
    assert ab(2.,A)[:2]==(3.,.5)
    for i in range(12):
        a,b=i/12,(i+1)/12
        def record(x):
            return ab(2*exp(-x),A)
        m,c,d=record(a)
        m2,c2,d2=record(b)
        assert 1-1e-13<=c2/c<=exp(b-a)+1e-13
        D=log(c2/c)/(b-a)
        # D = A/(p^2+A) increases with volume, or is constant.
        assert d-1e-12<=D<=d2+1e-12
        dcalc=simpson(lambda t:record(t)[2],a,b)/(b-a)
        drift.append(abs(dcalc-D))
        I=simpson(lambda t:exp(-t)/record(t)[1],a,b)
        assert (exp(-a)-exp(-b))/c2-1e-12<=I<=(exp(-a)-exp(-b))/c+1e-12
        errors.append(abs((m-m2)/I-2))
        total+=1
assert max(errors)<1e-10 and max(drift)<1e-10
print(total,"volume intervals. Charge and mean squared speed ratio errors below 1e-10.")
print("At p=2 matched source 3 and tensor speed 0.5. Canonical D=1, A=4 D=0.5.")
print("At twice the volume tensor speeds %.10f and %.10f." % (ab(1,None)[1],ab(1,4)[1]))
for n in range(1,100):
    d=F(n,100)
    A=4*d/(1-d)
    assert A/(A+4)==d
print("99 different exact squared sound ratios at the same starting readings.")
# Check implicit reconstruction independently against the square-root family.
nt=0
for A in (.25,1,4,9,16):
    for j in range(1,15):
        xi=j/8
        f=sqrt((2*xi+A)*(4+A))-1-A
        b=sqrt((4+A)/(2*xi+A))
        for h in range(11):
            s=h/20
            u=xi+s/(b*b)
            actual=sqrt((2*u+A)*(4+A+2*s))-1-A
            assert abs(actual-(f+2*s/b))<1e-12
            assert abs(sqrt((4+A+2*s)/(2*u+A))-b)<1e-12
            nt+=1
print(nt,"nonzero and zero gradient comparisons with the independent closed expression.")
# Exact finite ambiguity with a compact-domain positivity bound.
xs=[F(i,4) for i in range(1,6)]
def mul(a,b):
    c=[F(0)]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):c[i+j]+=x*y
    return c
def der(p):
    return [i*v for i,v in enumerate(p) if i]
def ev(p,u):
    return sum(c*u**i for i,c in enumerate(p))
P=[F(1)]
for u in xs:P=mul(P,[u*u,-2*u,1])
dP,ddP=der(P),der(der(P))
bound=lambda p:sum(abs(v)*2**i for i,v in enumerate(p))
e=1/(2*(1+bound(dP)+4*bound(ddP)))
assert 1-e*(bound(dP)+4*bound(ddP))>F(1,2)
for u in xs:
    assert ev(P,u)==ev(dP,u)==0
    assert ev(ddP,u)==2*prod((u-x)**2 for x in xs if x!=u)>0
    assert 1+2*u*e*ev(ddP,u)>1
print("Five matched volumes. Exact agreement on m, m_p. All five scalar responses differ.")
print("Perturbed f' and m_pp exceed 1/2 over 0 <= u <= 2.")
print("PASS. The characteristic argument and continuum uniqueness are written proofs.")
