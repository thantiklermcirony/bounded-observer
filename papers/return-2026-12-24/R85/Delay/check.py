"""R85. Numerical checks accompany the written estimates. Requires mpmath."""
from math import pi,log,atan,cos,sin,exp,sqrt,tan,comb,asinh
from cmath import exp as cexp
from fractions import Fraction as Q
import mpmath as mp

def residual(a,S,T):
    return (a*S-T)*(a*T-S)/4

# Compare both choices of orientation, including signs that vary with the node.
for j in range(1,301):
    u=j/65
    for g in (pi,2*log(4)/3):
        a=(u-1j*g)/(u+1j*g)
        for f in (1,-1):
            S,T=cexp(1j*f*j/3),cexp(-1j*j/9)
            p=abs(S-T)**2/4
            p0=g*g/(u*u+g*g)
            assert abs(residual(a,S,T)-S*T*a*(p-p0))<2e-15
            x,y=Q(j,301),Q(1,7)
            assert sum((k-y)*(l-y)*(x if k else 1-x)*(x if l else 1-x)
                       for k in (0,1) for l in (0,1))==(x-y)**2
print('PASS 1200 complex residual identities and exact paired observations')

# Points in the upper half-plane that give the same k.
# The harmonic estimate uses uniform w in [2,4].
a,b=2.,4.
g=pi
def measure(w):
    return (atan((b-w.real)/w.imag)-atan((a-w.real)/w.imag))/pi
def A(z):return (z-1j*g)/(z+1j*g)
def omega_constant(W):
    return (b-a)*min(r/(b+r)**2 for r in [1/W,W])/(2*pi*pi)
def sep0(U):
    return 2*pi*g/(U*U+(2*pi+g)**2)

W=4;U=2*log(W)
h=omega_constant(W);d0=sep0(U)
for j in range(1,401):
    v=pi/2*j/400
    u0=U*j/400
    u=u0+1j*v
    z=2j*pi-u
    w=cexp(u/2)
    t=cexp(z/2)
    assert abs(w*t+1)<1e-14 and abs((w-1/w)-(t-1/t))<1e-14
    s=A(u);r=A(z)
    assert min(abs(s-r),abs(1-s*r))>=d0
    assert min(measure(w),measure(t))>=2*h*v-1e-14
    K=.5/tan(v/4)
    assert K>=1/v
    # Julia inequality on the w half-plane for a simple rational contact.
    r0=exp(u0/2)
    k0=(r0-1/r0)/2
    k=(w-1/w)/2
    for shift in (0.1,1.,3.):
        f=lambda x:(x-1j*shift)/(x+1j*shift)
        deriv=(r0+1/r0)/4*2*shift/(shift**2+k0*k0)
        assert K*abs(f(k)-f(k0))**2<=deriv*(1-abs(f(k))**2)+3e-12
print('PASS paired continuation, both determinants, harmonic weight and Julia bounds')
print(f"Conservative proof constants h={h:.8f} d0={d0:.8f} for 0<=u0<=log(16), g=pi")
print(f"Minimum log(1/(sqrt(2)*RMS)) for the simple bound {4*log(8/d0)/(pi*h):.3f}")

# Upper construction. Gaussian integration with the exact moment sequence.
mp.mp.dps=105
q=mp.mpf
X=q(15)/8
rho=X*X/(2+X*X)
H=2/mp.pi
def moment(j):
    return q(comb(2*j,j))/((2*j+1)*4**j)
def quadrature(n):
    C=mp.matrix(n);D=mp.matrix(n)
    for i in range(n):
        for j in range(n):
            C[i,j]=moment(i+j)
            D[i,j]=moment(i+j+1)
    L=mp.cholesky(C)**-1
    nodes,V=mp.eigsy(L*D*L.T)
    w=[V[0,j]**2 for j in range(n)]
    assert all(0<x<1 for x in nodes) and min(w)>0
    for j in range(2*n):
        assert abs(sum(v*x**j for x,v in zip(nodes,w))-moment(j))<q('1e-64')
    lam=rho**(2*n)
    return [(q(0),lam)]+[(x,(1-lam)*v) for x,v in zip(nodes,w)]

def factors(pairs):
    def J(y):
        return H*y*sum(v/(1-x*y*y) for x,v in pairs)
    poles=sorted(1/mp.sqrt(x) for x,v in pairs if x)
    hi=2*poles[-1]
    while J(hi)<1:
        hi*=2
    def solve(lo,hi,goal):
        for _ in range(220):
            mid=(lo+hi)/2
            if J(mid)<goal:lo=mid
            else:hi=mid
        return (lo+hi)/2
    intervals=list(zip([q(0)]+poles,poles+[hi]))
    return ([solve(l,r,1) for l,r in intervals],
            [solve(l,r,-1) for l,r in intervals[1:]])
def reflect(x,fs):return mp.fprod((x-1j*z)/(x+1j*z) for z in fs)
def phaseSlope(x,fs):return sum(2*z/(x*x+z*z) for z in fs)
def P(x):return 1/(1+x*x)
def Qr(x):return (x-1j)/(x+1j)
print("Crossing magnitude g=pi, x in [3/4,15/8], slopes in x at 3/4")
print(" n   sampled_max_abs_p    upper_abs_p         slope1        slope2")
for n in (1,2,4,8,16):
    pairs=quadrature(n)
    cs,ct=factors(pairs)
    assert (len(cs),len(ct))==(n+1,n)
    upper=3*H*X*rho**(2*n)
    errs=[]
    for j in range(201):
        x=q(3)/4+(X-q(3)/4)*j/200
        actual=H*x*sum(v/(1+x*x*y) for y,v in pairs)
        target=H*mp.asinh(x)
        err=abs(P(actual)-P(target))
        assert err<=upper and abs(Qr(actual)-Qr(target))<=2*upper
        errs.append(err)
        if j%10==0:
            assert abs(reflect(x,cs)/reflect(x,ct)-Qr(actual))<q('1e-50')
            assert phaseSlope(x,cs)<=(n+1)/x and phaseSlope(x,ct)<=n/x
    def f(z):return float(z)
    print(f'{n:2d}    {f(max(errs)):.8e}     {f(upper):.8e}      {f(phaseSlope(q(3)/4,cs)):.6f}      {f(phaseSlope(q(3)/4,ct)):.6f}')
print('PASS moments through degree 31, product recovery, phase and rate envelopes, slope ceilings')
