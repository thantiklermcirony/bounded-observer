"""An autonomous crossing with drift and a degenerate recording bit."""
import numpy as np
import scipy.sparse as sp
from scipy.sparse.linalg import expm_multiply
from scipy.linalg import expm
from math import pi
def eq(a,b,t=1.e-10):
    d=float(np.max(abs(np.asarray(a)-b)))
    assert d<t,d
def packet(x,t):
    m=4096
    k=2*pi*np.fft.fftfreq(m)
    r=(k-pi/2)/1.25
    f=np.zeros(m)
    b=abs(r)<1
    f[b]=np.exp(-.4/(1-r[b]**2))
    a=np.fft.ifft(f*np.exp(-1j*t*(1-np.cos(k))),norm='ortho')[x%m]
    return a/np.linalg.norm(f)
def twisted(x,H,U,K):
    d=len(H)
    L=len(x)
    i=np.flatnonzero(x==0)[0]
    R=sp.diags(np.ones(L-1),-1).tocsr()
    R[i,i-1]=0
    J=sp.csr_matrix(([1.],([i],[i-1])),shape=(L,L))
    B=sp.kron(R,sp.eye(d))+sp.kron(J,U)
    return (sp.kron(sp.eye(L),H)+K*(sp.eye(d*L)-(B+B.T.conj())*.5)).tocsr()
X=np.array([[0.,1],[1.,0]])
I=np.eye(2)
z=np.array([1.,0])
C=sp.block_diag([I,X]).toarray()
def run(K,omega):
    x=np.arange(-320,320)
    t0=1.25
    # System in |0>, blank bit in |0>. Drift does not act on the blank bit.
    H=np.kron(.5*omega*(I+X),I)
    A=twisted(x,H,C,K)
    v=np.kron(z,z)
    phi=packet(x,-K*t0)
    eq(np.linalg.norm(phi),1.,1.e-7)
    initial=np.kron(phi/np.linalg.norm(phi),v)
    times=np.array([1.75,2.25,2.75])
    y=np.stack([expm_multiply((-1j*t)*(A-K*sp.eye(A.shape[0],format='csr')),initial)*np.exp(-1j*t*K) for t in times])
    predicted=C@expm(-1j*t0*H)@v
    p=np.linalg.norm(predicted[1::2])**2
    errors=[];reads=[]
    for t,w in zip(times,y):
        eq(np.vdot(w,w),1.,3.e-10)
        eq(np.vdot(w,A@w),np.vdot(initial,A@initial),1.e-7)
        ideal=np.kron(packet(x,K*(t-t0)),expm(-1j*(t-t0)*H)@predicted)
        errors.append(np.linalg.norm(ideal-w))
        reads.append(abs(p-np.linalg.norm(w[1::2])**2))
    return p,max(errors),max(reads)
print("Drift   K    intended bit   worst state error   worst bit error")
for omega in [.6,1.8]:
    for K in [8,16,32,64,128]:
        p,a,b=run(K,omega)
        print("%4.1f  %3d     %.6f       %.8f         %.8f"%(omega,K,p,a,b))
    assert a<.06 and b<.01
# A non-directional point input is not the designed clock. At zero drift
# the left half before the crossed link remains in the initial target state.
x=np.arange(-180,180)
A=twisted(x,np.zeros((2,2)),X,1)
v=np.zeros(2*len(x))
v[2*179]=1
w=expm_multiply(-70j*A,v)
p=np.linalg.norm(w[1::2])**2
assert .45<p<.55
print("One-site input at zero drift, flip probability %.6f"%p)
# Two clocks drive noncommuting Pauli rotations at separated instants.
# Use a smaller lattice to check the actual joint generator, not chained free maps.
def joint(K):
    x=np.arange(-54,54)
    L=len(x)
    T=.86
    H=.5*(I+X)
    U=np.diag([1.,1j])
    V=expm(-.69j*X)
    H1=twisted(x,H,U,K); H2=twisted(x,np.zeros((2,2)),V,K)
    perm=np.arange(L*L*2).reshape(L,L,2).transpose(1,0,2).reshape(-1)
    A=sp.kron(sp.eye(L),H2,format='csr')+sp.kron(sp.eye(L),H1,format='csr')[perm][:,perm]
    def state(t):
        return np.kron(packet(x,K*(t-.23)),packet(x,K*(t-.57)))
    v=np.kron(state(0),z);v/=np.linalg.norm(v)
    w=expm_multiply((-1j*T)*A,v)
    def ideal(u,v):
        p=expm(-.29j*H)@v@expm(-.34j*H)@u@expm(-.23j*H)@z
        return np.kron(state(T),p)
    return np.linalg.norm(w-ideal(U,V)),np.linalg.norm(w-ideal(V,U))
for k in (18,42):
    a,b=joint(k)
    print("Two clocks K=%d, ordered error %.6f, reversed error %.6f"%(k,a,b))
assert a<.12 and b>.5
