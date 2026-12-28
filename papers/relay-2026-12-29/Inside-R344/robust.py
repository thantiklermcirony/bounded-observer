"""Numerical constants for Robust.md. Exact rational arithmetic only."""
from fractions import Fraction as R
from math import factorial

if not __debug__:
    raise RuntimeError("Assertions required")

t=R("0.06541990")
b=R("0.20191930")/2
eta=R("0.000001")
angle=R("0.0001")
tv=R("0.00015")
systematic=R("0.001")
eps=(R("0.0054"),R("0.0065"),R("0.0036"))
N=(1700000,1100000,1100000)
variance=(R(2),R(2),R("0.41"))
assert t<b<2*t
assert R(3,2)*(2*120*eta+angle+2*tv)<systematic
# Conservative per-setting deviation of the observed yes probability.
assert 2*(2*b+2*60*eta+tv)<variance[2]


def decide(rO,rF,rA,rB,dA,dB):
    """Exact decision. Use rational means or outward bounds."""
    x,y,z=eps
    p=max(0,rO+x)*max(0,rF+x)
    w=max(0,dA+z)*max(0,dB+z)
    h=max(0,rA-y)*max(0,rB-y)
    return "state" if p<4*t*t or p*w<t*t*h else "yes effect"


def decimal(x,n=8,up=False):
    s=10**n
    k=-((-s*x)//1) if up else (s*x)//1
    return f"{k//s}.{k%s:0{n}d}"


def verify():
    print("Fresh trials. D counts supply two pairs of estimates.")
    for name,n,e,v in zip(("T","D","D yes"),N,eps,variance):
        s=e-systematic
        exponent=n*s*s/(2*v+R(8,3)*s)
        assert exponent>8
        print(name,n,"total radius",decimal(e,4),"Bernstein exponent above",decimal(exponent,5))
    # 12 exp(-8) bounded above using the positive series through order 40.
    cap=12/sum(R(8**k,factorial(k)) for k in range(41))
    assert cap<R("0.00403")
    print("Total",sum(N[:2]),"trials. Simultaneous error probability below",decimal(cap,8,True))

    x,y,z=(2*w for w in eps)
    h0=R("0.185")
    ratio=((b-t)/t)**2
    assert 2*t<h0
    def upper(h):
        return ratio*h*h+x*(1-2*h)+x*x
    assert max(upper(2*t),upper(h0))<4*t*t
    dp=x*(1-2*h0)+x*x
    assert 4*t*t-dp>R("0.1")**2
    dh=y*R("0.8")
    dw=z*(2*b+z)
    assert h0*h0>dh
    upper_ratio=(b-t)**2*(1+dw/t**2)/((1-dp/(4*t*t))*(1-dh/h0**2))
    assert upper_ratio<t*t
    print("Endpoint caps",decimal(upper(2*t),9,True),decimal(upper(h0),9,True),
          "below",decimal(4*t*t,9))
    print("Upper product ratio under PPT effect",decimal(upper_ratio,9,True),
          "below",decimal(t*t,9))
    assert decide(R(0),R(0),R("0.3"),R("0.3"),R("0.08"),R("0.08"))=="state"
    assert decide(*[R("0.16")]*4,*[R("0.08")]*2)=="yes effect"
    print("All scalar implications passed. Physical premises and noise levels assumed.")

if __name__=="__main__":
    verify()

