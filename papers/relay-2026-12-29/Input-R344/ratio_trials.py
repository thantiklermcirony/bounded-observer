"""Exact rational checks for RatioTrials.md. Python standard library only."""
from fractions import Fraction as F
from math import factorial

if not __debug__:raise RuntimeError("Use assertions.")
t=F("0.06541990")
m=F("0.20191930")/2
L=((m-t)/t)**2
H=(t/m)**2
q=8*t*t
assert 0<L<H<1 and 0<q<F(1,2)


def upper_exp(z):
    # For |z| <= 1, the omitted absolute tail after order 20 is
    # at most 1/21! times the geometric sum with ratio 1/22.
    assert abs(z)<=1
    return sum(z**j/factorial(j) for j in range(21))+F(22,21*factorial(21))


def tail(n,g):
    # exp(-ng) bounded from above by a reciprocal partial sum.
    assert g>0
    z=n*g
    value=1/sum(z**j/factorial(j) for j in range(41))
    assert value<F("0.00403")
    return value


def up(v):
    a=-((-v*10**8)//1)
    assert 0<=a<10**8
    return "0."+str(a).zfill(8)


def decide(O,Filled,A,B,other):
    counts=(O,Filled,A,B,other)
    assert all(type(x) is int and x>=0 for x in counts)
    n=sum(counts)
    assert n>1 and n%6==0
    return "yes effect" if 200000*O*Filled-64000*A*B>=273*n*(n-1) else "state"


def G(lam,M):
    return (upper_exp(lam*M)-1-lam*M)/(M*M)


def all_pairs(n,eps):
    k=6
    assert n%k==0 and eps>=0
    beta=F("0.32")
    h=F("0.00273")
    lam=F("0.47")
    nu=F("0.43")
    s=4*t-eps
    assert beta**2<L<H and 0<s<1
    bias=2*eps*(1+beta)
    C=F(2,k*(k-1))*2*eps*(k-1+beta**2)
    def V(r):
        return F(2,k*(k-1))*(r+beta**2+(k-2)*(r*(1-s)+beta**2*s))
    # Z in [-.6 beta,.6], its true observed mean in [-beta/2,1/2].
    g=G(lam,F("0.6")+beta/2)
    f=G(nu,F("0.6")*beta+F("0.5"))
    assert lam*(L-beta)+g*V(L)<0
    neg=nu*(1-beta/H)-f*V(H)/H
    assert neg>0
    rate_E=lam*(h-bias)-g*C
    rate_S=q*neg-nu*(h+bias)-f*C
    e=tail(n//k,rate_E)
    a=tail(n//k,rate_S)
    print("all pairs",n,"single TV",eps,"PPT effect",up(e),"PPT state",up(a))


def fixed_pairs():
    # Alternative design. e is the TV bound for a whole pair.
    e=F(".0002")
    n=18000
    beta=F(".323")
    h=F(".00256")
    lam=F(".135")
    assert beta*n==5814 and h*n*1000==46080
    # Upper bound exp(lam h)-1 and exp(-lam h)-1 at h=1,-beta.
    ap=upper_exp(lam)-1
    bp=upper_exp(-lam*beta)-1
    an=upper_exp(-lam)-1
    bn=upper_exp(lam*beta)-1
    assert L*ap+bp<0 and an+bn/H<0
    # Use 1-z <= exp(-z). For an upper bound on the range, subtract
    # the linear lower bound exp(u)>=1+u at the lower endpoint.
    rate_E=lam*h-e*(ap+lam*beta)
    rate_S=-lam*h-q*(an+bn/H)-e*(bn+lam)
    print("fixed pairs",2*n,"pair TV",e,"PPT effect",up(tail(n,rate_E)),
          "PPT state",up(tail(n,rate_S)))


if __name__=="__main__":
    print("Squared ratio thresholds",up(L),up(H),"(rounded up).")
    print("Upper risk bounds by null hypothesis, rounded up.")
    for n,eps in ((26400,0),(28800,F(".0001")),(36000,F(".00025")),(54000,F(".0005"))):
        all_pairs(n,eps)
    fixed_pairs()
    assert decide(0,0,7000,7000,14800)=="state"
    assert decide(6000,6000,5000,5000,6800)=="yes effect"
    print("Arithmetic and threshold checks passed. Trial and model assumptions required.")

