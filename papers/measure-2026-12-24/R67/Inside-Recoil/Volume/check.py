"""Operator norm bound evaluated by outward-rounded Arb arithmetic."""
from flint import arb as A, ctx
from math import ceil,pi
import numpy as np
ctx.prec=192
def bound(h,Q,L,R):
    P=L*Q
    k=h*P
    E=h*(P**2+Q**2+R**2).sqrt()
    v=k/E
    scale=Q**2*h**4/E
    M,N,T=72*scale,30*scale,25*scale
    l,r,s=2*M/v,2*N/v,2*T/v
    g=3*A.pi()
    d=g+l
    dd=d**2+r
    ddd=d**3+3*d*r+s
    z=v*d+M
    zd=v*dd+M*d+N
    zdd=v*ddd+M*dd+2*N*d+T
    err=9/(E*v)*(dd+2*v*zd+zdd/E+2*M*z)
    return err**2,E,v
def fmt(x):return x.str(9)
print('Positive expansion branch. Uniform squared norm budget for an incomplete crossing.')
H=A(1)/8
Q=A(8192)
for L in [64,128,256,512,1024,2048,4096]:
    loss,E,v=bound(H,Q,A(L),A(0))
    print('P/Q=%4d E=%s, v=%s, loss at most %s'%(L,fmt(E),fmt(v),fmt(loss)))
    if L==2048:
        assert loss<A('.00001')
        P=L*Q
        rho=(P**2+(3*A.pi()/H)**2+2*Q**2)/(2*P**2)
        ratio=(3*9*H/(v*A(6).sqrt())).exp()
        print('V0=P=',P,'density upper',fmt(rho),'final to initial volume',fmt(ratio))
        assert rho<A('.501')
print("Equal-area sign profile. Sum of crossing and phase loss bounds for P/Q=256.")
for j in (3,4,5,6,8,10):
    h=A(1)/2**j
    Q=A(ceil(2*pi/3*2**(3*j)))
    a=A.pi()/(6*Q*h**3)
    cross,_,_=bound(h,Q,A(256),A(0))
    errors=[1-((1+2*(2*Q*a*(fn(2*h)-2*fn(h))-2*k*A.pi()/3).cos())/3)**2
            for k,fn in [(-1,A.tanh),(1,A.tan)]]
    total=cross+max(errors)
    print('1/%d'%2**j,fmt(cross),fmt(total))
    assert total<51*h**4
# Sample derivatives in the transition zone independently by finite differences.
print('Sampled derivative checks in the transport tube')
for h in (1/8,1/32,1/128):
    u=np.linspace(-6,6,120001)
    t=np.clip(3-np.abs(u),0,1)
    b=.25*t*t*(3-2*t)
    for fn in (np.cos,np.cosh):
        g=1/fn(h*u)**2
        D=1-b*b*g
        up=D**(-.5)
        dg=np.gradient(g,u)*up
        ddg=np.gradient(dg,u)*up
        assert D.min()>.875 and np.abs(np.gradient(D,u)).max()<.55
        assert max(abs(g-1))<144*h*h and max(abs(dg))<60*h*h and max(abs(ddg))<50*h*h
    print('1/%3d: derivative and positivity bounds passed'%int(1/h))
print('The inequalities are written operator estimates. This program does not discretize spacetime.')
