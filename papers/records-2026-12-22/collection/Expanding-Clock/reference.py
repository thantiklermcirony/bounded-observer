"""Coherence test with a spectator reference. No classical preparation label."""
from finite import start
import numpy as np
from scipy.integrate import solve_ivp
def pt(full):
    n=len(full)//2
    return full.reshape(2,n,2,n).transpose(2,1,0,3).reshape(2*n,2*n)
def solve(N,m,af=3,delta=.4,tol=2.e-10):
    L=np.arange(m)
    w=np.sqrt((L+1.)*(L+3*N))
    data=np.tile(start(N,.5,m),(3,1,1))
    dust=np.array([.5,.5+delta,.5])
    light=np.array([.5,.5,.5+delta])
    def rhs(a,q):
        r=q.reshape(3,2,m)
        freq=4*N*np.sqrt(3+2.*L/N+light[:,None]+dust[:,None]*a)
        out=-1j*(freq-4*N*np.sqrt(3.5+.5*a))[:,None,:]*r
        out[:,:,1:]+=w[None,None,:-1]*r[:,:,:-1]/a
        out[:,:,:-1]-=w[None,None,:-1]*r[:,:,1:]/a
        return out.ravel()
    run=solve_ivp(rhs,[1.,af],data.ravel(),rtol=tol,atol=tol*.01/np.sqrt(m),method="DOP853")
    assert run.success
    vec=run.y[:,-1].reshape(3,2,m).transpose(1,0,2).reshape(6,m)/np.sqrt(6)
    rho=vec@vec.conj().T
    assert abs(rho.trace()-1)<1.e-8
    return rho
def limiting():
    m=np.sqrt(3/8.)
    x=2*m
    q=np.tile([0,x,0],2)
    u=np.repeat([m,-m],3)
    p=np.tile([0,0,2*m],2)+u
    alpha=-q*u/2
    arg=(q*p[:,None]-p*q[:,None])/2+alpha[:,None]-alpha
    amp=np.exp(-.25*((q[:,None]-q)**2+(p[:,None]-p)**2))
    rho=amp*np.exp(1j*arg)/6
    z=np.array([0,0,1,-1,1j,0])/np.sqrt(3.)
    w=np.vdot(z,pt(rho)@z)
    assert abs(w-(1-4*np.exp(-m*m)*np.sin(m*x))/18)<1.e-13
    assert w.real<-.038
    print("limiting witness %.9f"%w.real)
if __name__=="__main__":
    limiting()
    print("N  delta  lowest PT eigenvalue  stability of density matrix")
    for N in [1,4,16]:
        for d in [.1,.25,.4]:
            rho=solve(N,140+10*N,delta=d)
            again=solve(N,240+10*N,delta=d,tol=2.e-11)
            assert np.linalg.norm(rho-again)<1.e-8
            result=np.linalg.eigvalsh(pt(rho))[0]
            assert result<-1.e-5
            print("%2d %.2f  %.10f  <1e-8"%(N,d,result))
