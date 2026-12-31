"""R452. Direct finite Hamiltonian vs stopped trajectories and source readout.
Python 3.11, NumPy, SciPy. Synthetic dimensionless tests.
"""
import os
for key in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS'):
    os.environ[key]='1'
import numpy as np
from scipy import sparse as sp
from scipy.sparse.linalg import expm_multiply
from scipy.linalg import expm
from scipy.special import roots_legendre
from math import exp,pi,sqrt

rate=1.
cut=.6

def close(x,y,tol=2.e-9):
    if np.max(np.abs(x-y))>tol:
        raise ArithmeticError((x,y))

def slot(M):
    # h(x) = f_M(x)/(4 c_M). Basis functions have amplitude 1/2.
    raw=np.ones(M)/M
    for _ in range(3):
        raw=np.convolve(raw,np.ones(M)/M)
    center=len(raw)//2
    close(raw[center],(2*M*M+1)/(3*M**3))
    g=raw*sqrt(rate)/(2*raw[center])
    omega=(np.arange(len(g))-center)*pi/2
    assert g@g<=3*rate*M/8
    return omega,g

def stack(M,k,plus,minus,u,sign=1):
    # Only sectors with correlated sign and parity are populated.
    freq,g=slot(M)
    d=len(g)
    I=lambda n:sp.eye(n,format="csr")
    b=len(u)
    energies=np.zeros(1)
    starts=[]
    blocks=[[None]*(k+1) for _ in range(k+1)]
    for r in range(k+1):
        starts.append(energies)
        lab=plus if r%2==0 else minus
        n=len(energies)
        blocks[r][r]=sp.kron(sp.diags(energies),I(b))+sp.kron(I(n),sp.csr_matrix(lab))
        if r<k:
            # New letter is leftmost and oldest is rightmost.
            link=sp.kron(sp.csr_matrix(sign*g[:,None]),I(b*n))
            blocks[r+1][r]=link
            blocks[r][r+1]=link.T
            energies=(freq[:,None]+energies).ravel()
    H=sp.bmat(blocks,format='csr')
    H.eliminate_zeros()
    close(sp.linalg.norm(H-H.conj().T),0)
    init=np.zeros(H.shape[0],complex)
    init[:b]=u
    return H,init,starts,freq

def measure(v,energies,freq,b,t=1.):
    # Binning x of oldest slot in [0,cut] in the free interaction picture.
    diff=freq[:,None]-freq[None,:]
    effect=cut/4*np.sinc(diff*cut/(2*pi))*np.exp(1j*diff*cut/2)
    eig=np.linalg.eigvalsh(effect)
    assert eig.min()>-1.e-12 and eig.max()<1+1.e-12
    blocks=[]
    start=0
    for r,omega in enumerate(energies):
        n=len(omega)*b
        w=v[start:start+n].reshape(-1,b)*np.exp(1j*t*omega[:,None])
        start+=n
        rho=w.T@w.conj()
        if r==0:
            blocks.append(rho)
            continue
        y=w.reshape(-1,len(freq),b)
        early=np.einsum('aib,ij,ajc->cb',y.conj(),effect,y,optimize=True)
        blocks.extend([early,rho-early])
    close(start,len(v))
    close(sum(np.trace(z) for z in blocks),1.)
    assert min(np.linalg.eigvalsh(z)[0] for z in blocks)>-1.e-9
    return np.array(blocks)

def law(M,k,plus,minus,u):
    H,x,eng,freq=stack(M,k,plus,minus,u)
    v=expm_multiply(-1j*H,x)
    close(np.vdot(v,H@v),np.vdot(x,H@x),5.e-8)
    if M<=3 and k==1:
        close(v,expm(-1j*H.toarray())@x)
    return measure(v,eng,freq,len(u))

def unitary(H):
    w,U=np.linalg.eigh(H)
    return lambda s,x: U@(np.exp(-1j*w*s)*(U.conj().T@x))

def integral(a,b,order):
    x,w=roots_legendre(order)
    return list(zip(a+(x+1)*(b-a)/2,w*(b-a)/2))

def ideal(k,plus,minus,u,order=32):
    assert k in (1,2)
    close(plus@u,0)
    one=unitary(minus)
    two=unitary(plus)
    state=lambda v:np.outer(v,v.conj())
    blocks=np.zeros((1+2*k,len(u),len(u)),complex)
    blocks[0]=exp(-rate)*state(u)
    for i,(l,h) in enumerate([(0,cut),(cut,1)]):
        for t,w in integral(l,h,order):
            blocks[1+i]+=w*rate*exp(-rate*(t if k==1 else 1))*state(one(1-t,u))
            if k==2:
                for s,v in integral(t,1,order):
                    blocks[3+i]+=w*v*rate**2*exp(-rate*s)*state(two(1-s,one(s-t,u)))
    close(np.trace(blocks,axis1=1,axis2=2).sum(),1)
    close(np.trace(blocks[1::2],axis1=1,axis2=2).sum(),1-exp(-rate*cut))
    return blocks

def distance(a,b):
    return .5*sum(np.linalg.norm(z,ord='nuc') for z in a-b)

def stage(scale):
    u=np.sqrt([.25,.5,.25])
    P=np.outer(u,u)
    Q=np.eye(3)-P
    J=np.diag(scale+pi*np.arange(3))
    return P,Q,J,Q@J@Q,u

def main():
    print("Unit duration, rate one. Oldest-slot bin [0,0.6].")
    P,Q,J,A,u=stage(2)
    assert np.linalg.norm(A@J-J@A)>1
    print("Depth 2, noncommuting sign blocks. Joint error includes pointer, count, time bin.")
    ref=ideal(2,A,J,u)
    close(ref,ideal(2,A,J,u,40))
    print("M    empty    single    double   early    joint error")
    def summary(name,a):
        p=np.trace(a,axis1=1,axis2=2).real
        print(f"{name:>3}",*(f"{x:.6f}" for x in (p[0],p[1:3].sum(),p[3:].sum(),p[1::2].sum(),distance(a,ref))))
    err=[]
    for M in [2,3,4,6,8,12,16,24]:
        obs=law(M,2,A,J,u)
        summary(M,obs)
        err.append(distance(obs,ref))
    summary("ref",ref)
    assert err[-1]<err[0]/5 and err[-1]<.08
    print("Depth 1. Early mark, two lit detectors at t=1. Last column is joint block error.")
    a,b,j,h,v=stage(12)
    prep=np.kron(v,u)
    together=np.kron(b,Q)
    for coupled in (True,False):
        shared=(np.kron(a,A)+np.kron(b,J)) if coupled else np.kron(np.eye(3),A)
        plus=np.kron(h,np.eye(3))+shared
        minus=np.kron(j,np.eye(3))+shared
        goal=ideal(1,plus,minus,prep)
        close(goal,ideal(1,plus,minus,prep,44))
        both=lambda result:max(0.,np.trace(together@result[1]).real)
        print("Connected" if coupled else "Disconnected",f"target {both(goal):.6f}")
        for M in [2,8,32,128]:
            a1=law(M,1,plus,minus,prep)
            print(f"{M:3d} {both(a1):.6f} {distance(a1,goal):.6f}")
            if not coupled:
                close(both(a1),0.)
        assert distance(a1,goal)<.06
    # Short-time control and a deliberately insufficient cap.
    H,x,e,w=stack(8,1,A,J,u)
    dt=1.e-4
    v=expm_multiply(-1j*dt*H,x)
    g=slot(8)[1]
    prob=np.linalg.norm(v[len(u):])**2
    assert prob<=(g@g)*dt**2 and prob<(1-exp(-dt))/100
    print(f"Short time {dt:.4g}. Occupied {prob:.9f}. Reference {1-exp(-dt):.9f}.")
    print(f"Cap one rules out a second mark. Full Poisson mass there or higher {1-2/np.e:.6f}.")
    print("Finite simulations passed. Quadrature is numerical, not a proof of convergence.")

if __name__=='__main__':
    main()
