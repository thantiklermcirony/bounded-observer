"""Small positive conductance changes, large times. Standard library only.
Use exact rationals to schedule. Reduce unbounded phases in decimal arithmetic.
Printed digits are numerical checks. Asymptotic claims use the paper proof.
"""
from fractions import Fraction as F
from decimal import Decimal as D,localcontext
from math import cos,pi
if not __debug__: raise RuntimeError("Assertions required.")

def schedule(d,c=F(1,12)):
    # At t=pi*N the coefficients of k,k^2,k^3 in cycles of pi are a,b,c.
    n0=512*c/d**3
    b0=-n0*d*d/64
    A=F(7,6)+3*c
    B=-F(1,6)-4*c
    b1=2*round((b0-B)/2)+B
    n1=-64*b1/d**2
    a1=n1*d/4
    a2=2*round((a1-A)/2)+A
    n2=4*a2/d
    n=round(n2)
    assert abs(n1-n0)<=64/d**2 and abs(n2-n1)<=4/d and abs(n-n2)<=F(1,2)
    assert (b1-B)%2==0 and (a2-A)%2==0
    return n

def phases(n,d,digits):
    with localcontext() as ctx:
        ctx.prec=digits
        delta=D(d.numerator)/D(d.denominator)
        raw=[(D(4)+k*delta).sqrt()*n for k in range(4)]
        return [float(x%2) for x in raw],float(raw[3]-3*raw[2]+3*raw[1]-raw[0])

def response(n,d):
    p,third=phases(n,d,85)
    p2,other=phases(n,d,130)
    assert p==p2 and third==other
    assert -1e-14<=third<=float(F(6,512)*n*d**3)+1e-12
    a,b,c,h=[(1-cos(pi*x))/float(4+i*d) for i,x in enumerate(p)]
    u=[1-(4*a+2*h)/3,1-2*b,1-a-c,1-4*a/3-h/6-b/2]
    s,t,m,e=(x*x for x in u)
    gap=min(abs(x-y) for x,y in ((s,t),(s,m),(s,e),(t,m),(t,e)))
    z=1/(4+d)
    assert gap<=float(2*z-z*z)+1e-12
    return (s,t,m,e),gap,p,third

print("Shorter schedule | n | probabilities S T M E | gap")
for n in [229,256,1000,100000,10**9]:
    d=F(8,3*n)
    assert (1+F(22,28))/n<F(1,128)
    vals,gap,p,h=response(n,d)
    assert gap>.25
    print(n,*("%.9f"%x for x in (*vals,gap)))
assert abs(gap-21/64)<1e-8
print("Sharp schedule | delta | n | phases in pi mod 2 | third difference/pi | gap | n*delta^3")
for j in (1,2,3,4,6,9,12,15):
    d=F(1,10**j)
    n=schedule(d)
    vals,gap,p,h=response(n,d)
    print("1e-%s"%j,n,*("%.10f"%x for x in (*p,h,gap,n*d**3)))
assert abs(gap-7/16)<1e-12 and abs(h-.5)<1e-12
# The phase constraints on the boundary case, in units of pi.
for i in range(4):
    assert (F(17,12)*i-F(1,2)*i*i+F(1,12)*i**3)%2==[0,1,F(3,2),0][i]
for k in range(2,402):
    d=F(1,k)
    response(schedule(d),d)
print("400 additional rational loads | cap, third difference and rounding checks passed")

print("Refined schedule | delta | gap | deficit divided by delta squared")
for k in (100,200,400,800,1600):
    u=F(1,k)
    d=u*u
    n=schedule(d,F(1,12)+u)
    vals,gap,p,h=response(n,d)
    z=1/(4+d); deficit=(float(2*z-z*z)-gap)/float(d*d)
    assert 0<deficit<10
    print(d,"%.11f"%gap,"%.2f"%deficit)
