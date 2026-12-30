"""Closed-source alarm checks. No stochastic draws, no external data."""
import numpy as np
from scipy.linalg import eigh

def closed(M, K):
    w = M+np.pi*np.arange(2*M-1)
    p = np.convolve(np.ones(M)/M,np.ones(M)/M)
    u = np.sqrt(p)
    eye = np.eye(len(u))
    launch = np.kron(np.eye(2),u[:,None])
    H = np.block([[M*(eye-np.outer(u,u)), K*eye],[K*eye,np.diag(w)]])
    val,vec = eigh(H)
    A = vec.T@launch
    def step(t):
        return A.T@(np.exp(-1j*t*val)[:,None]*A)
    # Use floor exactly on M multiples of four.
    T = 0.75
    one = step(T)[:,0]
    P = step(1/M)
    last = np.linalg.matrix_power(P,M//4)@one
    fail1 = 1-np.vdot(one,one).real
    anyfail = 1-np.vdot(last,last).real
    assert -2e-12 <= fail1 <= 4*(K/M)**2+1e-11
    assert fail1 <= anyfail+1e-11
    assert anyfail <= 2*(4+2*np.pi**2)*K**2*(1+K)/M+1e-11
    # Smallest singular value of the two centered frequency functions.
    v=w/M
    f=np.exp(-1j*v)
    cols=np.stack([f,(f-1)/v],axis=1)
    centered=(cols-p@cols)*u[:,None]
    sigma=np.linalg.svd(centered,compute_uv=False)[-1]
    actual=np.linalg.svd((vec@(np.exp(-1j*val/M)[:,None]*A)-launch@P)[len(u):],compute_uv=False)[-1]
    assert actual >= sigma*K/M-0.5*(K/M)**2-3e-12
    return fail1,anyfail,sigma,actual*M/K

def drive(M,a):
    w=a+np.pi*np.arange(2*M-1)
    p=np.convolve(np.ones(M)/M,np.ones(M)/M)
    mu=w@p
    var=((w-mu)**2)@p
    gaps=np.r_[np.geomspace(1.e-6/M,1/M,131), np.linspace(1/M,1,121)]
    z=np.expm1(-1j*w[:,None]*gaps)
    r=1+p@z
    b=(p/w)@z
    c=2/np.pi**2
    assert np.all(1-abs(r)+2e-14>=c*np.minimum(1,var*gaps**2))
    assert np.all(a*abs(b-(r-1)/mu)<=4/c*(1-abs(r))+4e-13)
    return len(gaps)

if __name__=="__main__":
    print("T=0.75, gap M, K=1. Intervals after first inspection have length 1/M.")
    print(" M  first light  any light     M x any    sigma   scaled step min")
    checks=0
    for M in (4,8,16,32,64,128,256):
        first,anyp,sig,sv=closed(M,1.)
        print(f"{M:3d}  {first:.8f}   {anyp:.8f}   {M*anyp:.7f}  {sig:.6f}  {sv:.6f}")
        for a in (1.,M,10.*M):
            checks+=drive(M,a)
    print(checks,"damping and driven-response inequalities passed.")
