"""Finite field, clock and memory with the pulse inside the square root.
See Readout.md. Floating-point integration, no physical data.
"""
from math import sqrt, pi
import numpy as np
from scipy.integrate import solve_ivp

I=np.eye(2,dtype=complex)
Z=np.diag([1.,-1.])
Y=np.array([[0.,-1j],[1j,0.]])
A=3.
# Central total energy and elapsed time at A, rounded from response.solve.
d=3.6682971677791336
T=2.883414574254017
L=.5

def run(N,lam,m):
    eta=1/N
    root=sqrt(eta)
    width=L*root
    B=A+width
    n=np.arange(m)
    nu=3*N
    s=lam*root
    g=np.sqrt((n[1:])*(nu+n[:-1]))
    def mix(v,a):
        w=np.zeros_like(v)
        w[1:]=g[:,None,None]*v[:-1]
        w[:-1]-=g[:,None,None]*v[1:]
        return w/a
    def H(a):
        return (3+2*n*eta)/a
    def r(a):
        return sqrt(16*a)
    def free(a,x):
        v=x.reshape(m,2,2)
        freq=r(a)*(np.sqrt(H(a)[:,None]+1+np.array([s,-s]))-sqrt(4.))/eta
        return (mix(v,a)-1j*freq[:,:,None]*v).ravel()
    z=.5*root
    t=1j*z/(1+sqrt(1+z*z))
    f=np.empty(m,complex)
    f[0]=(1-abs(t)**2)**(nu/2)
    f[1:]=f[0]*np.cumprod(t*g/n[1:])
    initial=np.stack([f,f.conj()],axis=-1)[:,None,:]*np.ones((1,2,1))/sqrt(2)
    def evolve(rhs,x,a,b):
        y=solve_ivp(rhs,(a,b),x.ravel(),rtol=2.e-10,atol=1.e-13,
                    method='DOP853',t_eval=[b])
        assert y.success
        w=y.y[:,-1].reshape(x.shape)
        assert np.max(np.abs(np.linalg.norm(w,axis=(0,1))-1.))<5e-8
        return w
    v=evolve(free,initial,1.,A)
    U=np.diag(np.exp(1j*lam*T/root*np.array([1,-1])))
    proj=U.conj().T@((I-Y)/2)@U
    p=np.sum(abs(proj@v)**2,axis=(0,1))
    delta=np.max(np.linalg.norm(((1+H(A))**(-.5)-1/sqrt(d))[:,None,None]*v,axis=(0,1)))
    D=np.diag(np.sqrt(d+np.array([s,-s])))
    b=(D[0,0]-D[1,1])/(2*D[1,1])
    # Two X-memory sectors. Rotate the clock at its calibrated frequency.
    def sector(sgn):
        M=b*I+(proj if sgn<0 else 0*I)
        def pulse(u,x):
            a=A+u*width
            F=D+eta*pi*(1.-np.cos(2*pi*u))/(r(a)*width)*M
            W=F@F-D@D
            assert np.linalg.eigvalsh(W)[0]>-1.e-12
            val,S=np.linalg.eigh(F)
            amp=np.sqrt(H(a)[:,None]+1-d+val**2)
            K=((S[None,:,:]*amp[:,None,:])@S.conj().T-D)*r(a)/eta
            y=x.reshape(m,2,2)
            return width*(mix(y,a)-1j*K@y).ravel()
        return evolve(pulse,v,0.,1.)
    vp,vm=sector(1),sector(-1)
    mem=np.sum(abs(vp-vm)**2,axis=(0,1))/4
    success=lambda p:.5*(1+p[0]-p[1])
    # Analytic resource estimates and pulse error upper bound evaluated numerically.
    q=2*pi*eta/(r(A)*width)
    whi=(2*D[0,0]+q*(1+b))*q*(1+b)
    qprime=2*pi*pi*eta/(r(A)*width**2)+q/(2*A)
    phi=r(B)*(D[0,0]-D[1,1])/(2*eta)
    pressure=2*(D[0,0]+q*(1+b))*(qprime*(1+b)+q*phi)/(3*A*A)
    wavg=D[0,0]*(1+b)*q+3*(1+b)**2*q*q/8
    rootmin=sqrt(1-s/(1+3/B))
    lips=(s+wavg)/4+s/(2*rootmin*(1+rootmin))
    err=r(B)*width*lips/eta*(delta+width/(2*sqrt(3)*A))
    assert np.max(abs(p-mem))<err
    assert np.max(abs(mem-p))<.05
    if N==64 and lam==1.:assert success(p)-err>.5
    return np.array([success(p),success(mem),delta,whi,pressure,err])

if __name__=="__main__":
    print("N lambda radial_levels  direct  stored  energy_witness  energy_cap  pressure_cap  error_estimate")
    for N in [16,64]:
        for lam in [1.,2.5]:
            pair=[]
            for m in [5*N+70,6*N+100]:
                q=run(N,lam,m)
                pair.append(q)
                print("%d %.1f %d"%(N,lam,m),*(f"{a:.6f}" for a in q))
            assert np.max(abs(pair[1]-pair[0]))<1e-5
