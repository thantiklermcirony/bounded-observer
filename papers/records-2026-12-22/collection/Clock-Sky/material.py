"""Finite operator checks, homogeneous principal symbol, and two local signal laws."""
import numpy as np
from scipy.integrate import quad
from math import sqrt,pi
rng=np.random.default_rng(211221)
def near(a,b,eps=2e-10):
    assert np.max(abs(a-b))<eps
def basis(d):
    u=np.eye(d,dtype=complex)
    for i in range(1,d):
        for j in range(i):
            t=np.outer(u[i],u[j])/sqrt(2)
            yield t+t.T
            yield 1j*(t-t.T)
        yield np.diag([1.]*i+[-i]+[0.]*(d-i-1))/sqrt(i*(i+1))
for d in [2,4,8,16]:
    t=np.array(list(basis(d)))
    flat=t.reshape(-1,d*d)
    near(flat.conj()@flat.T,np.eye(d*d-1))
    C=(d*d-1)/d
    near(np.einsum('ijk,ikl->jl',t,t),C*np.eye(d))
    a=1/(4*C)
    for _ in range(12):
        s=rng.uniform(1/3,2)
        v=rng.standard_normal((d,d))+1j*rng.standard_normal((d,d))
        M=(v+v.T.conj())*.0001
        vec=np.einsum('kij,ji->k',t,M).real
        op=((s+.75*s*s+np.trace(M).real/d)+a*C*s*s)*np.eye(d,dtype=complex)
        op+=np.einsum('k,kij->ij',vec/s,s*t)
        near(op,(s+s*s)*np.eye(d)+M)
print('4 defining sectors; 48 Casimir and operator reconstructions passed')
# Verify positivity and speed bounds in examples by diagonal Hessian of base and low-rank change.
# h(x)=x^2 b(1/x-1), chi(x)=h(x)/x. b=64t^3(1-t)^3
def pulse(t):
    u=t*(1-t);p=1-2*t
    return 64*u**3,192*u**2*p,384*u*p*p-384*u*u
def signal(d,delta):
    C=(d*d-1)/d;a=1/(4*C)
    # N has multiplicities d/4, d/2, d/4. Its traceless coefficient length is sqrt(d/2).
    r=sqrt(d/2)
    lo=1e9;speed=0;slow=1e9
    for t in np.linspace(0,1,67):
        x=1/(1+t);g,g1,g2=pulse(t)
        h=x*x*g;hp=2*x*g-g1;hpp=2*g-2*g1/x+g2/x**2
        y=x*g;yp=g-g1/x;ypp=g2/x**3
        for u in np.linspace(-1,1,23):
            p=x*sqrt(C)*np.array([u,sqrt(max(0,1-u*u))])
            q=np.r_[x,p]
            # transverse unused group directions have Hessian 2a and are represented by axis 3
            v=np.r_[1+1.5*x+delta*(hp+r*yp*p[0]),2*a*p+[delta*r*y,0.]]
            H=np.diag([1.5,2*a,2*a,2*a])
            H[0,0]+=delta*(hpp+r*ypp*p[0])
            H[0,1]=H[1,0]=delta*r*yp
            lo=min(lo,np.linalg.eigvalsh(H)[0])
            assert lo>0
            v=np.r_[v,0.];q=np.r_[q,0.]
            A=np.linalg.inv(H); assert v@A@v>q@v>0
            # explicit K, below the time Hessian with midpoint parameter
            n=q@v;R=A-np.outer(q,q)/n
            K=np.outer(q,q)/n+.5*(R-np.outer(R@v,R@v)/(v@R@v))
            near(K@v,q,1e-7)
            W=np.linalg.cholesky(H)
            modes=np.linalg.eigvalsh(W.T@K@W)
            assert modes[0]>0 and modes[-1]<1
            speed=max(speed,sqrt(modes[-1]));slow=min(slow,sqrt(modes[0]))
    print('dimension',d,'delta %.1e minimum Hessian %.8f speed sample [%.8f, %.8f]'%(delta,lo,slow,speed))
signal(4,1e-5);signal(1024,1e-10)
# At either strength the local nonlinear correction makes the joint phase vanish.
for delta in [1e-3,1e-5,1e-10]:
    def three(v):
        s=1/v; base=s+s*s; shift=delta*s*s*pulse(v-1)[0]
        a,b,d=map(sqrt,[base,base+shift,base+2*shift])
        # Equalities written with rationalized differences, not by subtracting large phases.
        mixed=-2*shift**2/((a+b)*(b+d)*(a+d))
        correction=2*(shift/(a+b))**2
        alt=mixed+correction/(2*b-a+d)
        return 2*mixed/sqrt(3),2*alt/sqrt(3),correction
    def integral(j):return quad(lambda v:three(v)[j]/delta**2,1,2,epsabs=1e-12)[0]*delta**2
    scale=-pi/(2*integral(0));err=scale*integral(1)
    assert abs(err)<1e-12 and scale>0
    print('delta %.1e quarter-turn scale %.8g, absolute competing phase below 1e-12'%(delta,scale))
# Change the independently calibrated spectator, not the unknown pair term.
# Normalized baseline r, one-bit addition j, and fixed compensating density C.
delta=1.e-5
def sweep(v,k,kind):
    s=1/v;r=s+s*s
    j=delta*s*s*pulse(v-1)[0]
    a,b,d=[sqrt(r+i*j+k*s*s) for i in range(3)]
    base=-2*j*j/((a+b)*(b+d)*(a+d))
    comp=2*(j/(sqrt(r+j)+sqrt(r)))**2
    change=comp/(sqrt(r+2*j+comp+k*s*s)+d)
    return (base+kind*change)/delta**2
def rate(k,kind):
    return quad(lambda v:sweep(v,k,kind),1,2,epsabs=1e-12)[0]
def phase(k,kind):return -.5*pi*rate(k,kind)/rate(0,0)
# Act on B conditioned on A=1. X and Y are read using separately calibrated bases.
# P(Y=+1 | A=1)=(1-sin D)/2, and we keep every A=1 in a conditional run.
for k in (0,.25,1,2,4,8,20):
    d0,d1=phase(k,0),phase(k,1)
    if k:assert -pi/2 <d0<0<d1<pi/2
    print('background %.2f joint phases %.8f %+.8f; Y+ given A1 %.8f %.8f'%
       (k,d0,d1,(1-np.sin(d0))/2,(1-np.sin(d1))/2))
