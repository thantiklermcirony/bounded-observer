"""Small matrix controls for Journey. NumPy, deterministic sampling."""
import numpy as np
from math import pi,sqrt,sin,ceil
rng=np.random.default_rng(872)
def unit(n):
    return np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))[0]
def prop(H,t):
    l,u=np.linalg.eigh(H)
    return (u*np.exp(-1j*l*t))@u.conj().T
def bond(H,i,j,a):
    n=len(a)
    H[j*n:(j+1)*n,i*n:(i+1)*n]=a
    H[i*n:(i+1)*n,j*n:(j+1)*n]=a.conj().T
def weight(M,j):return pi/12*sqrt((j+1)*(M-j))
n=4
W=np.eye(n)[[0,1,3,2]]
I=np.eye(n,dtype=complex)
for _ in range(20):
    m=6
    M=2*m
    gates=[unit(n) for _ in range(m-1)]+[I]
    H=np.zeros((M*n,M*n),complex)
    U=I
    for j,G in enumerate(gates):
        U=G@U
        for lane in (0,1):
            i=2*j+lane-1 if j else 0
            k=2*j+lane+1 if j<m-1 else M-1
            A=W if lane and j==m-1 else G
            bond(H,i,k,weight(M,j)*A/(sqrt(2) if j==0 else 1))
    full=prop(H,6.)[:,:n]
    assert np.linalg.norm(full[:n]-(-1j)**M*U.conj().T@W@U)<1e-11
    assert np.linalg.norm(full[n:])<1e-11
    assert np.linalg.norm(full[:n]-I)>1
    # Independent unfolding comparison at three interior times.
    F=np.zeros(((M+1)*n,(M+1)*n),complex)
    allg=gates+[W@a.conj().T@W for a in reversed(gates)]
    for j,G in enumerate(allg):bond(F,j,j+1,weight(M,j)*G)
    for t in (.42,2.73,4.91):
        out=prop(F,t)[:,:n].reshape(M+1,n,n)
        sym=(out+W@out[::-1])/sqrt(2)
        physical=np.concatenate([sqrt(2)*sym[:1],np.repeat(sym[1:m],2,axis=0),sym[m:m+1]])
        assert np.linalg.norm(physical.reshape(M*n,n)-prop(H,t)[:,:n])<1e-11
    # Branches and unequal real site energies leave the tree return scalar.
    H=np.kron(np.diag(rng.normal(size=M)),I)
    for j in range(1,M):bond(H,(j-1)//2,j,rng.uniform(.2,1.4)*unit(n))
    for t in (.7,2.,6.):
        ret=prop(H,t)[:n,:n]
        assert np.linalg.norm(ret-I*np.trace(ret)/n)<1e-11
print("20 noncommuting loop returns, 60 interior fold tests and 60 tree controls passed")

def moving(M,steps):
    # A variable phase followed by a noncommuting rotation and a copied flag.
    # Five spatial regions split by the two sensor crossings and the circuit.
    s=1.5
    l=ceil(M*sin(pi*s/12)**2)
    m=M//2
    X=np.array([[0,1],[1,0]],complex)
    H=np.array([[2.,1.],[1.,-2.]],complex)/sqrt(5)
    def phase(t):return np.diag([1,np.exp(1j*(t+.3*sin(2*t)))])
    def gates(t,u):
        B=phase(t)
        return np.array([np.eye(2),B,H@B,X@H@X@H@B,X@phase(u).conj().T@H@X@H@B])
    target=gates(s,6-s)[-1]@np.array([1,1j])/sqrt(2)
    tr=np.diag([weight(M,j) for j in range(M)],1)
    step=prop(tr+tr.T,6/steps)
    y=np.zeros((M+1,2),complex)
    y[0]=np.array([1,1j])/sqrt(2)
    regions=np.searchsorted([l,m-1,m+2,M+1-l],np.arange(M+1),side='right')
    for k in range(steps):
        t=6*(k+.5)/steps
        G=gates(t,t)[regions]
        y=np.einsum('ijk,ik->ij',G,step@np.einsum('ikj,ik->ij',G.conj(),y))
    assert abs(np.linalg.norm(y)-1)<1e-9
    y[-1]-=(-1j)**M*target
    return np.linalg.norm(y)
print("Moving gate, vector error against ordered samples")
for m in (16,32,64,128):
    low=moving(m,384)
    high=moving(m,768)
    assert abs(low-high)<.0001
    assert high<2*1.6*1152/sqrt(m)
    print(m,format(high,'.5f'))
