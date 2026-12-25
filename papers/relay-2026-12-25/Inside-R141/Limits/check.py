"""Two independent uniform inspection windows. Average each before taking the ratio."""
import os
for k in ('OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','OMP_NUM_THREADS'):os.environ[k]='1'
from math import comb,pi
from fractions import Fraction as F
import numpy as np

def diagonal(frame,L):
    return frame.T@np.diag(np.r_[np.zeros(L),np.ones(len(frame)-L)])@frame

def sine(m):
    a=np.arange(1,m)
    return (2/m)**.5*np.sin(pi*np.outer(a,a)/m)

def conditional(n,d,kind):
    m=n+2
    l,r=2+d,4+3*d
    V=sine(m)
    p=V[0]**2
    assert abs(p.sum()-1)<1.e-12
    assert abs(np.sum((V[:l]**2)@p)-(l+.5)/m)<1.e-12
    Z=V.copy()
    Z[:l]=0
    rho=(Z*p)@Z.T
    def mass(frame,state,cut):
        A=np.sum(frame*(state@frame),axis=0)
        return A@np.diag(diagonal(frame,cut))
    C=mass(V,rho,r)
    if kind=='one':D=mass(sine(m-1),rho[1:,1:],r-1)
    elif kind=='twin':D=C
    else:
        H=np.diag(np.ones(n)*.5,1)+np.diag(np.ones(n)*.5,-1)
        H[0,0]=.37
        _,W=np.linalg.eigh(H)
        D=mass(W,rho,r)
    return (C+D)/2,1 if kind=='twin' else .5

def closed(n,d,kind):
    # Exact value also for the minimal number of modes.
    h,L,r=4*d+5,d+2,3*d+4
    m=n+2
    p=1-F(2*L+1,2*m)
    E=p*(1-F(2*r+1,2*m))-F(int(n==h),2*m*m)
    O=p*(1-F(2*r-1,2*(m-1)))
    return E if kind=='twin' else (E+O)/2

if __name__=='__main__':
    count=0
    for d in range(1,14):
        for n in range(4*d+5,4*d+18):
            for kind in ['one','twin']:
                assert abs(conditional(n,d,kind)[0]-float(closed(n,d,kind)))<2.e-12
                count+=1
    print(count,'closed vs direct checks including shortest paths')
    print('d=2, flat links, infinite uniform averages of first time and delay')
    print('n    min both*     one         twin        split .37   success if both (one, twin, split)')
    for n in (16,32,64,128,256,512):
        d=2
        bound=1-(d+2.5+2*(3*d+4))/(n+2)
        table=[conditional(n,d,k) for k in ['one','twin','split']]
        a,b,c=[x for x,_ in table]
        assert abs(a-float(closed(n,d,'one')))<2.e-12 and abs(b-float(closed(n,d,'twin')))<2.e-12
        assert min(a,b)>=bound-1.e-12
        print('%3d   %.6f     %.6f    %.6f    %.6f      %.1f  %.1f  %.1f'%(
           n,max(bound,0),a,b,c,*(y for _,y in table)))
    print('* Lower bound for one and twin. Success values use the spectral theorem.')
    print('d=2, spin profile. Max probability of not yet being in a recovery mode')
    for n in [20,32,64,128]:
        fail=sum(F(comb(n,k)*3**k,4**n) for k in range(13))
        print('n=%3d    p>=0.75    %.6e'%(n,float(fail)))
