"""Finite Fourier diagnostics for Channels.md. Slopes use x=s/(4H).
The continuation and positivity on an entire half-plane are analytical claims.
"""
import numpy as np
from spectrum import cross, lift, partial
I=np.eye(16)
R=np.diag([1.,1.,0.,0.])
S=np.eye(4)-R
v=R.flatten()
w=S.flatten()
a=np.outer(v,v)
b=np.outer(w,w)
m=np.outer(v,w)+np.outer(w,v)
basis=np.array([np.kron(R,R),np.kron(S,S),I-np.kron(R,R)-np.kron(S,S),
                a,cross(a),b,cross(b),m,cross(m)])
def compact(P):
    z=P.reshape(4,4,4,4)
    return np.array([z[0,1,0,1],z[2,3,2,3],z[0,2,0,2],z[0,0,1,1],z[0,1,1,0],
                 z[2,2,3,3],z[2,3,3,2],z[0,0,2,2],z[0,2,2,0]])
def whole(c):
    return np.tensordot(c,basis,axes=1)
def flip(A):
    return A[..., [0,1,2,4,3,6,5,8,7]]
def sqr(y):
    a,b,c,d,e,f,g,m,n=y.T
    return np.stack([a*a+e*e,b*b+g*g,c*c+n*n,
          2*d*(a+d+e)+2*m*m,2*a*e,2*f*(b+f+g)+2*m*m,2*b*g,
          m*(a+2*d+e+b+2*f+g),2*c*n],axis=1)
def conjugate(a):
    r=np.fft.rfft(a,axis=0)
    r[0]=r[-1]=0
    c=np.fft.irfft(-1j*r,axis=0)
    return c-c[0]
def moment(a,r):
    # Value / sin^2 at 0 uses a local fit on each side.
    b=a[1:]/(r[1:]**2)
    def extrap(x):return 3*x[0]-3*x[1]+x[2]
    return (b.sum(axis=0)+.5*(extrap(b)+extrap(b[::-1])))/len(r)
def realfunc(A):
    return (A+flip(A))*.5
def run(N,t,eta,lam,loss=0.):
    P=lift(t,eta)
    L=partial(t,eta)
    eps=.25*t*eta
    q=compact(P-eps*I)
    eye=compact(I)
    W=compact(loss*(I+.2*np.kron(R,R)+.05*m))
    theta=2*np.pi*np.arange(N)/N
    r=np.sin(theta[:,None]/2)
    c=np.cos(theta[:,None]/2)
    c[N//2]=0.
    F=128/3*r**6*c**4
    F[N//2:]=0.
    G=8/3*r**6
    def reflect(z):
        y=z.copy()
        y[N//2+1:]=flip(y[N//2-1:0:-1])
        y[N//2,3:]=0
        return y
    def main(p):
        return reflect(F*p)+eps*G*eye
    A=main(q)
    for k in range(25):
        y=conjugate(A)
        h=sqr(y)
        corr=reflect((1-r**4)*(.5*lam*h+lam**3*sqr(h)/8)
                     +.5*lam**3*r**4*c**4*W+lam**3.5*r**5*eye)
        aux=moment(corr,r)
        Anew=main(q-realfunc(aux))+corr
        err=np.max(abs(Anew-A))
        A=Anew
        if err<1e-13:break
    assert err<1e-12 and np.max(abs(whole(moment(A,r))-L))<1e-8
    Y=conjugate(A)
    assert np.max(abs(A[1:]-flip(A[:0:-1])))<1e-10
    assert np.max(abs(Y[1:]+flip(Y[:0:-1])))<1e-10
    coeff=eye-lam*(A+1j*Y)
    assert np.max(abs(np.fft.fft(coeff,axis=0)[N//2+1:]))/N<1e-12
    assert np.max(abs(whole(sqr(Y[:80]))-whole(Y[:80])@whole(Y[:80])))<1e-11
    assert np.min(np.linalg.eigvalsh(whole(q-realfunc(aux))))>0
    # Sample full positive-energy matrices including points close to threshold.
    ids=np.unique(np.r_[np.geomspace(1,N//2,80).astype(int), np.linspace(1,N//2,110).astype(int)])
    U=whole(coeff[ids])
    mines=np.linalg.eigvalsh(I-U.conj().transpose(0,2,1)@U)
    assert np.min(mines)>-1e-13
    def dyadic(n):
        x=lam*np.tan(theta[n]/2)
        y=lam*np.tan(theta[2*n]/2)
        def qd(i,z):
            return (coeff[i,3]-coeff[i,4]).imag/(2*z*z)
        return (qd(n,x)-qd(2*n,y))/np.log(y/x)
    goal=(1-eta)**2/(4*np.pi)
    # Suppress the smooth (n/N)^2 and leading grid n^-2 errors
    extrap=(-4*dyadic(12)+17*dyadic(24)-4*dyadic(48))/9
    print('N %6d   eta %.3f   iterations %2d   raw %.7f   corrected %.7f   prediction %.7f'%(N,eta,k+1,dyadic(12),extrap,goal))
    return extrap-goal
if __name__=='__main__':
    for e in [.10,1/3,.55,.85]:
        errs=[run(n,.5,e,.006,1.) for n in [8192,32768,131072]]
        assert abs(errs[-1])<1e-4
    print('All contraction samples, crossing identities, Fourier direction, slope and rank checks passed.')
