"""Linear geometry translations reconstruct every interior frequency.
No polynomial-in-momentum phase gate or frequency tuning in this simulation.
"""
import numpy as np
from math import pi, sqrt, comb

def weights(n,balanced):
    if balanced:
        # First contact only. Each lab has a symmetric spectator of weight 0..n-1.
        return np.convolve(np.ones(n),np.ones(n))/(n*n)
    z=[comb(2*n,s)-(comb(n,s//2) if s%2==0 else 0) for s in range(1,2*n)]
    return np.asarray(z,dtype=float)/(4**n-2**n)

def sample(n,z,field,tau):
    L=2*n-1
    r=np.arange(L)
    # Source-dependent phase exp(i tau f) occurs only on the geometry arm.
    # z also contains fixed source-independent static offsets.
    return np.array([sum(z*np.exp(1j*(tau*field-r*2*pi*j/L))) for j in range(L)])

def recover(base,measured,tau):
    weight=np.fft.ifft(base)
    ratio=np.fft.ifft(measured)/weight
    return np.angle(ratio)/tau,weight,ratio

def check():
    rng=np.random.default_rng(4704)
    count=0
    for n in (2,3,4,6,8):
        L=2*n-1
        for balanced in (False,True):
            h=weights(n,balanced)
            assert abs(sum(h)-1)<1e-12
            for x in (0,1):
                load=np.arange(2+x,2*n+1+x)
                for f in (np.sqrt(load),load**.51,load*1.,rng.uniform(.2,20,L)):
                    bound=22.
                    t=pi/(2*bound)
                    err0=1e-9
                    z=h*rng.uniform(.72,1,L)*np.exp(1j*rng.uniform(-pi,pi,L))
                    clean=sample(n,z,f,0)
                    phase=sample(n,z,f,t)
                    actual,w,q=recover(clean,phase,t)
                    assert np.max(abs(f-actual))<2e-8
                    assert np.max(abs(abs(q)-1))<2e-10
                    def perturb(u):
                        return u+err0*np.exp(1j*rng.uniform(-pi,pi,len(u)))
                    actual,w,q=recover(perturb(clean),perturb(phase),t)
                    radius=2*np.arcsin(err0/min(abs(z)))/t
                    assert np.max(abs(f-actual))<=radius+1e-10
                    count+=1
    print(count,'complex phase scans with unknown fixed offsets and bounded perturbations passed.')
    n=8
    for balanced in (False,True):
        h=weights(n,balanced)
        t=pi/12
        F=np.sqrt(np.arange(2,2*n+1))
        a=sample(n,h,F,0)
        b=sample(n,h,F,t)
        print('8 per lab, balanced',balanced,'min weight %.12g, component bound %.10g'%(
            min(h),2*np.arcsin(1e-6/min(h))/t))
        assert np.max(abs(recover(a,b,t)[0]-F))<1e-10
        assert np.max(abs(sample(n,h,F+24,t)-b))<1e-12
        assert np.max(abs(sample(n,h,F+24,t*sqrt(2))-sample(n,h,F,t*sqrt(2))))>.1
    print('A common 24-unit alias passes one translation. The second translation rejects it.')
    # Example of a failed assumption. Two frequencies share one load label.
    t=pi/12
    q=(np.exp(1j*t*3)+np.exp(1j*t*5))/2
    assert abs(abs(q)-np.cos(t))<1.e-14
    print('Two-line mixture has visibility %.9f instead of one.'%abs(q))

def weak():
    print('Dark-port no-click probability, one combined vs two independent systems, loads 2 and 3.')
    for k in (1,10,1000,10**6):
        def survive(f):return np.cos(f/(2*sqrt(k)))**(2*k)
        print(k,*['%.10f'%p for p in (survive(sqrt(5)),survive(sqrt(2))*survive(sqrt(3)),
             survive(5),survive(2)*survive(3))])
    assert abs(survive(sqrt(5))-survive(sqrt(2))*survive(sqrt(3)))<1e-6
    assert abs(survive(5)-survive(2)*survive(3))>.03
    print('Limits, square-root response %.9f; linear responses %.9f %.9f'%(
        np.exp(-5/4),np.exp(-25/4),np.exp(-13/4)))

if __name__=='__main__':
    if not __debug__:raise SystemExit('enable assertions')
    check()
    weak()
