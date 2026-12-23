"""Exact rational checks. No integration or simulation of unknown evolutions."""
from fractions import Fraction as F
from itertools import product
from math import factorial, isqrt

if not __debug__:
    raise RuntimeError("Enable assertions")

H=F(1,16)
EPS=F(1,10**7)
EYE=tuple(tuple(int(i==j) for j in range(3)) for i in range(3))
DIR=EYE+((1,1,0),(1,0,1),(0,1,1))
SITES=[tuple(H*x for x in a) for a in product([-1,0,1], repeat=3)
       if sum(x!=0 for x in a)<=2]
assert len(SITES)==19 and len(DIR)==6


def data(pt,k):
    x,y,_=pt
    q=((1+y*y,0,-y),(0,1+k*x*x,0),(-y,0,1))
    rho=(3-y*y-k*x*x)/2
    assert sum(q[i][i] for i in range(3))+2*rho==6 and rho>0
    E=[[(2-rho/2)*EYE[i][j]-q[i][j] for j in range(3)] for i in range(3)]
    assert sum(E[i][i] for i in range(3))==rho/2
    measurements=[sum(E[i][j]*d[i]*d[j] for i,j in product(range(3),repeat=2))/
                  sum(x*x for x in d) for d in DIR]
    return q,rho,measurements


def reconstruct(readings):
    E=[[F(0)]*3 for _ in range(3)]
    for i in range(3):
        E[i][i]=readings[i]
    for m,(i,j) in enumerate([(0,1),(0,2),(1,2)],3):
        E[i][j]=E[j][i]=readings[m]-(readings[i]+readings[j])/2
    tr=sum(readings[:3])
    return [[(2-tr)*EYE[i][j]-E[i][j] for j in range(3)] for i in range(3)],2*tr


def tilt_bound(e):
    # Compare an exactly quadratic reference to any compatible C4 law.
    width=8*e
    d1=width/H+H**2/6
    d2=max(4*width/H**2+H**2/12,width/H**2+H**2/3)
    radius=3*width
    assert radius<1
    # sqrt(3) < 7/4, reference first-kind columns have norm <= 1/2.
    g=F(7,4)*F(3,2)*d1
    pair=(g+g*g+radius/4)/(1-radius)
    curve=2*d2+2*pair
    entry=3*curve+9*(F(7,4)+curve)*radius/(1-radius)
    return 2*(3*entry+F(3,2)*radius)/(1-radius)


for k in (-1,0,1):
    for pt in SITES:
        q,rho,r=data(pt,k)
        for signs in product((-1,1),repeat=6):
            out,density=reconstruct([x+EPS*s for x,s in zip(r,signs)])
            assert abs(density-rho)<=6*EPS
            for i,j in product(range(3),repeat=2):
                assert abs(out[i][j]-q[i][j])<=(4 if i==j else 2)*EPS
    tau=[sum(data((x,0,0),k)[2][:3]) for x in (-H,0,H)]
    assert 2*(tau[0]-2*tau[1]+tau[2])/H**2 == -k
print("19 sites x 6 axes x 2 returns = 228 durations.")
print("All 64 directional error vertices at each site, all three launch signs passed.")
bound=tilt_bound(EPS)
assert bound<F("0.118")
print("Compatible base curvature radius <=", F(-(-10**6*bound//1),10**6))
print("Three-trace family shortcut error <=",24*EPS/H**2)


def echo_bound(r,delta,m5):
    return F(51,4)*delta/r**3+F(3,10)*m5*r**2


e=echo_bound(F(1,20000),F("1e-22"),100)
assert e==F("8.52e-8") and e<EPS
print("Conditional echo error, supplied fifth derivative bound 100:",e)


def cosine(x,hyperbolic):
    # Exact lower/upper at 0 <= x < 1. Bound the hyperbolic tail geometrically.
    assert 0<=x<1
    sign=1 if hyperbolic else -1
    v=sum(sign**i*x**(2*i)/factorial(2*i) for i in range(10))
    rem=x**20/factorial(20)
    return v,v+rem*(2 if hyperbolic else 1)


# K=+1/4: cos(h/2)=cos(1/4)^2, so h < .704.
assert cosine(F(".350"),False)[0] > cosine(F(1,4),False)[1]**2
assert cosine(F(".352"),False)[1] < cosine(F(1,4),False)[0]**2
# K=-1/4: cosh(h/2)=cosh(1/4)^2, so h > .710.
assert cosine(F(".355"),True)[1] < cosine(F(1,4),True)[0]**2
assert cosine(F(".360"),True)[0] > cosine(F(1,4),True)[1]**2
assert F(".707")**2 < F(1,2) < F(".708")**2
delta=F("1e-6")
shift=(1+12*18)*delta
assert shift*2 < F(".002")
print("Exact warped solutions: h(+) < .704, .707 < h(0) < .708, h(-) > .710.")
print("Two reports from one clock. Residual uncertainty <=",shift,"< .001.")


# Independently take the hypothetical clock readings all the way through
# an interval decision. Only the generator knows d and the curvature sign.
def proper(d,L):
    assert F(1,4)<=d<=F(3,4) and 0<=L<=2
    f=L
    for j in range(2,25):
        if j%2:
            coef=(1+d)*d**((j-3)//2)/2
        else:
            coef=d**((j-2)//2)
        f+=coef*L**j/factorial(j)
    tail=F(2**25,factorial(25))*F(13,12)
    return f,f+tail


def chord(sign):
    if not sign:
        q=10**15
        r=isqrt(q*q//2)
        return F(r,q),F(r+1,q)
    hyp=sign<0
    p,q=cosine(F(1,4),hyp)
    lo,hi=F(7,10),F(72,100)
    for _ in range(42):
        mid=(lo+hi)/2
        v,w=cosine(mid/2,hyp)
        assert v>q*q or w<p*p
        if (v>q*q) == (sign>0):
            lo=mid
        else:
            hi=mid
    return lo,hi


def report(d,L0,L1):
    left=proper(d,L0)[0]
    right=proper(d,L1)[1]
    y=round(left,6)
    assert max(abs(y-left),abs(y-right))<=delta
    return y


def decide(t1,t2):
    lo,hi=F(1,4),F(3,4)
    for _ in range(28):
        mid=(lo+hi)/2
        if proper(mid,1)[1]<t1-delta:
            lo=mid
        else:
            hi=mid
    lower=lo
    lo,hi=F(1,4),F(3,4)
    for _ in range(28):
        mid=(lo+hi)/2
        if proper(mid,1)[0]>t1+delta:
            hi=mid
        else:
            lo=mid
    upper=hi
    a,b=chord(0)
    assert lower<=upper
    if t2+delta < proper(lower,1+a)[0]:
        return "positive"
    if t2-delta > proper(upper,1+b)[1]:
        return "negative"
    return "abstain"


for d in (F(1,4),F(1,2),F(3,4)):
    for sign in (1,0,-1):
        a,b=chord(sign)
        t1=report(d,1,1)
        t2=report(d,1+a,1+b)
        answer=decide(t1,t2)
        assert answer=={1:"positive",0:"abstain",-1:"negative"}[sign]
        print(f"Synthetic t1 {float(t1):.6f}  t2 {float(t2):.6f}  verdict {answer}")
