"""Synthetic tests with known matrices and a simulated entangled reference."""
import numpy as np
from numpy.linalg import norm, eigvalsh
from scipy.linalg import expm
I=np.eye(2)
X=np.array([[0.,1],[1,0]])
Y=np.array([[0.,-1j],[1j,0]])
Z=np.diag([1.,-1.])
k=np.kron
pauli=np.array([X,Y,Z])
rng=np.random.default_rng(338)
def center(H):
    return H-H.trace()*np.eye(len(H))/len(H)
def err(H):
    K=center(H)
    return norm(center(K@K))/np.sqrt(len(H))
def read(H,t,check=True):
    n=len(H)
    U=expm(-1j*t*H)
    phi=np.eye(n).ravel()/np.sqrt(n)
    def ret(Q):
        z=abs(np.vdot(phi,k(Q,np.eye(n))@phi))**2
        assert abs(z-abs(Q.trace()/n)**2)<1.e-12
        return z
    p,r=ret(U),ret(U@U)
    d=np.sqrt(r)-2*p+1
    if check:
        w=t*np.ptp(eigvalsh(H))
        assert p>.5 and w<np.pi/2 and d>=-1e-13
        s=np.sinc(w/np.pi)
        assert err(H)<=(3+2/s)*np.sqrt(2*max(0,d+1.e-13))/s/t**2
    return p,r,d
def spin(a):return np.einsum("i,ijk->jk",a,pauli)
def H0(v,m):
    return m*k(X,I)+k(Z,spin(v))
def design():
    eye=np.eye(3)
    return np.vstack([np.zeros(3),eye,-eye,eye[0]+eye[1],eye[0]+eye[2],eye[1]+eye[2]])
def row(p):
    x=np.r_[1,p]
    return np.array([x[i]*x[j]*(1+(i!=j)) for i in range(4) for j in range(i,4)])
P=design()
A=np.stack([row(p) for p in P])
assert np.linalg.matrix_rank(A)==10
for j in range(60):
    T=rng.normal(size=(3,3))*.16+np.eye(3)
    r0=rng.normal(size=3)*.25
    m=rng.uniform(.35,1.2)
    U=np.linalg.qr(rng.normal(size=(4,4))+1j*rng.normal(size=(4,4)))[0]
    tilt=rng.normal(size=4)
    def H(p):
        return U@H0(T@(p-r0),m)@U.conj().T+np.eye(4)*(tilt@np.r_[1,p])
    y=[]
    for point in P:
        t=.12
        prob,twice,defect=read(H(point),t)
        assert abs(defect)<1e-12
        y.append((np.arccos(np.sqrt(prob))/t)**2)
    G=np.zeros((4,4))
    G[np.triu_indices(4)]=np.linalg.solve(A,y)
    G=G+np.triu(G,1).T
    g=G[1:,1:]
    loc=-np.linalg.solve(g,G[1:,0])
    assert norm(g-T.T@T)<1e-9 and norm(loc-r0)<1e-9
    assert abs(G[0,0]-loc@g@loc-m*m)<1.e-9
    for point in rng.normal(size=(8,3)):
        x=np.r_[1,point]
        assert norm(center(H(point))@center(H(point))-(x@G@x)*np.eye(4))<1e-8
print('60 hidden bases, offsets and metrics. 600 settings and 480 held-out squared matrices matched.')
for n in [2,3,4,5,8]:
    for j in range(100):
        h=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
        h=h+h.conj().T
        t=rng.uniform(.1,1.56)/np.ptp(eigvalsh(h))
        p,r,d=read(h,t)
        if n==2:assert abs(d)<1.e-12
        else:assert d>0
print('500 random Hermitian trials passed the moment and centered stability inequalities.')
def bad(p):
    return H0(p,1)+p[0]*(p[0]**2-1)*k(I,Z)
for point in P:
    assert np.array_equal(bad(point),H0(point,1))
    assert abs(read(bad(point),.3)[2])<1.e-12
print('Nonlinear impostor matches all ten full matrices.')
for label,h,t in [
    ('balanced',H0([.5,0,0],1),.4),
    ('impostor at half step',bad([.5,0,0]),.4),
    ('opposite, traces differ',k(X,I)+k(Z,np.diag([2,0])),.3),
    ('alias outside width promise',np.diag([-.2,.2,-.2,.2+2*np.pi]),1.)]:
    p,r,d=read(h,t,'alias' not in label)
    print('%-28s p %.8f  r %.8f  gap %.8f  square defect %.6f'%(label,p,r,abs(d),err(h)))
    if 'alias' in label:assert abs(d)<1e-12 and err(h)>1
    elif label=='balanced':assert err(h)<1e-12
    else:assert d>.0001 and err(h)>.1
for _ in range(64):
    m=rng.uniform(.4,2.)
    A,B=[spin(rng.normal(size=3))+rng.normal()*I for j in (0,1)]
    S=(A+B)/2
    T=np.pi/m
    def cycle(t):
        H=np.block([[t*A,m*I],[m*I,t*B]])
        return expm(-1j*T*H)
    h=1e-6
    assert norm((cycle(h)-cycle(-h))/(2*h)-1j*T*k(I,S))<2e-7
    h=2e-5
    a=(1-abs(cycle(h).trace()/4)**2)/h**2/T**2
    assert abs(a-norm(center(S))**2/2)<2e-5
print('64 mixed-direction full-cycle derivatives and return-loss coefficients matched.')
