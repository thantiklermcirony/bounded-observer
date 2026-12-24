"""Independent finite matrices and scalar search for the unknown-wait theorem."""
import numpy as np
from numpy.linalg import eigh,eigvalsh,norm
rng=np.random.default_rng(4873)
def pure(v):return np.outer(v,np.conj(v))
def tr(x):return np.trace(x).real
def tn(x):return abs(eigvalsh(x)).sum()
def proj(x):
    e,v=eigh(x)
    w=v[:,e>1e-12]
    return w@w.conj().T
def random_state(n):
    x=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
    x=x@x.conj().T
    return x/tr(x)
def disc(a,b,h):return np.sqrt((a+b)**2-4*a*b*h*h)

# p=cos²(u), q=cos²(v), u,v in [0,pi/2]. Given u use largest feasible v.
u=np.linspace(0,np.pi/2,20001)
for _ in range(300):
    a,b=rng.uniform(.01,1,2)
    h=rng.uniform(.001,.999)
    v=np.minimum(u+np.arccos(h),np.pi/2)
    trial=(a*np.cos(u)**2-b*np.cos(v)**2).max()
    D=disc(a,b,h)
    p=.5*(1+(a+b-2*b*h*h)/D)
    q=.5*(1-(a+b-2*a*h*h)/D)
    assert abs(np.sqrt(p*q)+np.sqrt((1-p)*(1-q))-h)<1e-11
    assert abs(2*(a*p-b*q)-(a-b+D))<1e-12
    assert -1e-12<a*p-b*q-trial<1e-8
print('300 asymmetric block optima, each against 20001 feasible angle pairs')

# Six-dimensional memory. Quantum qubit with noisy auxiliary spin, a classical
# sector and one transient level that leaks in unequal amounts to both.
tau=np.diag([.64,.36])
inflow=np.array([[.8,.1j],[-.1j,.2]])
def reduce(x):
    return np.trace(x[:4,:4].reshape(2,2,2,2),axis1=1,axis2=3)+.73*x[5,5]*inflow
def R(x):
    y=np.zeros_like(x)
    y[:4,:4]=np.kron(reduce(x),tau)
    y[4,4]=x[4,4]+.27*x[5,5]
    return y
def wait(x):
    return .43*x+.57*R(x)
def encode(H,w):
    y=np.zeros((6,6),complex)
    y[:4,:4]=np.kron(H,tau)
    y[4,4]=w
    return y

count=0
for trial in range(100):
    r,t=random_state(6),random_state(6)
    prior=rng.uniform(.34,.66)
    delta=prior*r-(1-prior)*t
    H=reduce(delta)
    C=R(delta)[4,4].real
    P=proj(H)
    Q=np.eye(2)-P
    a,b=tr(P@H),-tr(Q@H)
    if min(a,b)>1e-8:count+=1
    for d in (0,.03,.18,.49,.5):
        h=max(1-2*d,0)
        e,f=np.array([1.,0.]),np.array([h,np.sqrt(1-h*h)])
        meter=proj(a*pure(e)-b*pure(f))
        g=.5*(1+disc(max(a,0),max(b,0),h)+abs(C))
        def answer(x,E):
            y=R(x)
            m=reduce(y)
            W=np.kron(P,e[:,None])+np.kron(Q,f[:,None])
            joint=W@m@W.conj().T
            result=np.trace((np.kron(np.eye(2),E)@joint).reshape(2,2,2,2),axis1=1,axis2=3)
            return encode(result,y[4,4])
        # Read the classical block deterministically.
        def guess(x,plus):
            y=answer(x,meter if plus else np.eye(2)-meter)
            if plus!=(C>=0):y[4,4]=0
            return y
        x=delta
        for n in range(8):
            assert abs(1-prior+tr(guess(x,True))-g)<1e-11
            x=wait(x)
        for omega in [R(r),R(t),encode(random_state(2),0)]:
            y,z=guess(omega,True),guess(omega,False)
            assert norm(R(y)-y)+norm(R(z)-z)<1e-12
            assert abs(tr(y+z)-1)<1e-12 and tn(y+z-omega)/2<=d+1e-11
            if d==0:
                assert tr(guess(y,False))+tr(guess(z,True))<1e-11
        # Direct four-phase quadrature on the noiseless factor.
        if min(a,b)>1e-8:
            V=eigh(H)[1][:,::-1]
            avg=0
            for s in [1,-1,1j,-1j]:
                psi=V@np.array([1,s])/np.sqrt(2)
                om=encode(pure(psi),0)
                avg+=tr((2*pure(psi)-np.eye(2))@reduce(guess(om,True)+guess(om,False)))/4
            assert abs(avg-h)<1e-12
print('100 pairs,',count,'two-sign blocks, 5 budgets, 8 waits, stationarity, preservation and repeats')
assert count>30
for d in [0,.01,.05,.1,.25,.5]:
    h=1-2*d
    print('d %.2f   y=0.96   isolated %.8f    Y-dephase 0.98000000    Z-dephase 0.50000000'%(d,(1+.96*np.sqrt(1-h*h))/2))

# A common blockwise reader with nonprojective effects. Reference dimension 2.
from scipy.linalg import block_diag
for _ in range(100):
    vec=[]
    for dim in (1,2,3):
        z=random_state(dim)
        vec.append(z/max(eigvalsh(z))*rng.uniform(0,1))
    F=block_diag(*vec)
    V=2*F-np.eye(6)
    j,O=eigh(V)
    G=(O*np.sqrt(np.maximum(0,1-j*j)))@O.conj().T
    W=np.block([[V,G],[G,-V]])
    assert norm(W@W-np.eye(12))<1e-10
    b=rng.uniform(0,.5)
    K=[(np.sqrt(1-b)*np.eye(12)+s*np.sqrt(b)*W)[:,:6]/np.sqrt(2) for s in (1,-1)]
    E=[M.conj().T@M for M in K]
    assert norm(E[0]+E[1]-np.eye(6))<1e-11
    assert norm(E[0]-E[1]-2*np.sqrt(b*(1-b))*V)<1e-11
    # Input can be entangled with an untouched reference across system energies.
    psi=rng.normal(size=12)+1j*rng.normal(size=12)
    rho=pure(psi/norm(psi))
    y=sum(np.kron(M,np.eye(2))@rho@np.kron(M.conj().T,np.eye(2)) for M in K)
    z=np.trace(y.reshape(2,12,2,12),axis1=0,axis2=2)
    assert abs(tr(z)-1)<1e-10 and tn(z-rho)/2<=b+1e-10
print('100 degenerate-ancilla dilations with reference and sector superpositions')
