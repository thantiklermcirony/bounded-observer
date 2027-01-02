"""Free tally vector reflection. NumPy only.
Check a direct triangle-Hessian inverse against two depth residues.
Grounded in the infinite lattice Fourier integral, using midpoint grids.
"""
import numpy as np
from itertools import combinations
from math import pi,sqrt

if not __debug__:raise RuntimeError("Enable assertions")
I=np.eye(4)
O=np.zeros((4,5))
for k in range(1,5):
    O[k-1,:k]=1/sqrt(k*(k+1))
    O[k-1,k]=-k/sqrt(k*(k+1))
nu=(O[:,0]-O[:,1])/sqrt(2)
R=I-2*np.outer(nu,nu)
assert np.linalg.norm(O.T@O-(np.eye(5)-.2))<1e-13
assert np.linalg.norm(R@O-O[:,[1,0,2,3,4]])<1e-13

def dag(X):
    return X.conj().swapaxes(-2,-1)

def angle_vector(tan,w):
    u,x,y=tan
    out=np.ones((len(w),5),complex)
    out[:,0]=np.exp(1j*(u+w))
    out[:,1]=np.exp(1j*(u-w))
    out[:,2:4]=np.exp(1j*np.array([x,y]))
    return out

def currents(tan):
    # Two sets of six antisymmetric matrices times the conjugated door vector.
    # Shift by two or three first-door steps for support on depths 1 through 4.
    u,x,y=tan
    J=np.zeros((4,4,12),complex)
    for k,(i,j) in enumerate(combinations(range(4),2)):
        A=np.zeros((4,4))
        A[i,j]=1
        A[j,i]=-1
        for p in (2,3):
            c=k+6*(p-2)
            phase=np.exp(-1j*p*u)
            J[p-2,:,c]=phase*np.exp(-1j*u)*(A@O[:,1])
            J[p-1,:,c]=phase*(A@O[:,2:]@np.exp(-1j*np.array([x,y,0.])))
            J[p,:,c]=phase*np.exp(-1j*u)*(A@O[:,0])
    return J.reshape(16,12)

def hankel(coeff):
    return np.block([[coeff[i+j] for j in range(4)] for i in range(4)])

def direct(tan,mass,n=2048):
    # Independent 10 by 5 minor matrix, restricted to four shape directions.
    w=2*pi*(np.arange(n)+.5)/n
    z=angle_vector(tan,w)
    T=np.zeros((n,10,5),complex)
    for k,(a,b,c) in enumerate(combinations(range(5),3)):
        for i,j,l in [(a,b,c),(b,c,a),(c,a,b)]:
            T[:,k,i]=1j*z[:,b].conj()*(z[:,j]-z[:,l])
    U=T@O.T
    H=dag(U)@U
    h=z@O.T
    K=sum(abs(z[:,i]-z[:,j])**2 for i,j in combinations(range(5),2))
    check=K[:,None,None]*I-5*h[:,:,None]*h[:,None,:].conj()
    assert np.max(abs(H-check))<1e-12
    J=currents(tan)
    W=J.reshape(4,4,12)
    probes=np.einsum("wk,kij->wij",np.exp(-1j*w[:,None]*np.arange(1,5)),W)
    assert np.max(abs(np.einsum("wi,wij->wj",h.conj(),probes)))<5e-14
    if mass:
        M=4*R@np.linalg.inv(H+mass*I)
        full=hankel([(np.exp(-1j*d*w)[:,None,None]*M).mean(0) for d in range(2,9)])
        conserved=dag(J)@full@J
    else:
        # Combine the two currents before division to avoid loss of precision
        # at the exactly massless exceptional tangent mode.
        other=probes[::-1]
        full=None
        conserved=(dag(other)@(R@probes)*((4/K)[:,None,None])).mean(0)
    return full,conserved

def residues(tan,mass):
    u,x,y=tan
    phases=np.exp(1j*(np.array([x,y,0])-u))
    X=phases.sum()
    D=sqrt(25+mass-X.imag**2)
    full=np.zeros((16,16),complex)
    conserved=np.zeros((12,12),complex)
    J=currents(tan)
    count=0
    for sign in [1,-1]:
        c=(-X.real+sign*D)/2
        if abs(abs(c)-1)<1e-13:
            assert mass==0
            assert np.linalg.norm(np.hstack([sign**j*I for j in range(1,5)])@J)<1e-13
            continue
        delta=sqrt(c*c-1)
        r=sign/(abs(c)+delta)
        h=O@np.r_[1/r,r,phases]
        assert abs(h.conj()@R@h+mass/5)<1e-12
        T=np.hstack([r**j*I for j in range(1,5)])
        Y=T@J
        assert np.linalg.norm((R@h).conj()@Y)<1e-12
        conserved+=dag(Y)@R@Y/(D*delta)
        if mass:
            G=R+5*np.outer(R@h,(R@h).conj())/mass
            e=np.linalg.eigvalsh(G)
            assert abs(e[0])<1e-10 and min(e[1:])>.9999
            full+=dag(T)@G@T/(D*delta)
        count+=1
    for A,expected in [(conserved,count*(3 if mass else 2))]+([(full,3*count)] if mass else []):
        e=np.linalg.eigvalsh(A)
        assert min(e)>-1e-9
        assert sum(e>1e-11)==expected,(e,expected,tan,mass)
    return full,conserved

def check(tan,mass):
    A,B=direct(tan,mass)
    F,G=residues(tan,mass)
    if mass:assert np.max(abs(A-F))<1e-9
    assert np.max(abs(B-G))<1.e-9
    F2,G2=residues(tan+np.array([pi,0,0]),mass)
    P=np.diag(np.repeat([-1,1,-1,1],4))
    assert np.max(abs(P@F2@P-F))<1e-10 and np.max(abs(G2-G))<1e-10

rng=np.random.default_rng(56627)
generic=list(rng.uniform(-pi,pi,size=(10,3)))
generic.append(np.array([.08,.12,-.08]))
special=[np.array([a,0.,0.]) for a in [0.,pi]]
for tan in generic+special:
    for mass in (.2,1.,0.):
        check(tan,mass)
print("39 tangent and regulator cases, 2048-node quadrature, depths 1 to 4.")
print("Triangle Hessian, literal inverse, conserved currents and two residues passed.")
print("All tested positive-regulator wall forms have rank six across four depths.")
print("Massless conserved rank four at 11 generic fibers, rank two at both exceptional representatives.")
print("Equivalent character coordinates give the same reflected form after the parity change.")

for tan in generic[:10]:
    u,x,y=tan*1e-3
    k=sqrt(5./4)*(O@np.array([u,u,x,y,0]))
    X=np.exp(1j*(np.array([x,y,0])-u)).sum()
    c=(-X.real+sqrt(25-X.imag**2))/2
    gap=sqrt(5./2)*np.arccosh(c)
    assert abs(gap/np.linalg.norm(k)-1)<2.e-5
print("Ten near-origin normal transfer slopes agree with the simplex momentum.")
