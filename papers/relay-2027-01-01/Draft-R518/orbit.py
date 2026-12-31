"""Perturbed clock tests. The uniform bound uses the proof in Clock.md."""
import numpy as np
from math import sqrt,pi,cos,sin
if not __debug__:
    raise RuntimeError("Enable assertions.")
rng=np.random.default_rng(518)
norm=np.linalg.norm
def rotation(a):
    return np.array([[cos(a),-sin(a),0],[sin(a),cos(a),0],[0.,0.,1.]])
def close(x,y):
    assert norm(x-y)<2.e-10
I=np.eye(3)
R=rotation(2*pi/3)
p=I[:,0]
print("Reference loss, transverse gain, worst third-step trace distance")
for loss in [0.,.01,.05,.10,.25,.5,.75,1.]:
    gain=1-2*loss
    A=R@np.diag([1.,1.,gain])
    close(p+A@p+A@A@p,np.zeros(3))
    err=norm(A@A@A-I,2)/2
    close(err,(1-gain**3)/2)
    print(f"{loss:.2f} {gain:.2f} {err:.8f}")

for _ in range(600):
    angle=2*pi/3+rng.uniform(-.003,.003)
    ell=10**rng.uniform(-8,-2)
    noise=10**rng.uniform(-10,-5)
    # A mixture of a small unitary error, a global transpose and replacement.
    N=np.eye(3)
    N[2,2]=1-2*ell
    L=(1-noise)*ell
    A=(1-noise)*rotation(angle)@N
    u=rng.normal(size=3)
    b=noise*u/norm(u)
    def T(v): return A@v+b
    start=p+rng.normal(size=3)*.0003
    start=(1-noise)*start/norm(start)
    q=T(start)
    r=T(q)
    h=sqrt(norm(start+q+r)**2+sum(1-norm(v)**2 for v in (start,q,r)))
    assert h<1/64
    B=np.linalg.qr(np.column_stack([start,q]))[0]
    U,s,V=np.linalg.svd(A@B,full_matrices=False)
    ori=B@V.T
    def frame(u):
        return np.column_stack([u,np.cross(u[:,0],u[:,1])])
    F=frame(ori)
    O=frame(U)
    M=O.T@A@F
    e=2-s.sum()
    H=2*(1-norm(b)**2)-s@s
    assert H<=16*h and norm(b)**2<=1.5*h and e<=19*h
    assert (1-s.sum()+M[2,2])/4>=-L/2-1.e-12
    t=e+2*L
    D=4*t
    assert D<=.25
    assert norm(M[:2,2])<=2*sqrt(e*t)/(1-e)+1.e-11
    assert norm(M-I,2)<=D and norm(b)<=D
    R0=O@F.T
    assert norm(R0@R0@R0-I,2)<=(2*h+8*D)/.6
    # This bounds the entire ball by the operator norm and the translation.
    bound=(norm(A@A@A-I,2)+norm((I+A+A@A)@b))/2
    assert bound<=10*D+2*h<=762*h+80*L+1.e-12
print("600 noisy maps passed the whole-ball norm estimates.")

X=np.array([[0,1],[1,0]],complex)
Y=np.array([[0,-1j],[1j,0]])
Z=np.diag([1.,-1.])
i=np.eye(2)
k=np.kron
for a in rng.uniform(0,pi,25):
    c,d=cos(a),sin(a)
    K=c*k(i,X)+d*k(Z,Z)
    close(K@K,np.eye(4))
    for D,F in [(k(X,i),c*k(X,X)),(k(X,Z),np.zeros((4,4))),
                (c*k(X,Y)-d*k(Y,i),np.zeros((4,4)))]:
        close(D@D,np.eye(4))
        close((D@K+K@D)/2,F)
print("75 joint identities passed.")
