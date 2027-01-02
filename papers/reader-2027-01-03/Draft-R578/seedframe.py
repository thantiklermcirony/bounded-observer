"""R578. Verify a frame in 8, 13 and 16 dimensions."""
import numpy as np
if not __debug__:raise RuntimeError("Enable assertions.")
rng=np.random.default_rng(57852)
def adj(x):return x.conj().T
def same(a,b):
    np.testing.assert_allclose(a,b,atol=1e-12,rtol=1e-12)
def norm2(a):
    return np.vdot(a,a).real
I=np.eye(2)
X=np.array([[0.,1.],[1.,0.]])
Y=np.array([[0,-1j],[1j,0]])
Z=np.diag([1.,-1.])
g=np.tile(I.flatten(),2)/2.
O=np.zeros(3)
Q=np.array([1.,1.,0.])*np.pi/2
pulses=[O]+list(np.eye(3)*np.pi/2)
def U(k):
    a,b,c=[np.cos(t)*I+1j*np.sin(t)*m for t,m in zip(k,[X,Y,Z])]
    return np.kron(np.block([[0*I,a@b@c],[c@b@a,0*I]]),I)
def words(f,a):
    return np.column_stack([f(u)@f(r)@a for u in [O,Q] for r in pulses])
B=words(U,g)
same(adj(B)@B,np.eye(8))
same(B[:,0],g)
P=np.linalg.qr(rng.normal(size=(13,13))+1j*rng.normal(size=(13,13)))[0]
z=P[:,:8]@g
print("reference Gram identity, launch fixed")
for drift in (0.,0.16):
    def V(k):
        b=np.eye(13,dtype=complex)
        b[:8,:8]=U(k)
        b[8:,8:]*=np.exp(1j*k.sum())
        angle=drift*np.sin(k[0]+k[1])
        T=np.eye(13)
        T[0,0]=T[8,8]=np.cos(angle)
        T[0,8]=-np.sin(angle)
        T[8,0]=np.sin(angle)
        return P@T@b@adj(P)
    W=words(V,z)
    same(V(O)@z,z)
    G=adj(W)@W
    l,S=np.linalg.eigh(G)
    assert min(l)>0.
    K=(S*l**(-.5))@adj(S)
    J=W@K
    same(adj(J)@J,np.eye(8))
    eta=np.linalg.norm(G-np.eye(8),2)
    assert np.linalg.norm(J[:,0]-z)<=eta/(1+np.sqrt(1-eta))+1.e-12
    residual=[]
    leakage=[]
    for k in rng.uniform(-np.pi,np.pi,(100,3)):
        A=adj(B)@U(k)@B
        C=adj(words(V,V(O)@z))@V(k)@W
        M=K@C@K
        e=1.-np.trace(adj(A)@M).real/8
        leak=norm2((np.eye(13)-J@adj(J))@V(k)@J)
        same(16*e,norm2(V(k)@J-J@A))
        same(16*e,norm2(M-A)+leak)
        residual.append(e)
        leakage.append(leak)
    if drift==0.:
        same(residual,np.zeros(100))
        same(leakage,np.zeros(100))
    else:
        assert min(np.mean(residual),np.mean(leakage))>0.
    print("13D coupling",drift,"Gram error %.5f, mean defect %.6f, mean leakage per input %.6f"%(eta,np.mean(residual),np.mean(leakage)/8))
def tick(k):return np.kron(U(k),X)
a=np.kron(g,[1,0])
W=words(tick,a)
same(adj(W)@W,np.eye(8))
same(np.vdot(a,tick(O)@a),0)
for k in rng.uniform(-np.pi,np.pi,(100,3)):
    C=adj(words(tick,tick(O)@a))@tick(k)@W
    same(C,adj(B)@U(k)@B)
    same(adj(W)@tick(k)@W,np.zeros((8,8)))
print("16D hidden clock mimics every padded overlap tested but moves the launch into an orthogonal state")
