"""R348. What complex amplitudes between unequal durations can resolve.

Synthetic finite-dimensional checks. Python 3.11 and NumPy. The inference
gets the represented observable algebra, alpha on it, and an oracle for
tau(X U^k), tau=Tr/N. It has no U matrix or hidden link factorizations.
The observer needs a common phase convention across different durations.
"""
import os
for key in ("OPENBLAS_NUM_THREADS","OMP_NUM_THREADS","MKL_NUM_THREADS"):
    os.environ[key]="1"
from math import pi
import numpy as np

if not __debug__:
    raise RuntimeError("Assertions required.")
TOL=2e-9
rng=np.random.default_rng(348119)

def check(a,b):
    assert np.max(np.abs(np.subtract(a,b)))<TOL

def star(A):
    return A.conj().T

def power(A,n):
    return np.linalg.matrix_power(A,n)

def unitary(A):
    check(star(A)@A,np.eye(len(A)))

def random_u(d):
    return np.linalg.qr(rng.normal(size=(d,d))+1j*rng.normal(size=(d,d)))[0]

def canonical(Q):
    # Lift the projective action by making the largest entry in row 0
    # positive. All fixtures use a unique nonzero pivot.
    j=np.argmax(abs(Q[0]))
    return Q*np.conj(Q[0,j])/abs(Q[0,j])

def tau(X):
    return np.trace(X)/len(X)

class Algebra:
    """Known direct sum of M_a tensor I_c in the laboratory coordinates."""
    def __init__(self,types):
        self.types=types
        self.blocks=[]
        self.N=0
        for a,c in types:
            self.blocks.append(slice(self.N,self.N+a*c))
            self.N+=a*c

    def local(self,i,X):
        a,c=self.types[i]
        assert X.shape==(a,a)
        out=np.zeros((self.N,self.N),complex)
        out[self.blocks[i],self.blocks[i]]=np.kron(X,np.eye(c))
        return out

    def project(self,i):
        return self.local(i,np.eye(self.types[i][0]))

    def read(self,i,X):
        a,c=self.types[i]
        Y=X[self.blocks[i],self.blocks[i]].reshape(a,c,a,c)
        R=np.trace(Y,axis1=1,axis2=3)/c
        check(self.local(i,R),X)
        return R

    def units(self):
        for i,(a,c) in enumerate(self.types):
            for E in np.eye(a*a).reshape(a*a,a,a):
                yield self.local(i,E)

    def action(self,dest,links,hidden):
        U=np.zeros((self.N,self.N),complex)
        for i,j in enumerate(dest):
            assert self.types[i]==self.types[j]
            U[self.blocks[j],self.blocks[i]]=np.kron(links[i],hidden[i])
        unitary(U)
        return U

def cycles(dest):
    seen=set()
    for i in range(len(dest)):
        if i in seen:
            continue
        path=[]
        while i not in seen:
            seen.add(i)
            path.append(i)
            i=dest[i]
        assert i==path[0]
        yield path

def lift(D,alpha):
    # alpha(P_j) = P_i gives the transition i -> j in the forward U.
    dest=[None]*len(D.types)
    for j in range(len(dest)):
        image=alpha(D.project(j))
        scores=[abs(tau(D.project(i)@image)) for i in range(len(dest))]
        i=int(np.argmax(scores))
        check(image,D.project(i))
        dest[i]=j
    assert sorted(dest)==list(range(len(dest)))
    links=[]
    for i,j in enumerate(dest):
        a,c=D.types[i]
        def image(r):
            E=np.zeros((a,a),complex)
            E[r,0]=1
            return D.read(i,alpha(D.local(j,E)))
        P=image(0)
        k=np.argmax(P.diagonal().real)
        v=P[:,k]/np.sqrt(P[k,k].real)
        # Q_i^* |r><0| Q_i v = Q_i^* |r> in the chosen convention.
        Q=star(np.column_stack([image(r)@v for r in range(a)]))
        unitary(Q)
        links.append(Q)
    return dest,links

def newton(moments):
    # Monic coefficients b_k of z^c + b_1 z^(c-1) + ... + b_c.
    coeff=[1.+0j]
    for k in range(1,len(moments)+1):
        coeff.append(-sum(coeff[k-i]*moments[i-1] for i in range(1,k+1))/k)
    return np.array(coeff)

def infer(D,alpha,signal,offsets=None):
    dest,links=lift(D,alpha)
    if offsets is not None:
        links=[np.exp(1j*f)*Q for f,Q in zip(offsets,links)]
    hidden=[np.eye(c,dtype=complex) for a,c in D.types]
    spectra=[]
    for path in cycles(dest):
        i=path[0]
        a,c=D.types[i]
        V=np.eye(a)
        for j in path:
            V=links[j]@V
        p=[]
        for k in range(1,c+1):
            # A projector-weighted clock comparison at duration k L.
            # The trace convention requires N/a, not N/(a c).
            X=D.local(i,power(star(V),k))
            p.append(signal(X,k*len(path))*D.N/a)
        values=np.roots(newton(p))
        check(abs(values),1.)
        spectra.append(values)
        hidden[path[-1]]=np.diag(values)
    return D.action(dest,links,hidden),spectra

def match(x,y):
    # These eigenvalues are well separated. Do not rely on ordering from roots().
    assert len(x)==len(y)
    other=list(y)
    for z in x:
        j=int(np.argmin(abs(np.array(other)-z)))
        check(z,other.pop(j))

def build(D,dest,links,spectra):
    # Hide each prescribed one-cycle spectrum in random unitary links.
    hidden=[None]*len(dest)
    for path,values in zip(cycles(dest),spectra):
        c=len(values)
        Q=random_u(c)
        W=Q@np.diag(values)@star(Q)
        R=np.eye(c,dtype=complex)
        for j in path[:-1]:
            hidden[j]=random_u(c)
            R=hidden[j]@R
        hidden[path[-1]]=W@star(R)
    return D.action(dest,links,hidden)

def test_model(D,U,spectra,depth):
    alpha=lambda X:star(U)@X@U
    used=[]
    def signal(X,k):
        used.append(k)
        return tau(X@power(U,k))
    Ufit,got=infer(D,alpha,signal)
    for a,b in zip(got,spectra):
        match(a,b)
    expected=list(used)
    # Independently rephase every active link. The inferred hidden cycle
    # spectra must counter-rotate, leaving all observable amplitudes intact.
    angles=rng.uniform(.2,1.2,len(D.types))
    Uother,other=infer(D,alpha,signal,angles)
    dest,_=lift(D,alpha)
    for path,values,observed in zip(cycles(dest),spectra,other):
        match(values*np.exp(-1j*sum(angles[j] for j in path)),observed)
    for X in D.units():
        for Q in (Ufit,Uother):
            check(star(Q)@X@Q,alpha(X))
    # At all requested and many held-out durations, including negative
    # differences, compare every observable matrix unit across both lifts.
    count=0
    for k in range(-depth,depth+1):
        actual=power(U,k)
        for Q in (Ufit,Uother):
            diff=actual-power(Q,k)
            for X in D.units():
                check(tau(X@diff),0.)
                count+=1
    return expected,count

def pair(D,U,V):
    unitary(U)
    unitary(V)
    R=V@star(U)
    assert np.linalg.norm(R-np.eye(D.N)*tau(R))>.1
    for X in D.units():
        check(star(U)@X@U,star(V)@X@V)
        check(R@X,X@R)

def sharp(c,L):
    # An unaffected one-dimensional sector fixes a relative convention.
    # Its U phase is identical in both models.
    a=2
    D=Algebra([(a,c)]*L+[(1,1)])
    dest=[(j+1)%L for j in range(L)]+[L]
    links=[canonical(random_u(a)) for _ in range(L)]+[np.ones((1,1))]
    poles=np.exp(2j*pi*np.arange(c)/c)
    rotated=poles*np.exp(1j*pi/c)
    spectator=np.array([np.exp(.31j)])
    U=build(D,dest,links,[poles,spectator])
    V=build(D,dest,links,[rotated,spectator])
    pair(D,U,V)
    for k in range(1,c*L):
        diff=power(U,k)-power(V,k)
        for X in D.units():
            check(tau(X@diff),0.)
    active=np.eye(a)
    for Q in links[:L]:
        active=Q@active
    X=D.local(0,power(star(active),c))
    gap=tau(X@(power(U,c*L)-power(V,c*L)))
    check(gap,2*a*c/D.N)
    count=0
    for device,values in ((U,poles),(V,rotated)):
        used,n=test_model(D,device,[values,spectator],2*c*L+1)
        assert used==list(range(L,c*L+1,L))+[1]
        count+=n
    print("c=%d L=%d. Equal on all units through %d. First gap %.8f at %d."%
          (c,L,c*L-1,gap.real,c*L))
    return count

def bare_trace_failure():
    # Active V=diag(1,-1). Changing W to -W preserves the total
    # spectrum, since opposite signs on the active eigenspaces exchange.
    D=Algebra([(2,2),(2,2),(1,1)])
    dest=[1,0,2]
    Z=np.diag([1.,-1.])
    links=[np.eye(2),Z,np.ones((1,1))]
    values=np.exp(1j*np.array([-.6,.6]))
    spectator=np.array([1.])
    U=build(D,dest,links,[values,spectator])
    V=build(D,dest,links,[-values,spectator])
    pair(D,U,V)
    match(np.linalg.eigvals(U),np.linalg.eigvals(V))
    for k in range(1,33):
        check(tau(power(U,k)),tau(power(V,k)))
    X=D.local(0,Z)
    gap=tau(X@(power(U,2)-power(V,2)))
    check(gap,8*np.cos(.6)/9)
    print("Isospectral control. Bare traces agree. Sector insertion at k=2 gives gap %.8f."%gap.real)
    return sum(test_model(D,Q,[p,spectator],11)[1] for Q,p in ((U,values),(V,-values)))

def unequal_cycles():
    # Forward sector indices in different cycles are intentionally interleaved.
    D=Algebra([(3,3),(2,2),(3,3),(2,2),(2,2)])
    dest=[2,4,0,1,3]
    links=[canonical(random_u(a)) for a,c in D.types]
    spectra=[np.exp(1j*np.array([-2.3,-.1,1.1])),np.exp(1j*np.array([-1.2,1.8]))]
    U=build(D,dest,links,spectra)
    used,count=test_model(D,U,spectra,17)
    assert used==[2,4,6,3,6]
    print("Interleaved cycles. Two distinct insertions at k=6. Durations",*used)
    return count

if __name__=="__main__":
    print("Seed 348119. Normalized complex traces. Absolute tolerance 2e-9.")
    n=unequal_cycles()+bare_trace_failure()
    for c,L in [(1,3),(2,2),(3,3),(4,2),(5,3),(6,2)]:
        n+=sharp(c,L)
    print(n,"matrix-unit trace comparisons, including two active phase conventions.")
    print("Synthetic ideal amplitudes. No finite-shot or root-conditioning guarantee.")
