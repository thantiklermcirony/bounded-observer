"""Independent split-operator propagation of the nonlinear sensitive wave.

The gravitational mode cancels exactly in the detector overlap for each b.
Quadrature over b is required even so. No finite grid proves the continuum theorem.
"""
import numpy as np
from math import pi,sqrt

if not __debug__:
    raise RuntimeError('Enable assertions')


def simulate(n,points,order,steps):
    u,w=np.polynomial.legendre.leggauss(order)
    w=w*np.cos(pi*u/2)**2
    assert abs(w.sum()-1)<4e-9
    w=w/w.sum()
    b=(1+u/n)[:,None,None,None]
    x=np.linspace(-3.,3.,points,endpoint=False)
    k=2*pi*np.fft.fftfreq(points,6/points)
    shares=np.array([0.,.5,1.])
    sensitive=np.array([0.,1.])
    init=np.exp(-n*x*x/2+1j*n*np.sqrt(.5*shares[:,None])*x)
    init/=np.linalg.norm(init,axis=-1)[:,None]
    wave=np.broadcast_to(init[None,None,:,:],(order,2,3,points)).copy()
    potential=n**4*np.sinh(sqrt(2)*x/n)**2/(4*b)
    shift=8*pi*sensitive[None,:,None,None]*x**2/b
    kinetic=k**2/(2*b)
    # Extend by area time. One exact flow is a potential phase at fixed t.
    # The other advances t and adds the exactly integrated kinetic phase.
    # Symmetric triple composition cancels the leading Strang error.
    a=1/(2-2**(1/3))
    factors=[a,1-2*a,a]
    t=1.
    edge=0.
    for i in range(steps):
        for j,d in enumerate(factors):
            h=d/steps
            if j==0:
                wave*=np.exp(-.5j*h*(potential*t+shift/t))
            freq=np.fft.fft(wave,axis=-1)
            freq*=np.exp(-1j*np.log1p(h/t)*kinetic)
            wave=np.fft.ifft(freq,axis=-1)
            t+=h
            both=h+(factors[j+1]/steps if j<2 else 0.)
            wave*=np.exp(-.5j*both*(potential*t+shift/t))
        if i%(steps//8)==0:
            edge=max(edge,float(np.max(np.abs(wave[...,np.abs(x)>2.65]))))
    assert abs(t-2)<1e-10
    assert np.max(abs(np.linalg.norm(wave,axis=-1)-1))<2e-10
    assert edge<3e-7,edge
    z=w@np.sum(wave[:,0].conj()*wave[:,1],axis=-1)
    assert max(np.abs(z))<1.00000001
    return z


def report():
    print("N   Pminus(G)  Pminus(half) Pminus(M)   worst input error    coherence(M)")
    for n in (16,32,64,128):
        size=max(256,n*5)
        rough=simulate(n,size,9,n*10)
        fine=simulate(n,size*2,13,n*20)
        diff=max(abs(rough-fine))
        assert diff<.0005,(n,rough,fine,diff)
        p=(1-fine.real)/2
        worst=max(p[0],1-p[2])
        print(n,*(format(x,'.6f') for x in [*p,worst,abs(fine[2])]))
        if n>=32:
            assert worst<prev
        prev=worst
    print("Four nonlinear doubled-grid comparisons. Complex overlap discrepancy below 0.0005.")
    print("Trend illustration at modest N, independent of the large-N proof.")


if __name__=='__main__':
    report()
