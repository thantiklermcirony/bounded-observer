"""Local density ruler and independent spectral synthesis of the interface data."""
from fractions import Fraction as Q
from math import comb,factorial
import numpy as np
from pathlib import Path
import json

def exact():
    # e^4 < 55 < 64 so e^(8/3)<16. Bound tail of e^4 by a geometric series.
    assert sum(Q(4**i,factorial(i)) for i in range(16))+2*Q(4**16,factorial(16))<55
    # For the loaded rods and unloaded comparison use wider rational intervals.
    q0,q1=Q('1.9'),Q('2.1')
    a0,a1=1/(1+q1**2),1/(1+q0**2)
    assert Q('.4299')**2<a0
    B=(Q(110,7)+1)/Q('.4299')+1
    for k,l,r in [(Q('.8'),Q('.6287'),Q('.6611')),(Q('.4'),Q('.8891'),Q('.9349'))]:
        assert l**2<2*q0**2/(3*k*(q0**2+4+Q(48,10**6)))
        assert r**2>2*q1**2/(3*k*(q1**2+4))
        t=((B/2000+(r-l)/2)/((r+l)/2-Q('.77')))**2
        if k==Q('.8'):
            assert a1*t+Q('.00001')<Q('.019')
        else:
            assert a0*(1-t)-Q('.00001')>Q('.168')
        print('kappa %.1f  bracket %.4f to %.4f  upper tail %.8f  lower retained %.8f'%(k,l,r,a1*t,a0*(1-t)))
    # Transfer mixing J <= 1/4 * log(1+(48-3)/(7.61*10^6)).
    assert Q(45,4*7610000)<Q(15,10**7)
    assert 2*Q(15,10**7)/(1-Q(15,10**7))<Q(1,10**5)
    print('Second-order finite interval, absolute forward flag perturbation below 0.00001.')

def phase(q,u):
    # Integral over u of sqrt(q^2+4+3 exp(4u/3)/10^6).
    h=np.hypot(q,2.)
    a=np.sqrt(h*h+3.e-6)
    b=np.sqrt(h*h+3.e-6*np.exp(4*u/3))
    return u*h+1.5*(b-a-h*np.log1p((b-a)/(a+h)))

def values(n,u,k,loaded):
    q=8*(np.arange(n)/n-.5)
    r=2*np.pi*(np.arange(n)-n//2)/8
    t=(abs(q-2)<.1)
    f=np.cos(np.pi*(q[t]-2)/.2)
    m=(-1j/(q[t]-1j))*f/np.linalg.norm(f)
    h=.5+.5*np.tanh(r-1540)
    y=np.zeros(n,complex)
    result=[]
    for u0 in u:
        ph=phase(q[t],u0) if loaded else u0*np.hypot(q[t],2.)
        y[t]=m*np.exp(-1000j*np.sqrt(2/(3*k))*ph)
        z=np.fft.fftshift(np.fft.ifft(np.fft.ifftshift(y),norm='ortho'))
        result.append(np.sum(abs(h*z)**2))
    return np.array(result)

def graph():
    x,w=np.polynomial.legendre.leggauss(12)
    for q in [1.9,2,2.1]:
        for t in (1.2,2.,3.):
            target=t/2*(w@np.sqrt(q*q+4+3e-6*np.exp(2*t*(x+1)/3)))
            assert abs(target-phase(q,t))<1e-13
    u=np.arange(120,301)/100
    data=[]
    for k in (.8,.4):
        a=values(32768,u,k,True)
        b=values(65536,u,k,True)
        c=values(65536,u,k,False)
        assert np.max(abs(b-a))<1e-7
        assert np.max(abs(b-c))<1e-4
        print('kappa %.1f, u=2: loaded %.10f, free %.10f, maximum grid load effect %.8f'%
              (k,b[80],c[80],np.max(abs(b-c))))
        data.append([round(t,8) for t in b.tolist()])
    target=Path(__file__).resolve().parent.parent/'curves.js'
    assert json.loads(target.read_text(encoding='utf8').split('=',1)[1])==data
    print('362 finite flag probabilities in the offline page matched.')
if __name__=='__main__':
    exact()
    graph()
