"""From the local projector to the entire spectrum, computed in two ways."""
from math import cos,pi,atanh,tanh,log,cosh
import numpy as np

def check(v,k):
    a,b=(1+v)/2,(1-v)/2
    u=np.array([0,1,-1,0])/np.sqrt(2)
    w=np.array([b,0,0,-a])/np.hypot(a,b)
    h=np.outer(u,u)+np.outer(w,w)
    H=sum(np.kron(np.eye(2**i),np.kron(h,np.eye(2**(k-2-i)))) for i in range(k-1))
    bits=(np.arange(2**k)[:,None] >> np.arange(k-1,-1,-1))%2
    walls=bits.sum(axis=1)
    p=a**(k-walls)*b**walls
    assert abs(p@((-1.)**walls)-v**k)<1e-13
    # Build independent spin heat bath. Rows are starting configurations.
    Q=np.zeros_like(H)
    for index,row in enumerate(bits):
        spin=np.r_[1,np.cumprod(1-2*row)]
        for i in range(1,k):
            mean=tanh(atanh(v)*(spin[i-1]+spin[i+1]))
            rate=(1-spin[i]*mean)/2
            Q[index,index^(3<<(k-i-1))]=rate
            Q[index,index]-=rate
    vec=np.sqrt(p)
    assert abs((H*vec[None,:]+vec[:,None]*Q)).max()<1e-13
    assert abs(p@Q).max()<1e-13
    assert abs(Q.sum(axis=1)).max()<1e-13
    gam=2*v/(1+v*v)
    target=np.zeros(1)
    for j in range(1,k):
        target=np.r_[target,target+(1-gam*cos(j*pi/k))]
    target.sort()
    err=0.
    for parity in (0,1):
        mask=walls%2==parity
        vals=np.linalg.eigvalsh(H[np.ix_(mask,mask)])
        err=max(err,abs(vals-target).max())
    assert err<1e-11
    return len(target)*2

print('Full spectra in both sectors, direct spin update and projector similarity')
print('k   overlaps   eigenvalues checked    absolute tolerance')
for k in range(2,10):
    count=sum(check(v,k) for v in (.025,.25,.6,.8,12/13,24/25,.97))
    print(f'{k}   7          {count:5d}                  1e-11')
print('Adjacent sizes at the first dip, k=N')
print('n    N          1-gamma       N^2 gap     parity mean')
for n in (2,3,4,10,50,200,1000):
    N=n*(n+1)
    missing=1/(8*N*N+4*N+1)
    v=2*N/(2*N+1)
    assert abs(1-2*v/(1+v*v)-missing)<1e-15
    gap=missing+2*(1-missing)*np.sin(pi/(2*N))**2
    print(f'{n:4d} {N:7d}  {missing:14.7e}  {N*N*gap:10.7f}  {np.exp(-N*np.log1p(.5/N)):.8f}')
    assert abs((1/cosh(log(1+1/n)))-v)<1e-15
print(f'Limit                         {pi**2/2+1/8:10.7f}  {np.exp(-.5):.8f}')
# Different coefficients on the two local projectors preserve the kernel.
print('Same two zero modes, changed two-site gap')
for alpha,beta in ((1.,1.),(.3,1.),(.9,.45)):
    u=np.array([0,1,-1,0])/np.sqrt(2)
    w=np.array([1,0,0,-9])/np.sqrt(82)
    h=alpha*np.outer(w,w)+beta*np.outer(u,u)
    es=np.linalg.eigvalsh(h)
    assert np.allclose(es,sorted([0.,0.,alpha,beta]))
    print(f'even {alpha:.2f} odd {beta:.2f} gap {es[2]:.2f}')
