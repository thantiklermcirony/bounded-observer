"""R372. Order reversal on neutral packet pairs. Python + NumPy only."""
import os
for k in ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS'):
    os.environ[k]='1'
from math import sin, sqrt, log
import numpy as np

# Energy basis of each dimer, in order vacuum, bonding, double, antibonding.
E=np.diag([0.,1.5,2.,3.5])
Q=np.diag([0.,1.,2.,1.])
I=np.eye(4)
T=np.eye(16).reshape(4,4,4,4).transpose(1,0,2,3).reshape(16,16)
Qsum=np.kron(Q,I)+np.kron(I,Q)
fixed=np.flatnonzero(np.diag(Qsum)==2)
mu=.75
step=.05
R=3.
N=50000
delta=.01
tol=1e-10

def kick(A,t):
    w,U=np.linalg.eigh(A)
    return (U*np.exp(-1j*t*w))@U.conj().T

def norm(A):
    return np.linalg.norm(A,2)

def radius(A):
    w=np.linalg.eigvalsh(A)
    return (w[-1]-w[0])/2

def columns(i,j):
    p,q=np.eye(4)[[i,j]]
    u,v=np.kron(p,q),np.kron(q,p)
    plus=(u+v)/sqrt(2)
    y=1j*(np.outer(v,u)-np.outer(u,v))
    x0=np.outer(p,q)+np.outer(q,p)
    y0=1j*(np.outer(q,p)-np.outer(p,q))
    assert norm(y-(np.kron(y0,x0)-np.kron(x0,y0))/2)<tol
    assert norm(T.T@y@T+y)<tol and norm(y@Qsum-Qsum@y)<tol
    return u,v,plus,y

def variation(A,i,j,t,shots=None):
    u,v,plus,y=columns(i,j)
    diag=np.vdot(u,A@u).real-np.vdot(v,A@v).real
    slope=np.vdot(plus,1j*(A@y-y@A)@plus)
    assert abs(diag-slope)<tol
    exact=sample=0.
    hits=[]
    leakage=0.
    for sign in (1,-1):
        W=kick(A,sign*t)
        means=[]
        for s,U in ((1,W@T),(-1,T@W)):
            psi=U@plus
            a,b=np.vdot(u,psi),np.vdot(v,psi)
            # Three distinct outcomes. Count zero whenever the packet is lost.
            pp=abs(a-1j*b)**2/2
            pm=abs(a+1j*b)**2/2
            loss=max(0.,1-pp-pm)
            leakage=max(leakage,loss)
            value=pp-pm
            assert abs(value-np.vdot(psi,y@psi))<tol
            means.append(value)
            exact+=sign*s*value/(4*t)
            if shots is not None:
                probs=np.array([pp,pm,loss])
                counts=shots.multinomial(N,probs/probs.sum())
                hits.append(tuple(map(int,counts)))
                sample+=sign*s*(counts[0]-counts[1])/(4*N*t)
        assert abs(sum(means))<tol
    assert abs(exact-diag)<=(2*radius(A))**3*t*t/6+tol
    return diag,exact,leakage,sample,hits

def report():
    # A genuinely local off-diagonal drive, preserving occupation.
    M=np.zeros((4,4),complex)
    M[1,3]=.48+.36j
    M[3,1]=M[1,3].conjugate()
    base=np.kron(E+M,I)+np.kron(I,E+M)
    alt=base+mu*Qsum
    for t in (step,.34,2.7):
        residual=kick(alt,t)-np.exp(-2j*mu*t)*kick(base,t)
        assert norm(residual[:,fixed])<tol
    print('Uniform pulses differ by a global phase on all six charge-two states.')
    packets=[('bond',3,1),('double',2,0)]
    for label,i,j in packets:
        u,v,_,_=columns(i,j)
        print(label,'local E %.1f, local Q %.1f, E+mu Q %.1f'%
              (E[i,i]-E[j,j],Q[i,i]-Q[j,j],E[i,i]-E[j,j]+mu*(Q[i,i]-Q[j,j])))
        assert all(norm(Qsum@z-2*z)<tol for z in (u,v))
    A=np.kron(E+mu*Q+M,I)
    assert norm(A@Qsum-Qsum@A)<tol and radius(A)<R
    shots=np.random.default_rng(3720)
    bias=(2*R)**3*step**2/6
    noise=sqrt(log(2*len(packets)/delta)/(2*N))/step
    margin=bias+noise
    print('Local pulse: t %.3f, centered norm cap %.2f, shots %d per arm'%(step,R,N))
    print('Bias cap %.7f, simultaneous sampling cap %.7f'%(bias,noise))
    observed=[]
    for label,i,j in packets:
        d,e,loss,z,counts=variation(A,i,j,step,shots)
        print(label,'slope %.5f, finite %.7f, max leakage %.7f'%(d,e,loss))
        print('  (+,-,zero) for TW+, WT+, TW-, WT-:',*counts)
        print('  estimate %.7f, interval [%.7f, %.7f]'%(z,z-margin,z+margin))
        assert abs(z-d)<margin
        observed.append(z)
    est=(observed[1]-observed[0])/2
    print('mu contrast %.7f, interval [%.7f, %.7f]'%(est,est-margin,est+margin))
    assert est-margin>0 and abs(est-mu)<margin
    # Mathematical stress test. General off-diagonals need not be local.
    rng=np.random.default_rng(3721)
    n=0
    for indices in (fixed,np.arange(16)):
        for _ in range(64):
            dim=len(indices)
            D=rng.normal(size=(dim,dim))+1j*rng.normal(size=(dim,dim))
            D=D+D.conj().T
            np.fill_diagonal(D,0)
            B=np.kron(E+mu*Q,I).astype(complex)
            B[np.ix_(indices,indices)]+=.8*D/norm(D)
            assert radius(B)<R
            for _,i,j in packets:
                d,e,loss,_,_=variation(B,i,j,step)
                assert abs(d-(E[i,i]-E[j,j]+mu*(Q[i,i]-Q[j,j])))<tol
                assert loss>1e-10
                n+=1
    print(n,'nonlocal adversarial tests, half preserving charge, half unrestricted.')
    # Sharp small-t coefficient from A=R Z on the packet.
    u,v,_,_=columns(3,1)
    A=R*(np.outer(u,u)-np.outer(v,v))
    d,e,_,_,_=variation(A,3,1,step)
    assert abs(e-sin(2*R*step)/step)<tol
    print('Two-level truncation error / cap %.7f'%(abs(d-e)/bias))
    print('All signs, leaked outcomes and finite-time bounds checked.')

if __name__=='__main__':
    report()
