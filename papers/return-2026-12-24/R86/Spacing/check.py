"""R86. Finite separation envelopes, with rational upper bounds throughout."""
from fractions import Fraction as F
from math import comb, factorial, isqrt

def root_up(x):
    assert x > 0
    scale = 10**24
    r = F(1+isqrt(x.numerator*scale**2//x.denominator),scale)
    assert (r-F(1,scale))**2<=x<r*r
    return r

def root_down(x):
    result = root_up(x)-F(1,10**24)
    assert 0 < result and result*result <= x
    return result

def atan_envelope(x):
    a = sum((-1)**i*x**(2*i+1)/(2*i+1) for i in range(8))
    return a,a+x**17/17

lo0,hi0 = atan_envelope(F(1,5))
lo1,hi1 = atan_envelope(F(1,239))
assert F(25,8)<16*lo0-4*hi1<16*hi0-4*lo1<F(22,7)
assert F(2,5)**2*2*F(25,8)==1
assert 9*35>4*64  # L1 envelope coefficient
vmax=F(1,3)+2/(35*F(22,7)**2)*(-56+F(28,4)-F(8,9)+F(1,16))
assert 0 < vmax < F(46,1000)
C=[1]
for j in range(4):
    C=[(C[i] if i<=j else 0) + ((j+i)*C[i-1] if i else 0) for i in range(j+2)]
assert C==[1,10,45,105,105]
print("PASS rational pi, variance, integration coefficients and cutoff envelopes")

def coordinate(lo,hi,d,rho,lam,u,writer):
    # Parameters are all rational, with outward rounding of centres.
    kappa=lo-d
    K=hi+d
    a=rho*kappa
    v=(kappa-a)/2
    b=a+v
    assert 0 < a < b < kappa and b+v==kappa
    D=[3*root_up(d)*sum(comb(i,j)*(F(44,7)/d)**(i-j)*
       (2*factorial(j) if j else 1) for j in range(i+1)) for i in range(5)]
    J=[K*x+i*D[i-1] for i,x in enumerate(D)]
    def B(x):
        return F(2,5)*sum(c*x[4-i]/v**(4+i) for i,c in enumerate(C))
    c0,c1=B(D),B(J)
    tail=lam/(2*a*a*u)
    kin=3*(b*c0+c1)/(7*root_down(v*u)*u**3)+2*c0/(3*v*root_down(v*u)*u**4)
    width=0 if writer else F(46,1000)*d*d/((1+kappa*kappa)*root_down(1+kappa*kappa))
    far=F(2,5)*sum(c*D[4-i]*2**(4+i)/(2*K)**i for i,c in enumerate(C))
    R=2*K*u
    outer=far/(R**3*root_down(7*R))
    return tail,kin,width,outer

def evaluate(L,d,rho,choice,detail=False):
    half=F(L,2)
    s=choice
    centers=[(1,1),(1,1),(root_down(F(2))+s,root_up(F(2))+s),(3,3),
             (F(1,3),F(1,3)),(3,3),(3,3)]
    items=[coordinate(lo,hi,d if j<5 else F(1,5), rho, 2 if j<5 else 12,half,j>=5)
           for j,(lo,hi) in enumerate(centers)]
    if detail:
        for j,(tail,kin,width,outer) in enumerate(items):
            print(f"  {j+1}   {float(tail):.10e}  {float(kin):.10e}  {float(width):.10e}  {float(outer):.10e}")
    tail,kin,width,outer=[sum(c) for c in zip(*items)]
    integrated=tail+kin
    assert 0 < integrated < 1
    if L==1000000:
        assert outer < F(1,10**9)
        print(f"outer loss budget {float(outer):.10e}")
        assert (5*integrated+3*outer)**2 < F(25,10**8)
    return integrated,width,6*integrated+width+4*outer

cases=[
(100000,F(6,100),F(54,100),F(14,1000)),
(200000,F(5,100),F(61,100),F(5,1000)),
(500000,F(3,100),F(67,100),F(15,10000)),
(1000000,F(2,100),F(70,100),F(63,100000)),
(2000000,F(2,100),F(76,100),F(29,100000)),
(10000000,F(1,100),F(83,100),F(49,1000000))]
print(" L   d   rho   sum D_j    width    effect cost   choice")
for L,d,rho,cap in cases:
    for sign in (1,-1):
        r,w,c=evaluate(L,d,rho,sign)
        assert c < cap, (L,sign,float(c))
        if L==1000000:
            assert r<F(97,1000000) and w<F(46,1000000)
        print(f"{L} {float(d):.2f} {float(rho):.2f} {float(r):.10e} {float(w):.10e} {float(c):.10e} {sign:+d}")
print(" L=1000000 minus setting. Radius, potential, kinetic, packet-width and outer envelopes")
evaluate(1000000,F(1,50),F(7,10),-1,True)
# Flight-independent readout intervals in the Reference example.
cap=F(63,100000)
for sign in (1,-1):
    centers=[(1+F(-7-24*sign,25)/q)/2 for q in (root_down(F(2)),root_up(F(2)))]
    lo,hi=min(centers)-cap,max(centers)+cap
    assert (lo>F(6096,100000) and hi<F(6223,100000)) if sign==1 else (lo>F(73978,100000) and hi<F(74105,100000))
assert 2*root_up(F(2))*cap<F(18,10000)
print("PASS both finite flag intervals and propagated quadrature error")
print("All comparisons used exact fractions. Displayed decimals are rounded.")

