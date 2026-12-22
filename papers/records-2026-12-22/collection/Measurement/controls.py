"""Independent single-site character and four-site Fourier checks of biased sampling."""
from worms import run
from scipy.special import iv
from numpy.polynomial.legendre import leggauss
import numpy as np
from concurrent.futures import ThreadPoolExecutor
def site(F,T,h):
    # For degree l on S^3, multiplicity l+1-|q| of each charge |q|<=l.
    l=np.arange(70)[None,:]
    q=np.arange(-69,70)[:,None]
    v=(np.maximum(0,l+1-abs(q))*(iv(l+1,F)/iv(1,F))**T).sum(1)*np.exp(T*h*q[:,0])
    return q[:,0],v/v.sum()
def square(F,h,nodes,cut,n):
    # Four sites. Opposite temporal edges combine to a real coupling at real field.
    # Fourier tilt h+i*a/2 projects to the time winding. Angles integrated exactly.
    x,w=leggauss(nodes)
    x=(x+1)/2
    d=2*F*np.sqrt(x[:,None]*x[None,:])
    w=np.sqrt(w[:,None]*w[None,:])/2
    j=np.arange(0,cut+1)
    z=iv(j[:,None,None],d)
    neutral=z[:,::-1,::-1]*w
    mult=np.where(j>0,2,1)
    freq=2*np.pi*np.arange(n)/n
    v=[]
    K=(z[:,None]*neutral[None,:])
    for a in freq:
        y=iv(j[:,None,None],d*np.cosh(h+1j*a/2))
        H=(y[:,None]*neutral[None,:])
        P=K@H
        v.append(np.sum((P*P.swapaxes(-2,-1)).sum(axis=(-1,-2))*mult[:,None]*mult[None,:]))
    v=np.asarray(v)
    coef=np.fft.fft(v/v[0])/n
    assert np.max(np.abs(coef.imag))<1e-11
    return np.arange(-n//2,n//2),np.fft.fftshift(coef.real)
def summary(q,p):
    return np.array([(p*q).sum(),(p*q*q).sum(),p[q==0].sum(),p[q==1].sum()])
def compare(M,T,F,h,expected):
    def one(k):
        a,_=run(M,T,F,h,876351+53*k+M,5000,240000,k%2,0 if k%4<2 else 128)
        return np.array([a.mean(),(a*a).mean(),(a==0).mean(),(a==1).mean()])
    with ThreadPoolExecutor(3) as p:
        reps=np.array(list(p.map(one,range(12))))
    obs=reps.mean(0)
    se=reps.std(0,ddof=1)/np.sqrt(len(reps))
    print('size',M,T,'F',F,'h',h)
    for j,k in enumerate(('mean','second','p0','p1')):
        print(k,*(format(x,'.6f') for x in (expected[j],obs[j],se[j],(obs[j]-expected[j])/se[j])))
    assert np.max(abs(obs-expected))<.03 and np.all(abs(obs-expected)<6*se)
    for period,subset in [(0,reps[np.arange(len(reps))%4<2]),(128,reps[np.arange(len(reps))%4>=2])]:
        print('period',period,'mean',format(subset[:,0].mean(),'.6f'))
        assert np.max(abs(subset.mean(0)-expected))<.05
if __name__=='__main__':
    run(2,2,1.,.2,3,500,3,0,128)
    print('observable direct sampler between_stream_se standardized_difference')
    compare(1,4,2.6,.55,summary(*site(2.6,4,.55)))
    a=summary(*square(1.6,.38,10,10,32))
    b=summary(*square(1.6,.38,15,15,48))
    assert np.max(abs(a-b))<1e-9
    compare(2,2,1.6,.38,b)
    print("Control comparisons passed.")
