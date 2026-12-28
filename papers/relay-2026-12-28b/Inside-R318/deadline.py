"""R318 finite momentum and time checks. No fitted physical parameters."""
from math import pi
import numpy as np
assert __debug__
eye=np.eye(3)
offset=np.vstack((eye/2,(1-eye)/2))
pauli=np.array([[[0,1],[1,0]],[[0,-1j],[1j,0]],[[1,0],[0,-1]]])
A,B,C=pauli
I=np.eye(2)
left=np.array([np.kron(m,I) for m in pauli])
right=np.array([np.kron(I,m) for m in pauli])
K=(.3*np.kron(A,A)+.53*np.kron(B,C)-.26*np.kron(C,C)
   +.41*left[2]+.34*right[1]-.17*left[0])
levels,U=np.linalg.eigh(K)
gap=levels[1:]-levels[0]
assert gap.min()>.01 and abs(np.linalg.det(U[:,0].reshape(2,2)))>.01
rng=np.random.default_rng(318)
# Spin dimer copies along axis 2. The normalized source t only depends on axis 1.
ops=np.einsum('xaj,xjbc->xabc',rng.normal(size=(2,6,3)),[left,right])
amps=np.einsum('br,xabc,c->rxa',U[:,1:].conj(),ops,U[:,0])
positions=np.array([offset,offset+eye[1]])
def wave(p):
    d=2*np.sin(p/2)
    freq=np.linalg.norm(d,axis=1)
    n=d/freq[:,None]
    J=np.cross(n[:,None,:],eye).transpose(0,2,1)
    P=eye-n[:,:,None]*n[:,None,:]
    W=np.concatenate((np.concatenate((P,J),axis=2),np.concatenate((-J,P),axis=2)),axis=1)
    assert np.max(abs(W@W-2*W))<1e-12
    return freq,W

def form(p,weight):
    v=np.einsum('pxa,rxa->pra',np.exp(-1j*(p@positions.transpose(0,2,1)).transpose(1,0,2)),amps)
    # ordered sums of independent dimer excitations with 1/2 dimer per vertex
    return .5*np.einsum('pra,prb,pr->pab',v.conj(),v,np.broadcast_to(weight,v.shape[:2]))

def shell(j):
    i=np.arange(-2*j,2*j+1,dtype=float)
    n=np.stack(np.meshgrid(i,i,i),axis=-1).reshape(-1,3)
    p=n[np.max(abs(n),axis=1)>=j]
    assert len(p)==(4*j+1)**3-(2*j-1)**3 and len(p)>=56*j**3
    return p

def check(j,L,eta):
    k=2*pi/L
    r=j*k
    assert 4*r<=eta<=1
    p=shell(j)*k
    w,W=wave(p)
    assert np.max(abs(W.mean(axis=0)-2*np.eye(6)/3))<2e-13
    h=gap**7/(gap**2+eta**2)**4
    F0=form(np.zeros((1,3)),h)[0]
    F1,F2=form(p,h),form(2*p,h)
    # Direct bound on second difference by sum of absolute coefficients
    # times maximum squared distance 2.75, h <= 1/eta <= eta^(-6).
    bound=1.5*(abs(amps).sum(axis=(1,2))**2).sum()
    assert np.max(np.abs(F1-form(-p,h)))>1.e-6
    assert np.max(abs(np.linalg.eigvalsh(F0-2*F1+F2))/
                  (p*p).sum(axis=1)[:,None]) <= bound/eta**6
    beta=.5*np.sum(w*np.einsum('pab,pba->p',W,form(p,1/(w[:,None]+gap))).real)/L**3
    trace=F0.trace().real
    est=7*r**4/(2*pi**4)*(trace/3-32*bound*r**2/eta**6)
    assert beta>=est and beta>0
    mass=np.sum(abs(amps.sum(axis=1))**2,axis=1)/gap
    outer=32*(6*pi**4*beta/(7*r**4)+96*bound*r*r/eta**6)
    assert mass[gap>=eta].sum()<=32*trace<=outer
    if L>=65536:
        assert est>0
    return beta/r**4,est/r**4,mass.sum(),mass
print("Entangled, complex dimer gaps",*[f"{u:.6f}" for u in gap])
print(" grid     shell  eta  shell loss/r^4    lower/r^4    static C")
for L,j,eta in [(64,1,1.),(256,2,.5),(65536,2,1.),(262144,3,.5)]:
    b,l,c,m=check(j,L,eta)
    print(f"{L:7} {j:6} {eta:5.2f} {b:14.8f} {l:13.6f} {c:11.7f}")
print("Large grids sampled on the stated shell only.")
for T in (.125,1.,5.,30.):
    chi=m@(1-np.cos(gap*T))
    for eta in (.125,.25,.5,1.,2.):
        assert 0<=chi<=.5*(T*eta)**2*m.sum()+2*m[gap>=eta].sum()
    # Direct first-order time readout from symmetric finite differences
    state=U[:,0]
    def response(eps):
        total=0.
        for a in range(6):
            Y=ops[:,a].sum(axis=0)
            d,u=np.linalg.eigh(K-eps*Y)
            y=u@(np.exp(-1j*d*T)*(u.conj().T@state))
            total+=.5*(y.conj()@Y@y).real
        return total
    eps=1.e-6
    fd=(response(eps)-response(-eps))/(2*eps)
    assert abs(fd-chi)<1.e-5
    print(f"Time {T:7.3f}  predicted {chi:.7f}   finite difference {fd:.7f}")
print("Shell, positivity, finite-difference and step checks passed.")
