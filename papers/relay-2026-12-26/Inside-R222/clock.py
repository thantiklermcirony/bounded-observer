"""Two static switch regions. Split-step diagnostic, no experimental data."""
import numpy as np
from math import pi, ceil, sqrt

def evolve(delta,density,n):
    # Envelope q=t-3b+bx, s=t/b. Fourier grid truncated on [-12,12].
    # h(k+z)-h(k)-z, h(p)=sqrt(17)*sqrt(1+p^2)/4, k=4.
    T=delta**(-3.5)
    b=(T/delta**2)**(1/3)
    gap=delta**2/4
    x=np.arange(n)*24/n-12
    z=2*pi*np.fft.fftfreq(n,d=24/n)/b
    disp=(z*z/16)/(np.sqrt(17)*np.hypot(1,4+z)/4+17/4+z)
    psi=np.zeros((2,n),complex)
    psi[0]=np.maximum(0,1-x*x)**6
    psi/=np.linalg.norm(psi)
    finish=T/b+6
    steps=ceil(finish*density)
    ds=finish/steps
    dt=b*ds
    freq=np.stack((disp,disp+gap))
    free=np.exp(-1j*dt*freq)
    p=np.fft.fft(psi)
    ref=np.fft.ifft(p*np.exp(-1j*finish*b*freq))
    p*=np.exp(-0.5j*dt*freq)
    for it in range(steps):
        y=x-3+(it+.5)*ds
        pulse=np.zeros(n)
        for u in (y+1,y-T/b):
            m=(u>0)&(u<1)
            pulse[m]=140*pi*(u[m]*(1-u[m]))**3
        if pulse.any():
            f=np.fft.ifft(p)
            update=(np.exp(-1j*ds*pulse)-1)*(f[0]-f[1])/2
            f[0]+=update
            f[1]-=update
            p=np.fft.fft(f)
        p*=free
    end=np.fft.ifft(p*np.exp(.5j*dt*freq))
    assert abs(np.linalg.norm(end)-1)<2e-10
    c=np.vdot(ref,end)
    return c, abs(c-np.exp(-1j*gap*T)), np.linalg.norm(end[1])**2

def separate():
    rng=np.random.default_rng(9222)
    n=120000
    u=rng.uniform(1,2,size=(n,1))
    phases=u**3*np.array([[3.,-1.,-2.]])
    for extra in (0.,1.4):
        target=np.exp(1j*(phases+u**3*np.array([[extra,0.,0.]])))
        k=rng.integers(2,size=target.shape)
        mu=np.where(k,target.imag,target.real)
        outcome=np.where(rng.random(k.shape)<(1+mu)/2,1,-1)
        raw=2*np.where(k,1j,1.)*outcome
        ideal=target.prod(axis=1).mean()
        value=raw.prod(axis=1).mean()
        assert abs(value-ideal)<4*8/sqrt(n)
        print('Readers |ideal| %.5f |estimate| %.5f |product of means| %.5f' %
              (abs(ideal),abs(value),abs(raw.mean(axis=0).prod())))
        if extra==0: assert abs(ideal)>0.999 and abs(raw.mean(axis=0).prod())<0.01

if __name__=='__main__':
    errors=[]
    for inv in (2,4,8,16,32):
        cold=evolve(1/inv,24,384)
        c,e,tag=evolve(1/inv,48,768)
        print('1/delta %2d coherence %.6f%+.6fi error %.6f tag leakage %.6f refinement %.2g'%
              (inv,c.real,c.imag,e,tag,abs(c-cold[0])))
        assert abs(c-cold[0])<0.002
        errors.append(e)
    assert all(a>b for a,b in zip(errors,errors[1:]))
    separate()
