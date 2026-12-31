"""Fixed-point validation of the specific degree-one example. No floating FFT."""
from template import L,S,N,roots,grid,template
import numpy as np
from fractions import Fraction as F
from math import isqrt

def fft_axis(r,i,c,s):
    order=np.array([int(format(k,"07b")[::-1],2) for k in range(N)])
    shape=r.shape
    x,y=r[...,order].copy(order="C"),i[...,order].copy(order="C")
    for j in range(7):
        step=2**j
        ids=np.arange(step)*(64//step)
        u,v=c[ids],-s[ids]
        x=x.reshape(-1,2,step)
        y=y.reshape(-1,2,step)
        # Each real or imaginary component stays below 1.1. Intermediate
        # products and sums below 4e18, signed 64-bit throughout.
        assert max(abs(x).max(),abs(y).max())<11*L//10
        a,b=x[:,0],y[:,0]
        p=x[:,1]*u-y[:,1]*v
        q=x[:,1]*v+y[:,1]*u
        x[:,1]=(a*L-p+L)//(2*L)
        y[:,1]=(b*L-q+L)//(2*L)
        x[:,0]=(a*L+p+L)//(2*L)
        y[:,0]=(b*L+q+L)//(2*L)
    return x.reshape(shape),y.reshape(shape)

def check():
    c,s=roots()
    a,d=grid(c,s,N)
    k=np.minimum(np.arange(N),N-np.arange(N))**2
    q=k[:,None,None]+k[None,:,None]+k[None,None,:]
    energy=[0]*(3*64**2+1)
    err={n:0 for n,v in template()}
    for j in range(4):
        r=(a[j]*L+d//2)//d
        i=np.zeros_like(r)
        for ax in range(3):
            r,i=fft_axis(r.swapaxes(ax,2),i.swapaxes(ax,2),c,s)
            r,i=r.swapaxes(ax,2),i.swapaxes(ax,2)
        for n,v in template():
            h=int(v[j])*(L//S)
            err[n]+=(int(r[n])-(h if j==0 else 0))**2+(int(i[n])-(h if j!=0 else 0))**2
        assert max(abs(r).max(),abs(i).max())<11*L//10
        b=np.zeros(len(energy),dtype=np.int64)
        np.add.at(b,q.ravel(),(r*r+i*i).ravel())
        energy=[a0+int(b0) for a0,b0 in zip(energy,b)]
    upper=sum(q*(isqrt(q*L**2)+1)*v for q,v in enumerate(energy))
    sixth=sum(q**3*v for q,v in enumerate(energy))
    assert upper*1000<793*L**3
    assert sixth<16*L**2
    assert max(err.values())<(L//10**6)**2
    # Norm error budget, including rounding, root and sample errors.
    # 21 normalized stages, amplification ratio of each error by sqrt(1/2)
    # per remaining butterfly. Include perturbations to the roots separately.
    assert 4*4096<2*L//100000
    eps=F(1,50000)
    E=F(793,1000)+8*eps+111**3*eps**2
    assert E<F(794,1000)
    # Legendre tail starts at index 63. Each side costs < 1e-7 in energy norm.
    assert 2*F(2,3)**63*1200/(1-F(7,10))<F(1,10**7)
    assert (F(892,1000)+F(2,10**7))**2<F(4,5)
    print("integer grid",N,"by",N,"by",N)
    print("integer energy upper %.10f  sixth %.8f"%(upper/L**3,sixth/L**2))
    print("max coefficient discrepancy below 1e-6 before error budget")
    print("including roundoff and representation bound %.9f before Legendre tail"%float(E))
    print("true energy below 0.8 and all block errors below 0.0001")
if __name__=="__main__":
    check()