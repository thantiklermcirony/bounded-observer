"""Independent finite, time-independent realization of the sign/phase experiment.
Fourier compression uses exact rectangular-window coefficients up to floating point.
Python 3.12, NumPy, SciPy. A number shift and scalar energy are global phases.
"""
from forecast import *
from scipy.special import jv
from scipy.fft import fft,ifft,next_fast_len
import sys

def solve(k,x,fault,repair,L,R,w,extra=0):
    n=2*L+1
    size=next_fast_len(2*n-1)
    modes=np.arange(-L,L+1)
    width=w/4
    harmonics=np.arange(size)
    harmonics[harmonics>=n]-=size
    good=abs(harmonics)<n
    h=harmonics[good]
    window=np.sinc(h*width/(2*pi))/2
    transformed=np.zeros((size,8,8),complex)
    for j,gates in enumerate(packets(fault,repair)):
        for i,G in enumerate(gates):
            centre=(j+1)*T+(i-1.5)*width
            coeff=np.zeros(size,complex)
            coeff[good]=window*np.exp(-1j*h*centre)
            transformed+=fft(coeff)[:,None,None]*((np.eye(8)-G)/2)[None,:,:]
    assert abs(transformed.imag).max()<1.e-9
    transformed=transformed.real.copy()
    base=block(k)
    om=np.trace(base)/8
    drift=base-om*np.eye(8)
    shift=(modes-pi/(2*width))[:,None]
    scale=L+6+pi/(2*width)
    def apply(y):
        z=fft(y,n=size,axis=0)
        v=ifft(np.einsum('ijk,ik->ij',transformed,z),axis=0)[:n]
        return (shift*y+y@drift+v)/scale
    y=np.zeros((n,8),complex)
    y[:,0]=np.where(abs(modes)<=R,np.cos(pi*modes/(2*R+2)),0.)/sqrt(R+1)
    assert abs(np.linalg.norm(y)-1)<2e-13
    z=3*T*scale
    m=int(z+13*z**(1/3)+35+extra)
    ints=np.arange(m+1)
    a=2*jv(ints,z)*(-1j)**(ints%4)
    a[0]*=.5
    u=y
    v=apply(u)
    e0=np.vdot(y,v)
    e2=np.vdot(v,v).real
    result=a[0]*u+a[1]*v
    for c in a[2:]:
        u,v=v,2*apply(v)-u
        result+=c*v
    assert abs(np.linalg.norm(result)-1)<3e-10
    assert abs(np.vdot(result,apply(result))-e0)<2e-9
    mean=(om+L+pi/(2*width))+scale*e0.real
    variance=scale**2*(e2-abs(e0)**2)
    probs=np.sum(abs(result)**2,axis=0)
    return probs,mean,variance

if __name__=='__main__':
    if not __debug__:raise SystemExit('enable assertions')
    L,R,w=(int(sys.argv[1]),int(sys.argv[2]),float(sys.argv[3])) if len(sys.argv)>1 else (255,112,.12)
    print('L R w',L,R,w,'dimension per source',8*(2*L+1),flush=True)
    for f,r in [(True,True),(True,False),(False,True)]:
        m=[[],[]]
        for k,x,b in cases:
            probs,mean,var=solve(k,x,f,r,L,R,w)
            m[x].append((float(b),mean,var))
            print('fault %d repair %d k² %3d word %d correct word %.8f residual %.8f sign error %.8f syndrome error %.8f'%
                  (f,r,k,target(x,f,r),probs[target(x,f,r)],sum(probs[4:]),sum(probs[i] for i in range(8) if (i//2)%2!=x),sum(probs[i] for i in range(8) if i%2!=f)),flush=True)
        for label,vals in enumerate(m):
            e=sum(b*u for b,u,v in vals)
            print('source class',label,'mean %.8f variance %.8f'%(e,sum(b*(v+(u-e)**2) for b,u,v in vals)),flush=True)
