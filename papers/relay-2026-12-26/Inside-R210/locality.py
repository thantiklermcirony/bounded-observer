"""Test the harmonic weights, finite lower bound, strip estimates and a compact filter."""
from math import log, sin, cos, atan, exp, pi, sqrt
from scipy.optimize import minimize_scalar
from scipy.integrate import quad
import numpy as np
def w(B,R,y):
    return 2/pi*atan(y/(2*R+pi/(2*B)))
def optimum(B,R,m,p):
    c=log(2/(p*sin(pi*m/(2*B))))
    def cost(z):
        return (B*exp(z)+c)/w(B,R,exp(z))
    opt=minimize_scalar(cost,bounds=(-18,18),method='bounded')
    assert opt.success and -17<opt.x<17
    return exp(opt.x),-log(2)-opt.fun
rng=np.random.default_rng(210)
for j in range(96):
    B,R,y,scale=rng.uniform(.5,5,4)
    a=pi/(2*B)
    r=quad(lambda t:4*y/(pi*((2*t+a)**2+y*y)),R,np.inf)[0]
    assert abs(r-w(B,R,y))<1e-11
    u=rng.uniform(.1,.9)*pi
    left=exp(pi*R/(5*scale))
    p=quad(lambda t:sin(u)/pi/((t-cos(u))**2+sin(u)**2),left,np.inf)[0]
    assert abs(p-atan(sin(u)/(left-cos(u)))/pi)<1e-10
    # Compact spectrum, D(x)=sum positive coefficients times cos(kx).
    k=rng.uniform(0,B,14)
    E=k+(B-k)*rng.random(14)
    wt=rng.random(14)
    wt/=wt.sum()
    m=np.min(E)
    b=wt*np.sin(a*E)
    assert np.sum(b*np.cosh(k*y))>=sin(a*m)-1.e-12
    # Poisson-weighted cost evaluated at finitely many radii by a lower sum.
    rad=np.geomspace(.01,5,27)
    cost=w(B,rad[-1],y)*0
    # On each interval log(2/|D|) >= log(2/sum b).
    cost=sum((w(B,x,y)-w(B,z,y))*log(2/sum(b)) for x,z in zip(rad[:-1],rad[1:]))
    assert cost<=B*y+log(2/sin(a*m))
print('96 Poisson integrals, 96 strip weights and 96 positive spectral mixtures checked.')
for R in [.05,.2,.5,1,2,4]:
    B=2.
    y,logmin=optimum(B,R,1.,.25)
    assert abs(w(B,R,y)*(-log(2)-logmin)-(B*y+log(2/(.25*sin(pi/4)))))<1e-10
    print('B=2 m=1 p=.25 R=%4.2f   y=%.5f   error must exceed %.5e'%(R,y,exp(logmin)*.9999))
# log-integral test on shells. Exact lower weights for L(R)=R versus sqrt(R).
for j in [1,2,4,8,16,32,56]:
    def shell(n):
        r=2.**n
        return w(2,r,1)-w(2,2*r,1)
    lin=sum(shell(n)*2**n for n in range(j))
    sub=sum(shell(n)*sqrt(2**n) for n in range(j))
    assert lin>=.08*j and sub<1.
    print('shells %2d   linear %.6f   square root %.6f'%(j,lin,sub))
# The finite convolution uses the same dyadic multiplicities as the written proof.
for alpha in [.45,.75,.94]:
    for j in range(1,17):
        halfwidth=2.**(1-j)
        n=int(np.ceil((4*(2.**(j+1))**alpha+j*j)/log(2)))
        for t in np.linspace(2.**j,2.**(j+1),83):
            factor=abs(np.sinc(t*halfwidth/pi))
            assert factor<=.5 and n*log(factor)<=-4*t**alpha-j*j
print('3984 compact filter bounds checked on 16 dyadic intervals for each of 3 weights.')
