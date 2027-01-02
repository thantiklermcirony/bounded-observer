"""R578. Forward overlap and rigidity checks for the full twist torus."""
import numpy as np
if not __debug__:
    raise RuntimeError("Enable assertions")
rng=np.random.default_rng(578051)
pi=np.pi
I=np.eye(2,dtype=complex)
X=np.array([[0,1],[1,0]],complex)
Y=np.array([[0,-1j],[1j,0]])
Z=np.diag([1.,-1.])
xyz=[X,Y,Z]
def adj(t):return t.conj().T
def equal(a,b,eps=2e-10):
    assert np.max(abs(a-b))<=eps,(a,b)
def op(a):return np.linalg.norm(a,ord=2)
def norm2(v):return np.trace(adj(v)@v).real/2
def r(A,x):return np.cos(x)*I+1j*np.sin(x)*A
def ortho():
    v=rng.normal(size=3)
    return np.tensordot(v/np.linalg.norm(v),xyz,axes=1)
def un():
    return np.exp(2j*pi*rng.random())*r(ortho(),rng.uniform(-pi,pi))
E=np.kron(np.array([[1.],[1.]])/np.sqrt(2),I)
F=np.kron(np.array([[1.],[-1.]])/np.sqrt(2),I)
J=np.hstack([E,F])
basis=[I,1j*X,1j*Y,1j*Z]
bell=np.eye(2).flatten()/np.sqrt(2)
launch=np.kron(E,I)@bell
orig=np.zeros(3)
pulses=[orig]+[v*pi/2 for v in np.eye(3)]
Q=np.array([pi/2,pi/2,0])
h=-1j*Z
def U(k):
    a,b,c=[r(m,q) for m,q in zip(xyz,k)]
    return np.block([[0*I,a@b@c],[c@b@a,0*I]])
def V(k,D):
    return U(k)@(E@adj(E)+F@D@adj(F))
def H(k,j):
    return -1j*adj(U(k))@U(k+pi/2*np.eye(3)[j])
def energies(k):
    x,y,z=k
    return [(1-np.cos(2*y)*np.cos(2*z))/2,
            (1-np.cos(2*x)*np.cos(2*z))/2,
            (1-np.cos(2*x)*np.cos(2*y))/2]
def first(k):return np.kron(V(k,un()),I)@launch
def vector(L,w):return np.kron(L,I)@w
def readout(k,d):
    # Coherent schedules. Inner products below are X + i Y programme readings.
    t=vector(V(k,d),first(Q))
    answers=[]
    for u in [orig,Q]:
        answers.append(sum(np.vdot(vector(V(u,un()),first(p)),t)*m for p,m in zip(pulses,basis)))
    R=E@answers[0]+F@h@answers[1]
    recovered=adj(F)@adj(U(k))@R@adj(h)
    equal(recovered,d)
    ref=vector(V(k,d),first(pulses[-1]))
    out=np.vdot(ref,np.kron(np.kron(Z,I),I)@t)
    equal(out,np.trace(d)/2)
    equal((1-out.real)/2,norm2(d-I)/4)
for _ in range(80):
    k=rng.uniform(0,2*pi,3)
    d=un()
    readout(k,d)
    equal(np.vdot(vector(V(orig,un()),first(orig)),vector(V(Q,d),first(Q))),np.trace(d)/2)
    for j in range(3):
        delta=rng.uniform(0,2*pi)
        l=k+delta*np.eye(3)[j]
        d2=un()
        H0=H(k,j)
        equal(H0,adj(H0))
        equal(H0@H0,np.eye(4))
        B=adj(E)@H0@F
        b2=energies(k)[j]
        equal(adj(B)@B,b2*I)
        W=V(l,d2)-V(k,d)
        R=adj(E)@adj(W)@W@F
        equal(R,-1j*np.sin(delta)*B@(d2-d))
        z=[np.vdot(vector(W,first(p))/2,vector(W,first(Q))/2) for p in pulses]
        equal(16*sum(abs(t)**2 for t in z),norm2(R))
        equal(norm2(R),np.sin(delta)**2*b2*norm2(d2-d))
        # The upper derivative bound is tested for arbitrary tangents.
        T=un()
        rates=rng.normal(size=2)
        Q0=T@np.diag(rates)@adj(T)
        L=H0+F@Q0@adj(F)
        c=max(1.,op(L))
        a=np.sqrt(max(0.,1-b2))
        assert op(Q0)*(c-a)<=c*c-1+1e-10
        # Saturate locally by taking Q0 proportional to the negative diagonal.
        a0=adj(F)@H0@F
        c=1.2
        opt=-(c*c-1)/(c-a)*a0/a
        equal(op(H0+F@opt@adj(F)),c)
print("80 random two-step reconstructions and 240 off-diagonal gain identities passed.")
print("240 arbitrary derivative tests and 240 pointwise saturators passed.")
def var(A,ax):
    return np.mean(abs(A-A.mean(axis=ax,keepdims=True))**2)*2
def check(D,ks):
    # Tensor grid samples from exact trigonometric examples.
    d=var(D,(0,1,2))
    v=0.
    score=0.
    for j,w in enumerate(energies(ks)):
        v+=var(D,j)
        for t in range(D.shape[j]):
            shift=2*pi*t/D.shape[j]
            sq=np.sum(abs(D-np.roll(D,t,axis=j))**2,axis=(-2,-1))/2
            score+=np.mean(np.sin(shift)**2*w*sq)/D.shape[j]
    assert d<=v+1e-12
    assert d*d<=12*score+1e-12
    return d,score
n=32
theta=np.arange(n)*2*pi/n
ks=np.meshgrid(theta,theta,theta,indexing='ij')
for a,b,c in [(0,0,0),(1,0,0),(0,4,0),(2,3,4),(4,0,-3)]:
    D=np.exp(1j*(a*ks[0]+b*ks[1]+c*ks[2]))[...,None,None]*I
    d,score=check(D,ks)
    print("phase exponents",a,b,c,"variance %.6f, score %.6f"%(d,score))
for y in np.arange(4)*pi/2:equal(np.exp(4j*y)*I,I)
equal(np.exp(4j*pi/4)*I,-I)
for j in range(65):
    t=rng.uniform(0,2*pi)
    k=rng.uniform(0,2*pi,3)
    d=r(ortho(),t)
    D=lambda u:r(Y,4*u[1])@d
    readout(k,D(k))
print("Fourier-grid alias verified, plus 65 varying noncommuting cases.")
