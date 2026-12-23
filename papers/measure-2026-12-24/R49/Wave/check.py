"""R49 matched stress and charge transport. Bound and independent simulation."""
import numpy as np
from math import exp,pi,log,sqrt,cos,sin,comb,erfc
from fractions import Fraction as Q
if not __debug__:
    raise RuntimeError("Enable assertions")


def grid(a,b,n=40):
    z,w=np.polynomial.legendre.leggauss(n)
    return a+(b-a)*(1+z)/2,w*(b-a)/2


t,wgt=grid(2**(-1/3),1)
w=pi/np.sum(wgt/(1+t**3))
end=log(2)/3
Nbig=10**12


def stress():
    rng=np.random.default_rng(49)
    worst=bad=0.
    for _ in range(128):
        phase=rng.uniform(0,2*pi,3)
        A,B,omega=rng.uniform(.25,2,3)
        coords=np.stack((np.cos(phase),np.sin(phase)),axis=1)
        vel=B*coords.ravel()
        gradient=np.zeros((3,6))
        for j in range(3):
            gradient[j,2*j:2*j+2]=omega*A*np.array([-sin(phase[j]),cos(phase[j])])
        R=np.linalg.qr(rng.normal(size=(6,6)))[0]
        for rot in (np.eye(6),R):
            v=rot@vel
            g=gradient@rot.T
            rho=(v@v+np.sum(g*g))/2
            tensor=g@g.T+np.eye(3)*(.5*v@v-.5*np.sum(g*g))
            worst=max(worst,np.max(abs(g@v)),abs(rho-1.5*(B**2+(omega*A)**2)),
                      np.max(abs(tensor-.5*np.eye(3)*(3*B**2-(omega*A)**2))))
        gradient[:,0]*=1.01
        vel[0]*=1.01
        bad=max(bad,np.linalg.norm(gradient@vel))
    assert worst<1e-12 and bad>.001
    print("Matched stress 256 checks below 1e-12, unmatched momentum present.")


def budget():
    N=Nbig
    assert Q(126,100)**3>2 and Q(8,10)**3>Q(1,2)
    assert w<32 and end<.232
    assert 32*1.26*6**2<1500 and 32**2*1.26**2*(4+sqrt(8))**4<4e6
    assert (4*(2-1.26)-.01)*sqrt(2)/1.26>3.3
    tail=exp(-3.3**2/2)/(3.3*sqrt(2*pi))
    err=.232*(1500/sqrt(N)+4e6/(24*N))
    shift=6/sqrt(N)+8/N+109*sqrt(2/N)
    assert tail<.00053 and err<.000349 and 1-tail-err>.9991 and shift<.000161
    print("w=%.12f, angle %.12f, alpha=%.12f"%(w,4*log(4/3),end))
    print("Gaussian bound %.9f, vector bound %.9f, signal bound %.9f"%(tail,err,shift))
    print("s=%.12f, excess fraction %.12f"%(17/36+2*log(4/3),4*sqrt(w/(24*N))/(2*sqrt(3))))
    assert .5*erfc(4)<.00001
    delta=2e-8
    assert exp(-3.9**2)/(2*3.9*sqrt(pi))<delta
    both=1-delta-(sqrt(.000879)+sqrt(delta))**2
    assert both>.999112 and 16*(pi/2)**2*400*delta<.00032
    print("Both signs in one trial, lower bound %.10f"%both)


def matrix(alpha):
    freq=w*exp(-alpha)/(1+exp(-3*alpha))
    return np.array([[1.,freq],[-freq,-1.]])


def propagate(steps):
    U=np.eye(2)
    dt=end/steps
    for i in range(steps):
        a=i*dt
        b=matrix(a+.5*dt)
        k=matrix(a)@U
        l=b@(U+k*dt/2)
        m=b@(U+l*dt/2)
        r=matrix(a+dt)@(U+m*dt)
        U+=dt*(k+2*l+2*m+r)/6
    mean=4*U[1,1]
    var=.5*np.sum(U[1]**2)
    assert abs(np.linalg.det(U)-1)<1e-9 and np.linalg.norm(U+np.eye(2),2)<=exp(end)-1
    return mean,var,.5*erfc(mean/sqrt(2*var))

def weights(n):
    return np.array([comb(n,k)/2**n for k in range(n+1)])


def negative_effect(L):
    # Integral of pairs of Hermite functions on (-inf,0) from their Wronskian.
    u=np.zeros(L)
    u[0]=pi**(-.25)
    for i in range(2,L,2):
        u[i]=-sqrt((i-1)/i)*u[i-2]
    d=np.sqrt(2*np.arange(L))*np.roll(u,1)
    num=np.outer(u,d)-np.outer(d,u)
    gap=np.subtract.outer(np.arange(L),np.arange(L))
    M=np.divide(num,2*gap,out=.5*np.eye(L),where=gap!=0)
    # Check sign on |0>,|1> and use Fourier eigenvalues of the Hermite basis.
    assert abs(M[0,1]+1/sqrt(2*pi))<1e-14
    r=(-1j)**np.arange(L)
    return M*np.outer(r.conj(),r)


def quantum(n,L,steps,ref=False):
    x=np.arange(n+1)/n
    it=np.arange(L)
    gamma=4j/sqrt(2)
    init=np.r_[1.+0j,np.cumprod(gamma/np.sqrt(it[1:]))]*exp(-4)
    assert abs(np.linalg.norm(init)-1)<1e-11
    psi=np.tile(init,(n+1,1))
    # Midpoint diagonal step, Strang-split dilation.
    off=.5*np.sqrt(it[1:-1]*(it[1:-1]+1))
    dilation=np.diag(off,-2)-np.diag(off,2)
    dt=end/steps
    a,V=np.linalg.eigh(1j*dilation)
    U=np.real((V*np.exp(-1j*a*dt))@V.conj().T)
    for j in range(steps):
        alpha=(j+.5)*dt
        z=exp(-3*alpha)
        energy=w*exp(-alpha)*(it+.5)
        h=np.sqrt(1+2*z+z*z*(.5+2*x*x))[:,None]
        freq=energy/(1+z) if ref else 2*energy/(np.sqrt(h*h+z*energy/(6*n))+h)
        phases=np.exp(-.5j*dt*freq)
        psi=((psi*phases)@U.T)*phases
    assert np.max(abs(np.linalg.norm(psi,axis=1)-1))<5e-10
    probs=np.real(np.sum(psi.conj()*(psi@negative_effect(L).T),axis=1))
    overlap=np.sum(psi[1:].conj()*psi[:-1],axis=1)
    t,q=grid(.5,1)
    h=np.sqrt(1+2*t+t*t*(.5+2*x[:,None]**2))
    delta=(8*(x[1:]+x[:-1])[:,None]/(h[1:]+h[:-1]))@q
    dphase=np.exp(1j*(delta-4*log(4/3)))
    T=lambda a:n*.5*weights(n-2)@np.diff((a*dphase).imag)
    D=.4*(8.5*w)*(1-.5**(5/3))
    assert max(abs(overlap-1))<=D/n+1e-10
    assert abs(T(overlap)-T(1))<=D*max(weights(n-2))+1e-10
    return np.array([weights(n)@probs,T(1),T(overlap),max(abs(overlap-1))])

def run():
    stress()
    budget()
    q=propagate(512)
    np.testing.assert_allclose(q,propagate(1024),atol=1e-9,rtol=1e-10)
    print("Reference scaled final mean %.9f, variance %.9f, P(-) %.10f"%q)
    assert abs(quantum(8,56,320,True)[0]-q[2])<2e-8
    print("N     P(-)        N*T bare     N*T with wave      max overlap change")
    for n in (8,32,128,256):
        small=quantum(n,46,100)
        full=quantum(n,60,200)
        assert max(abs(small-full))<.0001
        print(f"{n:3d}  {full[0]:.9f}  {full[1]:.9f}   {full[2]:.9f}         {full[3]:.9f}")
    print("These are numerical truncation tests. Bounds at N=10^12 use inequalities.")


if __name__=="__main__":
    run()
