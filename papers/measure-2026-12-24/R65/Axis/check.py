"""Interval certificate for longitudinal waves on the R64 repaired background."""
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
from math import factorial
import runpy
from flint import arb as B, arb_series as S, ctx

if not __debug__:
    raise RuntimeError("Run with assertions enabled")
with redirect_stdout(StringIO()):
    ref=runpy.run_path(str(Path(__file__).resolve().parents[1]/"Baseline"/"Sound"/"check.py"))
    eta=B(1)/256
    center,levels,gamma,gap=ref["moments"](6,eta)

n=16
ctx.cap=n+8
L=B(1)/16
M=B(15)/16
N2=sum(l*l for l in levels)
Z=(B(19)*33/(16*64)).sqrt()


def terms(v,n2,l):
    """Generator entries A/R and B/R, then partial derivatives in level l."""
    V=S([v,1],n+7)
    s=V-1
    d=2-V
    E=M+L*d**3+eta*s**2
    H=3*(L*d**3+eta)
    D=V*E
    rate=V*(3*D).sqrt()
    z=s**4*d**6*(s-center)
    speed=rate*z.derivative()
    acc=rate*speed.derivative()

    # Remove n2 factors from the R64 focusing law before interval evaluation.
    w=speed
    u=acc
    k=w*w/(2*D)
    b=1-n2*k
    assert b[0]>0
    m=-rate*k.derivative()/(2*b)-w*u/(2*D)
    r=(V*H*k-rate*m.derivative()+n2*m*m)/b+u*u/(2*D)
    mixed=-(u/V).derivative()-(H+n2*r/V)*z.derivative()
    # mixed is the coefficient of the vector n in E_Vx at fixed shape.
    mass=E-V*E.derivative()-n2*w*w/V+l*u/V
    assert mass[0]>0
    A=Z*(V.log()/3-2*l*z).exp()/mass
    dA=A*(-2*z-u/(V*mass))
    dB=V*(2*V*mixed+2*r*l/V+u/V)/Z
    evv=E.derivative().derivative()+(n2*w*w/(2*V**2)).derivative()-n2*mixed*z.derivative()
    force=V**2*evv+2*V*l*mixed+2*H/3+r*l*l/V+l*u/V
    Bp=V*force/Z
    assert 0<A[0]<2 and 0<Bp[0]<2
    assert abs(dA[0])<12 and abs(dB[0])<12
    return [A/rate,Bp/rate,dA/rate,dB/rate]

top=46
bounds=[B(0,B(7)**j/(2*5**j*factorial(j))) for j in range(top+1)]
zero=[[B(1)/2,B(1)/2]]+[[B(0)]*(1 if j%2 else 2) for j in range(1,top+1)]
big=[zero[0]]+[[bounds[j]]*(1 if j%2 else 2) for j in range(1,top+1)]


def jets(y,A,Bp,dA,dB):
    """Use parity. Odd j stores the covariance QP and its level derivative.
    Positive even j stores QQ, PP followed by their level derivatives.
    Input rates are already divided by dV/dtau.
    """
    ans=[]
    x,p=[S([v],n) for v in y[0]]
    dx=S([B(0)],n)
    dp=S([B(0)],n)
    for j in range(1,top+1):
        if j%2:
            rate=A*p-Bp*x
            drate=A*dp-Bp*dx+dA*p-dB*x
            ans.extend([rate,drate])
            c=rate.integral()+y[j][0]
            dc=drate.integral()+y[j][1]
        else:
            f,g=2*A*c,-2*Bp*c
            h,i=2*(A*dc+dA*c),-2*(Bp*dc+dB*c)
            ans.extend([f,g,h,i])
            x,p,dx,dp=[rate.integral()+val for rate,val in zip((f,g,h,i),y[j])]
    return ans


def integrate(n2,l,boxes=128):
    """Taylor integration with a box remainder bounded by the Picard estimates."""
    h=B(1)/boxes
    y=[zero[0]]+[row+row for row in zero[1:]]
    boxy=[big[0]]+[row+[6*i*v for v in row] for i,row in enumerate(big[1:],1)]
    span=B(0).union(h)

    def incr(a,b):
        assert a.prec>=n-1 and b.prec>=n
        val=b[n-1]/n
        for k in reversed(range(n-1)):
            val=a[k]/(k+1)+h*val
        return h*val

    for i in range(boxes):
        left=1+i*h
        jet=jets(y,*terms(left,n2,l))
        box=jets(boxy,*terms(left+span,n2,l))
        z=iter(incr(a,b) for a,b in zip(jet,box))
        for row in y[1:]:
            for j in range(len(row)): row[j]+=next(z)
    # The determinant of the covariance is 1/4 as a power series.
    x=[r[0] if j%2==0 else B(0) for j,r in enumerate(y)]
    p=[r[1] if j%2==0 else B(0) for j,r in enumerate(y)]
    c=[r[0] if j%2 else B(0) for j,r in enumerate(y)]
    for j in range(top+1):
        total=sum(x[h]*p[j-h]-c[h]*c[j-h] for h in range(j+1))
        assert total.contains(B(1)/4 if j==0 else B(0))
    return y


# Uniform t < a/4 from the slope bound and R64 spacing at fixed amplitude.
rad=B(1)/2048
T=B(35)/100
d0=(2*rad*(2*rad/256).exp()/256)*(3*T**3/256)
assert 0<d0<B("3e-9")
assert gap*4096-d0>B("6e-7")
assert 11*d0<3*B("6e-7")

# Each tail divided by k^2 for 0<k<=5, including the l derivative.
r=B(7)/5
up=r**(top+1)*5**(top-1)*(5*r).exp()
tail=up/(2*factorial(top+1))
dtail=3*up/factorial(top)
assert tail<B("1e-17") and dtail<B("1e-14")

def horner(xs,t):
    v=B(0)
    for x in reversed(xs):
        v=t*v+x
    return v

print("Volume boxes 128, Taylor order 16, wave-number polynomial degree",top)
print("Launch impedance",Z.str(12))
print("Tails divided by k^2: covariance",tail.str(6),"derivative",dtail.str(6))

# All drives and all interpolants between the three levels.
all_n2=B(0).union(B(3)/4096**2)
all_l=B(0,B(5)/16384)
assert all_n2.contains(N2) and all(all_l.contains(l) for l in levels)
y=integrate(all_n2,all_l)
for ix in range(20):
    k=(B(ix)/4).union(B(ix+1)/4)
    v=horner([r[0] for r in y[::2]],k*k)+B(0,25*tail)
    dv=horner([r[2] for r in y[2::2]],k*k)+B(0,dtail)
    assert 0<v<B(".53")
    assert dv<-B("5e-5")
print("All 0<a<=1/4096, 0<k<=5: 0<Var Q<0.53 and (d/dl Var Q)/k^2 < -5e-5.")
print("All distinct pairs have |difference Var Q| > 2.5e-5 a k^2.")
weak=integrate(B(0),B(0))
print("Weak drive derivatives of coefficients: QP/k",weak[1][1].str(11),
      "and (QQ-1/2)/k^2",weak[2][2].str(11))
fixed=[integrate(N2,l) for l in levels]
for i,j in [(0,1),(1,2),(0,2)]:
    diff=[a[0]-b[0] for a,b in zip(fixed[i][1:],fixed[j][1:])]
    # Bound the difference of normalized off-diagonal covariances.
    def qp(k):
        return horner(diff[::2],k**2)+B(0,5*2*tail)
    for ix in range(160):
        k=(B(ix)/32).union(B(ix+1)/32)
        assert horner(diff[1::2],k*k)+2*tail<-B("1.3e-8")
        if ix<64:
            assert qp(k)<-B("1e-9")
    low,high=B("2.5"),B(3)
    assert qp(low)<0<qp(high)
    for _ in range(14):
        mid=(low+high)/2
        if qp(mid)>0:
            high=mid
        elif qp(mid)<0:
            low=mid
        else:
            break
    assert high-low < B("0.0001")
    print("Levels",i-1,j-1,"difference QP/k as k->0",diff[0].str(11),
          "a crossing at k",low.union(high).str(6))
print("Fixed a=1/4096, all pairs: |difference Var Q| > 1.3e-8 k^2 for 0<k<=5.")
print("Also |difference Cov(Q,P)| > 1e-9 k for 0<k<=2.")
print("Determinant 1/4 enclosed through degree 46 in all runs.")
