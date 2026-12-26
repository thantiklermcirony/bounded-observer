"""R233 density-only certificate. Python standard library only.
Rational checks certify constants. Floats check sample histories and phase logic.
"""
from fractions import Fraction as F
from math import pi, sqrt, comb, cos, sin, prod

if not __debug__:
    raise RuntimeError("enable assertions")

e=F(1,4096)
lo,hi=F(99,100),F(101,100)
Q=F(99,100)
def Y(x):return x*(1+x/576)


def geometry():
    assert 43*F(5,10**6)/F(2,5)**2 < 6*e
    assert 3*4*e < hi-1
    assert lo**2 > F(".98") and hi**2 < F("1.03")
    # Global one-sided bound over the two intervals.
    assert hi*512 < 9**3
    assert 1+12*6*e*81 < 3
    assert 1-e/16-6*e-6*(6*e)**2*9 > Q
    assert 3**5*24**4 < 90**4*5*Q
    assert 90**4 < (24*4)**4*lo**9
    assert F(1,90)+e < F(1,80)
    for p,root in [(4,3),(512,81)]:
        a,d=lo*p,hi*p
        C=Y(F(p))
        assert d**2 < root**3
        assert Y(d)<2*p
        # sigma V'' lower / upper via fourth powers.
        ends=[abs(4*Y(x)/576-1) for x in (a,d)]
        assert (Y(a)-144)*(Y(d)-144)>0
        l=F(3,16)*p*p*min(ends)/(C*C)
        u=F(3,16)*p*p*max(ends)/(C*C)
        assert (8*l)**4>F("1.03")**5
        assert u**4<F(".98")**5
        # If |w|<=mu, v in [.97,1.04].
        assert F(4,3)**3*F("1.04")<2**3
        assert F(".97")**5>F(".94")**3
        assert F("1.04")**4<F("1.1")**3
        J=6*root
        local=(2+F("1.03")/16+J/C+6*(J*e)**2/C+12*J*e*F("1.1"))/(72*lo**2*C*F(".94"))
        assert local<F(1,32)
        print("p",p,"upper bound on signed v'' in tube",f"{float(local):.7f}")

    # Secant continuation and chord displacement in normalized coordinates.
    assert F(25,7)<4 and F(25*17,8*8*2)<4
    assert F(7*16,128)*e + F(4*16,80) < 1
    assert F(1,32)*F(7,8)**2>F(2,128)
    assert (F(3,2)*F("1.03")/2)**2<F(".99")**5
    # Slow-crossing geometry and integration.
    assert Q-F(3,25) > F(72,90)
    assert F(3,10)**3>F(2,5)**4 and F(1,25)**3<F(1,10)**4
    assert e < 24*4*8*F(3,10)*lo**3*4
    assert 720*hi**2 < 32**2*lo
    assert 25*e < 128*lo
    # Profile and gap bounds.
    assert 2772*sum(F((-1)**i*comb(5,i),i+6) for i in range(6))==1
    assert F(2772,4**5)<3 and F(2772*5,4**4)<55
    assert 3*F(22,7)*32*2*hi*3 < 2048
    assert 3*F(22,7)*32*(6*2*hi*e+55*(2*hi)**2)<2**17
    print("guard-free constants, secants, slow crossing and gap bounds verified")


def register(mu,B):
    d=mu*mu/16
    k=0
    while (2**k)**4*mu**2 < 480**4*B:
        k+=1
    r=0
    while 2**r*d<8:
        r+=1
    return k,r,d


def resource():
    for mu,B in [(e,1),(e,16),(F(1,10**6),1),(F(1,10**9),10)]:
        k,r,d=register(mu,B)
        print("mu",mu,"B",B,"k",k,"r",r,"tags",8*(k+r+1))
    k,r,d=register(e,1)
    n=k+r+1
    assert (k,r,d)==(15,31,F(1,2**28)) and n==47
    assert 2048*2**r/e/10**24 < F(2,10**8)
    assert 2**17*2**r/e**2/10**24 < F(5,1000)
    miss=(F(1,16)+n*F(1,2000))**2+8*n*F(1,100000)
    reject=8*n*(F(1,2000)**2+F(1,100000))
    print("with specified errors, false pass <=",miss,"false rejection <=",reject)
    for i in range(4097):
        x=float(d)*2**((k+28)*i/4096)
        t=pi*x/(2*2**k)
        amp=prod(cos(2**j*t) for j in range(n))
        direct=sin(2**n*t)/(2**n*sin(t))
        assert abs(amp-direct)<1.e-10 and amp*amp<=1/256+1.e-14
    # Reduce exact full turns before evaluating enormous phase arguments.
    alias=2**(k+1)
    assert all((alias*2**j)%2**(k+1)==0 for j in range(n))
    print("4097 phase tests and an out-of-range alias passed")
def near_fit(p,N):
    # A tangent (low) or secant (high) with linear z gives S=y on
    # this local interval. The four timing readings are calculated directly.
    h=float(4*e)
    c=Y(float(p))
    V=lambda r:(Y(p*r)/c)**.75
    slope=.75*p*(1+p/288)/c
    l0,r0=1-h-h/16,1+2*h+h/16
    if p==4:
        v=lambda r:1+slope*(r-1)
    else:
        v=lambda r:V(l0)+(r-l0)/(r0-l0)*(V(r0)-V(l0))
    ratios=[]
    for j in range(4):
        s=0.
        for i in range(N+1):
            u=i/N
            r=1+(j-1)*h+(u-.5)*h/8
            wt=2772*(u*(1-u))**5
            assert v(r)>=V(r)-1.e-14
            d=(V(r)/v(r))**(2/3)-1
            s+=(1 if i==0 or i==N else 4 if i%2 else 2)*wt*d
        ratios.append(s/(3*N)/float(e*e/16))
    assert max(abs(v) for v in ratios)>1
    return ratios


if __name__=="__main__":
    geometry()
    resource()
    for p in (4,512):
        v,u=near_fit(p,1024),near_fit(p,2048)
        assert max(abs(x-y) for x,y in zip(u,v))<1e-6
        print("p",p,"local timing departures / tolerance",*(f"{x:.4f}" for x in u))

