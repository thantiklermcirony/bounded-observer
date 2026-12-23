"""Interference, weak response and order tests for the two orientations."""
import numpy as np
from scipy.linalg import expm
def flow(z,p):
    return ((1-1j)*z@p+(1+1j)*p@z)/2
def norm(a):return np.linalg.norm(a)
def strain(z,p,t):
    r=expm((1+1j)*t*z/2)
    return r.conj().T@p@r
def two_ports(z,p,v):
    u=z@v
    w=p@v
    return (norm(u+w)**2-norm(u-w)**2+norm(u-1j*w)**2-norm(u+1j*w)**2)/4
rng=np.random.default_rng(75127)
count=0
for n in (2,3,5,7):
    for d in range(1,n):
        z=np.diag([1]*d+[-1]*(n-d))
        for k in range(8):
            mat=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
            P=mat.conj().T@mat/n+np.eye(n)
            v=rng.normal(size=n)+1j*rng.normal(size=n)
            v/=norm(v)
            q=flow(z,P)
            assert norm(q-q.conj().T)<1e-11
            assert abs(norm(q)-norm(P))<1e-11
            assert norm(flow(-z,P)+q)<1e-11
            assert norm(flow(z,q)-z@P@z)<1e-11
            assert np.linalg.eigvalsh(P-q)[0]<0 and np.linalg.eigvalsh(P+q)[0]<0
            assert abs(two_ports(z,P,v)-np.vdot(v,q@v))<1e-11
            eps=1e-5
            grad=(strain(z,P,eps)-strain(z,P,-eps))/(2*eps)
            assert norm(grad-q)<1e-8
            f=np.linalg.qr(mat)[0]
            assert norm(flow(f@z@f.conj().T,f@P@f.conj().T)-f@q@f.conj().T)<1e-10
            count+=1
print(count,"complex price cases. Both quadratures, inverse, covariance, derivative and order obstruction passed.")
z=np.diag([1.,-1.])
x=np.array([[0.,1.],[1.,0.]])
p=np.eye(2)+0.5*x
q=flow(z,p)
assert np.max(abs(q-np.array([[1.,-0.5j],[0.5j,-1.]])))==0
u=np.array([1.,1.j])/np.sqrt(2)
assert abs(np.vdot(u,q@u)-.5)<1e-12
assert abs(np.vdot(u,(z@p+p@z)@u))<1e-12
print("Minimum eigenvalue of P minus signed Q %.9f. Coherent signed read 0.5. Symmetric read 0."%np.linalg.eigvalsh(p-q)[0])

F=[np.zeros((2,2)),0.45*z,0.45*x,np.zeros((2,2))]
G=[b-a for a,b in zip(F,F[1:])]
assert norm(sum(G))==0
raw=expm(G[2])@expm(G[1])@expm(G[0])
trans=[expm(b)@expm(-a) for a,b in zip(F,F[1:])]
assert norm(trans[2]@trans[1]@trans[0]-np.eye(2))<1e-12
assert norm(raw-np.eye(2))>.1 and norm(trans[1]-trans[1].T)>.1
print("Sequential positive exponential loop defect %.8f; endpoint ratios close but fail Hermiticity."%norm(raw-np.eye(2)))
