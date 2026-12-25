"""Linear transverse field, three tests with fixed carrier packets. NumPy only."""
import numpy as np
from math import pi,exp,sqrt,sinh

def gate(x):
    # C^3 smoothstep
    s=np.clip(x,0,1)
    return s**4*(35+s*(-84+s*(70-20*s)))

def packets(X,T):
    f=gate(X+1)*gate(T+1-X)
    g=gate(X+2)*gate(4*T/3+1-X)
    return f/np.linalg.norm(f),g/np.linalg.norm(g)



def run(alpha,kappa,T=4,dx=.5,dt=.2,L=40,full=False,g=.125):
    # Periodic interval [-L/alpha,L/alpha). Convolve in space, propagate free waves exactly.
    n=round(2*L/(alpha*dx))
    x=(np.arange(n)-n//2)*dx
    X=alpha*x
    steps=round(T/(alpha*dt))
    t=T/alpha
    dt=t/steps
    h=np.fft.fftfreq(n,dx)*2*pi
    om=sqrt(8-alpha**2)
    k=(om**2-4)/(2*om)
    W=np.sqrt(h*h+np.array([[0.],[4.]]))
    C=np.cos(W*dt)
    S=dt*np.sinc(W*dt/pi)
    D=-W*W*S
    aux=np.where(W>0,W,1.)
    Z=np.sqrt(aux/2)
    phase=np.exp(1j*k*x)
    def packet(d):
        q=np.exp(np.array([[d+.5],[d-.5]])*X)/np.cosh(X)*phase
        f=2*Z*np.fft.fft(q)
        f[:,np.abs(h-k)>.32]=0.
        return f/np.linalg.norm(f,axis=1)[:,None]
    if full:
        # Independent positive r output filter and negative a initial packet
        f=np.fft.fft(phase*np.stack(packets(X,T)))
        f[:,np.abs(h-k)>.32]=0.
        f=f/np.linalg.norm(f,axis=1)[:,None]
    else:f=packet(.25)
    sign=np.array([[1],[-1]])
    # Critical pulse (full) or the two-mode coherent input for the g=1/4 control.
    weights=np.array([[0,1]]) if full else np.ones((1,2))
    q=np.fft.ifft(weights[:,:,None]*f/(2*Z))
    p=np.fft.ifft(-1j*sign*W*weights[:,:,None]*f/(2*Z))
    shape=(alpha/om)/np.cosh(X)
    for j in range(steps+1):
        z=shape*np.sin(om*(j*dt))
        inv=1/(1+z*z)**2
        b=4*z*(1-z*z)*inv
        c=8*z*z*inv
        tau=dt*(.5 if j in (0,steps) else 1.)
        p[:,0]-=tau*((16*g*b+kappa*c)*q[:,0]+8*g*b*q[:,1])
        p[:,1]-=tau*8*g*b*q[:,0]
        if j==steps:break
        qf=np.fft.fft(q)
        pf=np.fft.fft(p)
        q=np.fft.ifft(C*qf+S*pf)
        p=np.fft.ifft(D*qf+C*pf)
    out=Z*np.fft.fft(q)+1j*sign*np.fft.fft(p)/(2*Z)
    amps=np.sum(np.conj(f)*out,axis=-1)
    # Remove only the known fast phases, not the physical drift.
    amps*=np.exp(1j*np.array([k,k-om])*t)
    return amps

if __name__=='__main__':
    print('Critical g=1/8. T 1/alpha kappa Re(beta) Im(beta) abs(beta) envelope')
    for T,b in [(8,.755468),(24,1.444631)]:
        for d in (4,8,16,32):
            for k in (0,2):
                z=run(1/d,k,T=T,full=True,L=48)[0,0]
                if d==32:assert abs(abs(z)-b)<.002
                print('%2d %2d %d %+.6f %+.6f %.6f %.6f'%(T,d,k,z.real,z.imag,abs(z),b))
    print('Resolution and box controls at T=16, alpha=1/16, kappa=2. Envelope 1.112555')
    for dx,dt,L in [(.5,.2,48),(.5,.1,48),(.25,.1,48),(.5,.2,64)]:
        z=run(1/16,2,T=16,full=True,L=L,dx=dx,dt=dt)[0,0]
        print('%g %g %d %+.6f %+.6f %.6f'%(dx,dt,L,z.real,z.imag,abs(z)))
        assert abs(abs(z)-1.112555)<.005
    print('Challenge the original factor of two. T=4, alpha=1/32. Two matched inputs.')
    for g in (.125,.25):
        y=run(1/32,0,T=4,g=g)[0]
        print('%g %.6f %.6f   exponential target %.6f'%(g,abs(y[0]),abs(y[1]),exp(1)))
        if g==.25:assert max(abs(abs(y)-exp(1)))<.02
        else:assert max(abs(y))<1.3
