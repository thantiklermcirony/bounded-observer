"""Homogeneous quantum source. Arb verifies constants, DOP853 checks projections."""
from flint import arb as A, ctx
ctx.prec=192
P=2**34
D=A(1)/2**14
pi=A.pi()
assert A('1.16')*32*pi<118
assert A('1.16')*64*pi<236
R0=2*1024+5+118
C=12+2*118+236
S=(2*R0+C)*A('0.04').exp()
eps=A(5050)/P
assert S<5050 and eps<A('0.01')
assert A('0.009').exp()<A('1.01')
def f(a):
    return (1+a**-2).sqrt()+(4+a**-2).sqrt()
def v(a):
    return (1/(1+a**2).sqrt()+1/(1+4*a**2).sqrt())/a
assert f(A(1))<A('3.651') and f(A('1.01'))>A('3.6')
assert v(A(1))<A('1.16') and v(A('1.01'))>A('1.13')
assert f(A('0.01').exp())>A('3.6') and v(A('0.01').exp())>A('1.13')
assert D*eps/A('0.048')<A('1e-6')
assert D*(A('3.661')+A('1.17'))/2<A('0.00023')
assert (A('3.59')*D/3).sqrt()>A('0.008')
assert f(A(1))>A('3.65')
assert (A('3.64')*D/3).sqrt()*A('-0.027').exp()>A('0.0083')
assert D*A('3.59')*A('-0.027').exp()>A('0.00021')
assert D*A('3.661')<A('0.00023') and D*A('1.17')<A('0.000072')
assert D*A('1.12')*A('-0.027').exp()>A('0.000066')
assert (A('3.661')*D/3).sqrt()+D*(A('3.661')+A('1.17'))/2<A('0.009')
assert 3*A('0.009')**2<A('0.00026') and D*(A('3.661')+A('1.17'))/2<A('0.00026')
assert ((3*A('1.16'))+3*(A('3.651')+A('1.16')))/2<10
ratio=D*(1/A('0.048')+1)/(1-A('0.06')-10*D)
assert ratio<A('0.0015')
g=A('0.0015')*eps
assert g<A('4.41e-10') and 3*g<A('1.33e-9')
assert 50*g<A('2.21e-8') and 5050*g<A('2.23e-6')
assert 5050*g*5/2<A('5.57e-6')
print("Arb 192 bits. P=2^34, rms launch offset <=1024, interaction norm <118.")
print("Both rates in (0.0083,0.009), absolute rate derivatives <0.00026.")
print("Density in (0.00021,0.00023), pressure in (0.000066,0.000072).")
print("Residual ceiling",S.str(12),"normalized source budget",eps.str(12))
print("Metric gain before rounding",ratio.str(12),"log-scale and rate budget",g.str(12))
print("Path or central crossing budget",(3*g).str(12),"crossing phase budget",(50*g).str(12))
print("Any fixed effect, same slice",(5050*g).str(12),"respective crossings",(5050*g*5/2).str(12))

import numpy as np
from scipy.integrate import solve_ivp
from math import sqrt,exp
D=2.**-14
w=1/64
def central(alpha):
    # h=Hc/P, v=Kc/P (also central relative speed), z=-dv/dalpha
    i=exp(-2*alpha)
    x,y=sqrt(1+i),sqrt(4+i)
    h=x+y
    v=i*(1/x+1/y)
    z=2*v-i*i*(1/x**3+1/y**3)
    return i,h,v,z,1/x,2/y

def example(N,sign,frozen):
    # Project the relative coordinate onto 2N+1 modes.
    # The exact Fourier coefficients of b_w enter before projection.
    I=np.arange(-N,N+1)
    n0=round(P/(2*np.pi))
    r=float(2*pi*n0-P)+I*2*np.pi
    pair=2*w*(I[:,None]-I[None,:])
    b=np.sinc(pair)+(np.sinc(pair+1)+np.sinc(pair-1))/2
    SWAP=np.eye(4)[[0,2,1,3]]
    gate=sign*np.pi/2*b
    assert abs(np.linalg.eigvalsh(gate)).max()<=np.pi/(2*w)+1e-12
    # States are arrays with one row per mode and columns for code x pointer.
    amp=np.cos(I*np.pi/(2*N+2))*np.exp(-2j*np.pi*I*.12)
    amp/=np.linalg.norm(amp)
    assert np.linalg.norm(amp*r)<1024
    psi0=amp[:,None]*np.ones((1,4))/2
    m=np.array([P,2*P],float)[:,None,None]
    dm=np.array([5,-5])[:,None,None]*np.array([1,1,-1,-1])[None,None,:]
    def matter(alpha,psi):
        i,h,v,z,U,V=central(alpha)
        # Rationalization avoids subtracting numbers of order P.
        he=np.sqrt((m+dm)**2+i*(P+r[:,None])**2)
        hc=np.sqrt(m*m+i*P*P)
        dr=i*r[:,None]*(2*P+r[:,None])
        dE=(dm*(2*m+dm)+dr)/(he+hc)
        dK=(dr-i*P*P/hc*dE)/he
        mix=(gate@psi)@SWAP
        H=dE.sum(axis=0)*psi+(central(0)[2] if frozen else v)*mix
        K=dK.sum(axis=0)*psi+(0 if frozen else z)*mix
        E1=np.vdot(psi,H).real
        K1=np.vdot(psi,K).real
        return H,K,E1,K1,h+E1/P,v+K1/P,v,U,V
    init=matter(0,psi0)
    def solve(back):
        # Eliminate the common energy phase from both evolutions.
        E=init[4] if back else central(0)[1]
        A0=sqrt(D*E/3)
        y0=np.r_[0.,0.,A0,A0,0.,0.,0.,0.,psi0.ravel()]
        def ode(t,y):
            x,b,A,B=y[:4].real
            psi=y[8:].reshape(-1,4)
            H,K,E1,K1,e,k,v,U,V=matter(x,psi)
            if not back:e,k=central(x)[1:3]
            rho,p=D*exp(-x-2*b)*np.array([e,k])
            return np.r_[A,B,-A*(A+2*B)+(rho+p)/2,
                         -B*(A+2*B)+(rho-p)/2,v,U,V,-A*K1,-1j*H.ravel()]
        def crossing(t,y):return y[4].real-1
        o=solve_ivp(ode,(0,1),y0,method="DOP853",rtol=2e-12,atol=1e-14,
                    dense_output=True,events=crossing)
        assert o.success and len(o.t_events[0])==1
        return o
    active=solve(True)
    fixed=solve(False)
    t=active.t_events[0][0]
    T=fixed.t_events[0][0]
    assert abs(T-.871569300010)<1e-11 and abs(T-t)<1.33e-9
    mshift=wdiff=0.
    for s in np.linspace(0,1,65):
        y=active.sol(s)
        z=fixed.sol(s)
        x,b,A,B,dist,U,V,work=y[:8].real
        psi=y[8:].reshape(-1,4)
        H,K,E1,K1,e,k,v,_,_=matter(x,psi)
        assert abs(np.vdot(psi,psi)-1)<1e-9
        assert np.linalg.norm(H)<=2525 and np.linalg.norm(K)<=5050
        assert abs(2*A*B+B*B-D*exp(-x-2*b)*e)<2e-14
        assert abs(E1-init[2]-work)<1e-8
        assert abs(y[4]-z[4])<1.33e-9 and max(abs(y[5:7]-z[5:7]))<4.41e-10
        mshift=max(mshift,max(abs(y[:4]-z[:4])))
        wdiff=max(wdiff,np.linalg.norm(y[8:]-z[8:]))
    assert mshift<4.41e-10 and wdiff<2.23e-6
    assert np.linalg.norm(active.sol(t)[8:]-fixed.sol(T)[8:])<5.57e-6
    return mshift,wdiff,abs(t-T)
print("Floating checks. 65 slices each. Norm, constraint, pressure work and comparison.")
for n,sgn,frozen in [(8,0,False),(8,1,False),(8,-1,False),(8,1,True),(24,1,False)]:
    geom,state,dt=example(n,sgn,frozen)
    print("modes %2d  sign %+d  frozen %d  sampled metric %.2e  vector %.2e  crossing shift %.2e"%
           (2*n+1,sgn,frozen,geom,state,dt))
