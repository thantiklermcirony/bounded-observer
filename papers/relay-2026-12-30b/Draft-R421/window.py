"""Checks for Window.md. Synthetic finite examples only."""
from math import pi, sqrt, exp
import numpy as np
from scipy.stats import binom
from record import X, Z, quadrature, selector

# Exact time integral using a finite spectral expansion.
def average(H,v,w):
    lam,U=np.linalg.eigh(H)
    c=(w.conj()@U)*(U.conj().T@v)
    gaps=lam[:,None]-lam[None,:]
    K=np.exp(-1.75j*gaps)*np.sinc(gaps/(4*pi))
    return (c@K@c.conj()).real

A=np.array([[1.,2.,1j,0.],[2.,0.,1.,-1.],[-1j,1.,3.,1.],[0.,-1.,1.,0.]])
B=np.diag([-1.,-1.,0.,2.])
v=np.array([1.,1j,1.,1.])/2
w=np.array([1j,1.,-1.,1.])/2
blocks=[[0,1],[2],[3]]
limit=sum(average(A[np.ix_(s,s)],v[s],w[s]) for s in blocks)
print('Window average with a degenerate slope. Common limit %.8f'%limit)
for D in (10.,100.,1000.,10000.,100000.):
    errors=[abs(average(A+d*B,v,w)-limit) for d in (-D,D)]
    assert max(errors)<10/D
    print('%6g max error %.8f'%(D,max(errors)))

# Shifted single writer started at negative Z. Only left amplitude is blank.
def blank(d,n=7,M=5):
    C=np.diag([pi/4*sqrt(j*(n+1-j)) for j in range(1,n+1)],1)
    left=np.diag(np.arange(n+1)<(n+1)//2)
    ans=0.
    for weight,tau in selector(M,1.):
        H=np.kron(C+C.T,np.eye(2))+tau*np.kron(left,(X+d*(Z-np.eye(2)))/2)
        vals,U=np.linalg.eigh(H)
        prob=sum(abs(U@(np.exp(-2j*vals)*U[1].conj()))[:n+1]**2)
        ans+=weight*prob
    return ans
print('Negative Z launch, n=7, M=5. Limiting blank probability 0.64')
for d in [1.,100.,1e4]:
    print('%6g blank %.8f'%(d,blank(d)))
assert abs(blank(1e4)-.64)<1e-6

# Conditional counts after the finite selectors. No simulation noise.
def moments(d,g,m,M):
    k=g/sqrt(2)
    a,_,b=quadrature(d,k,selector(M,k))
    counts=np.arange(m+1)
    S=2*counts/m-1
    p=np.outer(binom.pmf(counts,m,(1+b)/2),binom.pmf(counts,m,(1+a)/2))
    assert abs(p.sum()-1)<1e-11
    e=2*(1-S[:,None])+1j*sqrt(2)*S[None,:]
    x=g/(g-1j*d)
    V=6/m+24/M**2
    assert np.sum(p*abs(e-x)**2)<=V+1e-13
    y=.5+(e-.5)/np.maximum(1.,2*abs(e-.5))
    assert np.max(abs(y-.5))<.50000001
    assert np.max(abs(y-x)-abs(e-x))<1e-12
    # Op norm of the conditional mean block error.
    err=abs(np.sum(p*y)-x)
    assert err<sqrt(V)
    return err
for m,M in [(8,8),(32,32),(128,64)]:
    err=max(moments(d,1.7,m,M) for d in [0.,.3,2.,-3.,50.,-1e4])
    print('m=%d M=%d, max sampled conditional block error %.8f'%(m,M,err))
m,M,n=1024,128,4194303
clock=4*sqrt(m/(pi*n))+exp(-n*pi*pi/64)+sqrt(2)*pi*(n+1)/16*exp(-(n-1)*pi*pi/64)
total=clock+sqrt(6/m+24/M**2)/2
print('m=%d M=%d n=%d upper bound for half trace distance %.8f'%(m,M,n,total))
print('Probes and selectors alone require 2^%d dimensions.'%(2*m*8))
