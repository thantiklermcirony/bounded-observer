"""Exactly soluble massless partial pulse, compact spatial patch, n>0 pairs."""
import numpy as np
from math import pi
def parts(N,r):
    n=np.arange(1,N+1,dtype=float)
    # h(t)=1-cos t, q,p without 1/sqrt(2pi) at t=pi
    q=2/(n*n-(n%2==0))
    p=np.zeros_like(q)
    p[0]=pi/2
    # K(x)=(r-|x|)_+^3/(6r^2) so -K''=delta - tent_r
    k=(1-np.sinc(n*r/(2*pi))**2)/n**2
    e=((n*q)**2+p**2)/(2*pi)
    return e.sum(),(n*e).sum(),(n*((n*(q-2*k))**2+p**2)).sum()/(2*pi)
if __name__=='__main__':
    print('cutoff   nonzero mode energy   bare variance   patch variance at r=0.5')
    for m in [16,64,256,1024,4096,16384,65536,262144]:
        a,b,c=parts(m,.5)
        print(m,*('%.9f'%x for x in (a,b,c)))
    a0,b0,c0=parts(m//4,.5)
    assert abs(a-a0)<1e-5 and abs(b-b0-2*(np.log(4)-1.5/m)/pi)<1e-8 and abs(c-c0)<1.e-9
    for r in [.1,.01,.001]:
        v=parts(m,r)[2]
        assert v>c
        print('patch radius',r,'variance %.9f'%v)
        c=v
    print('finished pulse nonzero modes, both variances equal pi/2')
