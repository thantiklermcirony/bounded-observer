"""Finite checks of the Gaussian-limit proof. No simulation of a large-q limit."""
from itertools import product,combinations
import numpy as np
from scipy.linalg import expm
from gauge import O,action,dag
if not __debug__:raise RuntimeError('Enable assertions')
rng=np.random.default_rng(566777)
q=3
Id=np.eye(q)
def herm():
    z=rng.normal(size=(q,q))+1j*rng.normal(size=(q,q))
    return (z+dag(z))/6
def realpair(a,b):return np.vdot(a,b).real
def step(U,Y,h):return expm(1j*h*Y)@U
def jet(U,Y):
    # Taylor terms through second order for each fundamental triple.
    a=1j*Y@U;b=-Y@Y@U/2
    def triple(i,j,k):
        w=U[i]@dag(U[j])
        x=a[i]@dag(U[j])+U[i]@dag(a[j])
        y=b[i]@dag(U[j])+a[i]@dag(a[j])+U[i]@dag(b[j])
        return np.array([w@U[k],x@U[k]+w@a[k],y@U[k]+x@a[k]+w@b[k]])
    g=h=0.
    for i,j,k in combinations(range(5),3):
        u,v,w=triple(i,j,k)-triple(k,j,i)
        g+=realpair(u,v)
        h+=realpair(v,v)+2*realpair(u,w)
    return g,h
def direction(U,T):
    # A real polynomial four-component test, t=3.
    R=U@dag(U[4])
    def W(T):
        M=sum(dag(v)@T@v for v in R)/5
        return sum(v@M@dag(v) for v in R)/5
    F=np.array([R[k]@T@dag(R[k])-.3*T for k in range(4)])
    w=W(F)
    return (2/25)*np.einsum('ij,ikl->jkl',O,F+w+W(w))

basis=[np.outer(t,t) for t in Id]
for i,j in combinations(range(q),2):
    b=np.outer(Id[i],Id[j])
    basis.extend([(b+b.T)/np.sqrt(2),1j*(b-b.T)/np.sqrt(2)])
probes=[(1/(q*(q+1)),b) for b in basis[:q]]
for phases in product((1,np.exp(2j*np.pi/3),np.exp(-2j*np.pi/3)),repeat=q-1):
    u=np.array((1,)+phases)/np.sqrt(q)
    probes.append((q/((q+1)*3**(q-1)),np.outer(u,u.conj())))
for run in range(8):
    U=expm(1j*np.array([herm() for _ in range(5)]))
    T=probes[3+run][1]
    Y=direction(U,T)
    d,h=jet(U,Y)
    eps=2e-5
    A,B=[step(U,Y,s*eps) for s in (1,-1)]
    assert abs((action(A)-action(B))/(2*eps)-d)<3e-9
    Y1,Y2=[direction(V,T) for V in (A,B)]
    moving=(jet(A,Y1)[0]-jet(B,Y2)[0])/(2*eps)
    correction=jet(U,(Y1-Y2)/(2*eps))[0]
    assert abs(moving-h-correction)<5e-9
    direct=sum(w*np.array(jet(U,direction(U,t)))**[2,1] for w,t in probes)
    averaged=sum(np.array(jet(U,direction(U,t)))**[2,1] for t in basis)/(q*(q+1))
    assert np.max(abs(direct-averaged))<1e-11
    assert np.linalg.norm(jet(U,direction(U,Id)))<1e-12
print("Eight five-door triples of checks passed: jet, moving direction, probe second moment.")

# Scalar integration on the circle. All factors and derivatives are nonconstant.
x=2*np.pi*np.arange(8192)/8192
S=1-np.cos(x); d=np.sin(x); h=np.cos(x)
w=2+np.cos(2*x); dw=-2*np.sin(2*x)
Y=1+.35*np.sin(x); dy=.35*np.cos(x)
cut=.8+.2*np.cos(x); dc=-.2*np.sin(x)
for beta in (1,7,128):
    X=np.sqrt(beta)*d*Y
    weight=w*np.exp(-beta*S)
    weight/=weight.sum()
    for k in range(6):
        psi=X**k
        derivative=k*X**(k-1) if k else 0
        lhs=cut*X*psi
        rhs=cut*derivative*(h*Y**2+d*Y*dy)+psi*(cut*(dy+Y*dw/w)+dc*Y)/np.sqrt(beta)
        assert abs(weight@(lhs-rhs))<1e-11
print("All 18 circle identities passed including drift, weight and cutoff.")
print("No large-q sample or physical measurement is used.")

# A restricted one-angle equilibrium, not the full Haar ensemble.
from wall import X as sx,Z as sz,S as spin,I as spin_id
n=16384
theta=2*np.pi*np.arange(n)/n
U=np.tile(np.eye(2,dtype=complex),(n,5,1,1))
U[:,0]=np.cos(theta)[:,None,None]*np.eye(2)+1j*np.sin(theta)[:,None,None]*sx
U[:,1]=1j*sz
S0=12*np.sin(theta)**2
# The exact 32x32 unmarked one-layer determinant for this q=2 family.
logw=[]
for chunk in np.split(U,64):
    Q=np.einsum('niab,nicd->niacbd',chunk,chunk.conj()).reshape(-1,5,4,4)
    def hop(s,v):return np.einsum('iab,nicd->nacbd',s,v).reshape(-1,16,16)
    W=np.tile(5.75*np.eye(32,dtype=complex),(len(chunk),1,1))
    W[:,:16,16:]=hop(spin-spin_id,Q)
    W[:,16:,:16]=-hop(spin+spin_id,Q.conj().swapaxes(2,3))
    signs,logs=np.linalg.slogdet(W)
    assert np.max(abs(signs-1))<1e-10
    logw.extend(logs)
t=3
c=(1-(9/25)**t)/4
T0=(np.eye(2)+sx)/2
for i in range(0,n,137):
    assert abs(action(U[i])-S0[i])<1e-12
    R=U[i]
    def loop(A):
        b=sum(dag(v)@A@v for v in R)/5
        return sum(v@b@dag(v) for v in R)/5
    y0=2/25*(T0+loop(T0)+loop(loop(T0)))
    Y=np.zeros_like(R);Y[0]=y0;Y[2]=-y0
    assert abs(jet(R,Y)[0]-4*c*np.sin(2*theta[i]))<1e-12
print("One-angle quadrature, 32x32 full determinant, first three return terms")
print("beta  mean ring cost    normalized second   normalized fourth")
for beta in (1,4,16,64,256,1024,4096):
    x=np.sqrt(beta)*4*c*np.sin(2*theta)/((c/3)*np.sqrt(24))
    y=np.asarray(logw)-beta*S0
    for step in (1,2):
        w=np.exp(y[::step]-y.max());w/=w.sum()
        moments=np.array([w@S0[::step],w@x[::step]**2,w@x[::step]**4])
        if step==1:ref=moments
        else:assert max(abs(ref-moments))<1e-9
    print(f"{beta:4d}",*(f"{v:15.9f}" for v in ref))
assert abs(ref[1]-1)<.001 and abs(ref[2]-3)<.01
assert abs(float(S0[0]))<1e-14 and x[0]==0
print("Restricting directly to theta=0 gives zero at every beta.")
