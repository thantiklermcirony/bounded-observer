"""Lagged predictive information. Numpy estimates and independent Arb inequalities."""
from math import comb, tanh, log, cosh
import numpy as np
from scipy.special import logsumexp, xlogy
from scipy.optimize import brentq
from flint import arb, ctx

N=450
H=N//2
T=2048

def build(a):
    x=np.arange(-H,H+1)/H
    b=np.array([log(comb(N,j))-N*log(2) for j in range(N+1)])
    v=N*np.log(np.cosh(a*x))
    pi=np.exp(b+v-logsumexp(b+v))
    p=np.exp(b[None,:]+N*a*np.outer(x,x)-v[:,None])
    p/=p.sum(axis=1)[:,None]
    flux=p*pi[:,None]
    assert np.max(abs(flux-flux.T))<1e-12
    return x,pi,p

def table(a):
    x,pi,P=build(a)
    h=-xlogy(pi,pi).sum()
    vals=[]
    for k in (1,4,16,64,256,1024,2048):
        W=np.linalg.matrix_power(P,k)
        assert np.max(abs(W.sum(axis=1)-1))<1e-11
        w=W/W.sum(axis=1)[:,None]
        val=(h+pi@xlogy(w,w).sum(axis=1))/log(2)
        assert val>-1e-10
        vals.append(max(0.,val))
    assert np.max(np.diff(vals))<1e-10
    print('%.9f'%a,*('%.8f'%z for z in vals))

def barrier(a):
    m=brentq(lambda x:tanh(a*x)-x,1e-8,1.)
    D=2*log(cosh(a*m))-a*m*m
    print('%.9f %.9f %.9f'%(a,m,D))

def trial(a):
    # Floating point only suggests an odd, strictly increasing rational witness.
    x,pi,P=build(a)
    v=x.copy()
    for k in range(112):v=P@v
    v=(v-v[::-1])/(v[-1]-v[0])
    u=[int(round(1e12*t)) for t in v]
    assert all(u[j]<u[j+1] for j in range(N))
    assert all(u[j]==-u[N-j] for j in range(N+1)) and u[-1]==10**12
    return [arb(t)/10**12 for t in u]

def check(num,den,rho,cap,acc,low=False):
    # Binomial transition on each positive starting count, evaluated with
    # interval enclosures of exp(2 A x). Negative starts follow by symmetry.
    ctx.prec=128
    v=trial(num/den)
    a=arb(num)/den
    C=[arb(comb(N,j)) for j in range(N+1)]
    r=arb(rho)/10**7
    total=C[H]
    mass=arb(0)
    for i in range(H+1,N+1):
        z=a*(i-H)/H
        t=(2*z).exp()
        w=2*C[i]*z.cosh()**N
        total+=w
        mass+=v[i]**2*w
        y=C[N]*v[N]
        for j in range(N-1,-1,-1):y=y*t+C[j]*v[j]
        pv=y/(1+t)**N
        if low: assert pv>r*v[i]
        else: assert pv<r*v[i]
    if low:
        assert mass/total>arb(99576)/100000
        p=(1+(arb(99576)/100000)*r**T)/2
        assert p>arb(acc)/10**7
        assert 1+(p*p.log()+(1-p)*(1-p).log())/arb(2).log()>arb(cap)
        relation='above'
    else:
        d=((r-1)*T).exp()
        assert N*d*d/arb(2).log()<arb(cap)
        assert (1+d)/2<arb(acc)/10**7
        relation='below'
    print('%s/%s'%(num,den),relation,'ratio',rho,'/ 10^7, bits',cap,'accuracy',acc,'/ 10^7')

if __name__=='__main__':
    print('N=450 estimates. A then predictive bits at lags 1, 4, 16, 64, 256, 1024, 2048')
    for a in (1.,1.043122863,1.05,1.08,1.1025,1.15,1.25):table(a)
    print('A, positive fixed point, large-N exponent at fixed A')
    for a in (1.043122863,1.05,1.08,1.1025,1.15,1.25):barrier(a)
    print('Certified bounds for lag 2048 and Poisson mean 2048')
    check(1043122864,10**9,9941860,'3e-8',5000040)
    check(21,20,9958710,'3e-5',5001100)
    check(441,400,9999338,'0.652',9347500,True)
