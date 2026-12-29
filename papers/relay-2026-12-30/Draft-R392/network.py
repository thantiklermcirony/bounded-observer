"""Small independent checks of the R392 free-energy minimization."""
from itertools import product
from functools import reduce
import numpy as np
from scipy.linalg import expm

Z=np.diag([1,-1])
I=np.eye(2)
X=np.array([[0,1],[1,0]])
Y=1j*X@Z


def site(n,i,C):
    return reduce(np.kron, (C if j==i else I for j in range(n)))


def signs(n):
    return np.array(list(product([-1.,1.],repeat=n)))


def mean(Y,x):
    return (Y.T @ x)/len(x)


def solve(g):
    # g is already multiplied by beta. Interior Newton for small examples.
    S=signs(len(g))
    l=np.zeros_like(g)
    for _ in range(150):
        m=1+S@l
        err=mean(S,np.log(m))-g
        if max(abs(err))<1e-11:
            return l,m,-np.mean(np.log(m))
        assert min(m)>0
        step=np.linalg.solve(S.T@(S/m[:,None])/len(m),err)
        while np.sum(abs(l-step))>=1: step=step/2
        l-=step
    raise ValueError("Newton failed")


def logm(A):
    v,B=np.linalg.eigh(A)
    assert min(v)>0
    return (B*np.log(v))@B.conj().T


def D(r,t):
    return np.trace(r@(logm(r)-logm(t))).real


def gap_checks():
    # No imposed commutation of energy with calibration. The spectator moves.
    rng=np.random.default_rng(992)
    for _ in range(100):
        beta=rng.uniform(.3,1.3)
        r0=np.diag([rng.uniform(.15,.85),0])
        r0[1,1]=1-r0[0,0]
        rho=np.kron(np.eye(4)/4,r0)
        terms=[]
        sharp=[]
        obs=[]
        for i in range(2):
            x=site(3,i,X)
            z=site(3,i,Z)
            theta=rng.uniform(.4,2.4)
            z=np.sin(theta)*z+np.cos(theta)*x
            terms.append(.5j*(x@z-z@x))
            sharp.append((x@z+z@x)@(x@z+z@x))
            obs.append((x,z))
        R=rng.normal(size=(8,8))+1j*rng.normal(size=(8,8))
        H=.075*(R+R.conj().T)
        assert np.linalg.norm(H@rho-rho@H)>1e-6
        g=-np.array([np.trace(rho@q@H).real for q in terms])
        # Direct finite-delay signed observations must have these slopes.
        t=1e-6
        U=expm(-1j*H*t)
        estimates=[(np.trace(rho@(x@U.conj().T@z-z@U.conj().T@x)@U).real/(4*t))
                   for x,z in obs]
        assert max(abs(g-estimates))<2e-6
        l,m,opt=solve(beta*g)
        M=np.eye(8)+sum(a*q for a,q in zip(l,terms))
        tau=expm(-beta*H);tau/=np.trace(tau)
        excess=D(rho,tau)-opt
        rel=D(rho@M,tau)
        add=np.mean(m*np.log(m))-np.trace(rho@M@logm(M)).real
        lower=sum(x*x*np.trace(rho@q).real for x,q in zip(l,sharp))/(8*max(m))
        assert abs(excess-rel-add)<2e-11 and add>=lower-1e-12
    print("100 nonstationary hidden systems. Slopes, exact cost split and lower bound agree.")


def network():
    beta=1.15
    for g in (np.array([.41,-.28]),np.array([.24,.29,.16]),np.array([.08,-.1,.11,.17])):
        n=len(g)
        l,m,cost=solve(beta*g)
        S=signs(n)
        energies=-np.log(m)/beta
        assert max(abs(mean(S,energies)+g))<1e-10
        for mask in product(range(2),repeat=n):
            if not sum(mask):continue
            j=np.array(mask,dtype=bool)
            coeff=np.mean(energies*np.prod(S[:,j],axis=1))
            assert np.sign(coeff)==(-1)**sum(mask)*np.sign(np.prod(g[j]))
        print("n=%d, verified %d nonzero supports, price %.8f, width %.8f"%
              (n,2**n-1,cost,np.ptp(energies)))
        if n!=2:continue
        J=np.mean(energies*np.prod(S,axis=1))
        assert abs(np.tanh(beta*J)-np.prod(np.tanh(beta*g)))<1e-10
        saving=np.sum(np.log(np.cosh(beta*g)))-cost
        assert abs(saving-np.log(np.cosh(beta*J)))<1e-10
        H=-g[0]*site(2,0,Y)-g[1]*site(2,1,Y)+J*np.kron(Y,Y)
        for t in np.linspace(0,5,51):
            U=expm(-1j*t*H)
            for j in range(2):
                x,z=site(2,j,X),site(2,j,Z)
                a=np.trace((x@U.conj().T@z-z@U.conj().T@x)@U).real/8
                assert abs(a-np.sin(2*t*g[j])*np.cos(2*t*J))<1e-11
        print("J=%.9f, saving %.9f, 102 responses agree."%(J,saving))


def bounded():
    for n in range(1,12):
        S=signs(n)
        total=np.sum(S,axis=1)
        g=.25
        W=2*n*g/np.mean(abs(total))
        h=-W*np.sign(total)/2
        h[total==0]=-np.log(np.cosh(W/2))
        C=np.mean(h)+np.log(np.mean(np.exp(-h)))
        assert abs(C-np.mean(total!=0)*np.log(np.cosh(W/2)))<1e-12
        assert max(abs(-mean(S,h)-g))<1e-12
        assert abs(np.ptp(h)-W)<1e-12
        gaps=h[:2**(n-1)]-h[2**(n-1):]
        p=2*g/W
        for t in (.137,1.,2.7):
            pred=p*np.sin(t*W) if n%2 else 2*p*np.sin(t*W/2)*np.cos(t*np.log(np.cosh(W/2)))
            assert abs(np.mean(np.sin(t*gaps))-pred)<1e-12
    print("Minimum range and tie levels at n=1..11, 33 finite-delay checks passed.")


if __name__=='__main__':
    network()
    gap_checks()
    bounded()
