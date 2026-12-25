"""Local spin readout from a reflected operator. J = hbar = 1. No experiment data."""
import numpy as np
from math import ceil,sqrt,pi
from scipy.fft import dst
from scipy.linalg import expm

def f(x,w):
    return np.where(np.abs(x)<w,np.cos(pi*x/(2*w))**4,0.)/sqrt(35*w/64)

def frame(d,w):
    # physical sites -4w through d+1; laboratory ends at 0
    j=np.arange(-4*w,d+2)
    a=f(j+2*w,w)
    b=-(-1.)**(j-d-1)*f(-2*w-j,w)
    assert np.max(abs(a[j>0]))==0 and np.max(abs(b[j>0]))==0
    assert abs(a@a-1)<1e-12 and abs(b@b-1)<1e-12
    return j,a,b,(2*d+3+4*w)/4

def wave(a,n,t):
    # Two sine transforms diagonalize the real skew nearest-neighbour generator.
    # Omit the disconnected last site in the short case.
    z=(1j)**(np.arange(n)%4)
    k=np.arange(1,n+1)
    coeff=dst(z.conj()*a[:n],type=1,norm='ortho')
    b=dst(coeff*np.exp(-4j*t*np.cos(pi*k/(n+1))),type=1,norm='ortho')*z
    assert np.max(abs(b.imag))<2e-9
    out=np.zeros_like(a)
    out[:n]=b.real
    return out

def error(d,w,t):
    middle=(2*d+3+4*w)/4
    shift=1+4*abs(t-middle)
    assert shift<=w-2
    C=sqrt((2*w+3)*64/(35*w))
    return sqrt(2)*t*pi**3*C/w**3+shift*3*pi*C/(4*w)

def probe(d,w,t=None):
    j,a,b,T=frame(d,w)
    if t is None:t=T
    p=[]
    for h in (0,1):
        v=wave(a,len(j)-1+h,t)
        e=error(d,w,t)
        assert np.linalg.norm(v-(-1)**h*b)<=e+2e-10
        s=(1+(-1)**h*(b@v))/2
        assert s+2e-10>=1-e**2/4
        p.append(s)
    return p

def spin_test(n,d):
    # Independent construction on 2^n spin states, no reduction of dynamics.
    I=np.eye(2); X=I[::-1]; Z=np.diag([1.,-1.]); Y=1j*X@Z
    def tensor(parts):
        v=np.array([[1.]])
        for M in parts:v=np.kron(v,M)
        return v
    c=[tensor([Z]*j+[X]+[I]*(n-1-j)) for j in range(n)]
    r=n-d-1
    a=np.zeros(n);a[:r]=np.arange(1,r+1);a/=np.linalg.norm(a)
    b=np.zeros(n);b[:r]=(-1.)**np.arange(r);b/=np.linalg.norm(b)
    one=np.eye(2**n)
    rho=(one+sum(x*o for x,o in zip(a,c)))/2**n
    effect=(one+sum(x*o for x,o in zip(b,c)))/2
    assert np.linalg.norm(effect@effect-effect)<1e-10
    assert np.linalg.eigvalsh(rho)[0]>-1e-12
    for h in (0,1):
        m=n-1+h
        H=-sum(tensor([I]*i+[Y,X]+[I]*(n-i-2)) for i in range(m-1))
        for t in (.21,.71,1.3,2.1,3.4):
            U=expm(-1j*t*H)
            p=np.trace(effect@U@rho@U.conj().T).real
            q=(1+b@wave(a,m,t))/2
            assert abs(p-q)<1.e-11,(p,q)

if __name__=='__main__':
    for n in range(4,9):
        for d in (1,n-3):spin_test(n,d)
    print('100 direct spin-matrix trials agreed with the linear operator evolution within 1e-11.')
    print(' d      w    T/d       short right   long right    proof floor   minimum over 21 nearby times')
    for d in (16,36,64,100,256,1024,4096,16384,65536):
        w=ceil(2*sqrt(d))
        T=frame(d,w)[-1]
        a,b=probe(d,w)
        low=min(min(probe(d,w,t)) for t in np.linspace(T-sqrt(w)/4,T+sqrt(w)/4,21))
        print('%6d %4d  %.6f  %.8f    %.8f    %.8f    %.8f'%(d,w,T/d,a,b,max(0,1-error(d,w,T)**2/4),low))
