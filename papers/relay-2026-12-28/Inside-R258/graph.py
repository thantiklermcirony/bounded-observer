"""Two connected three-loop graphs and their edge responses. NumPy only."""
import numpy as np
from itertools import product
I=np.eye(2,dtype=complex)
SIGMA=np.array([[[0,1],[1,0]],[[0,-1j],[1j,0]],[[1,0],[0,-1]]])
DS=(2,5,8)
SHIFT=sum(DS)/16
TOL=1.e-9

def star(theta,pole,delay=0,hand=1):
    """delay counts pairs of extra two-channel vertices in front of the hub."""
    dim=16+4*delay
    H=np.zeros((dim,dim),complex)
    h=H[4*delay:,4*delay:]
    h[:2,:2]=int(pole)*I
    h[:2,2:4]=I
    h[2:4,2:4]=(SHIFT+int(pole))*I
    for j,(phi,d,S) in enumerate(zip(theta,DS,SIGMA,strict=True)):
        k=4+4*j
        h[k:k+4,k:k+4]=d*np.eye(4)
        h[k:k+2,k+2:k+4]=np.exp(1j*phi)*I
        h[2:4,k:k+4]=np.sqrt((d*d-1)/32)*np.hstack((I,(-1j if pole else 1j)*S*(hand if j==1 else 1)))
    for a in range(0,4*delay,2):H[a:a+2,a+2:a+4]=I
    H+=np.triu(H,1).conj().T
    assert np.allclose(H,H.conj().T)
    return H

def M(theta):return np.einsum('j,jkl->kl',np.sin(theta)/16,SIGMA)
def G(H):return -np.linalg.inv(H)[:2,:2]
def projector(A):
    e,Q=np.linalg.eigh(A)
    return Q[:,e>0]@Q[:,e>0].conj().T

def residue():
    return 1/(2+sum((d*d+1)/(16*(d*d-1)) for d in DS))

def run():
    rng=np.random.default_rng(257)
    for _ in range(200):
        t=rng.uniform(-np.pi,np.pi,3)
        D=M(t)
        p=star(t,True);z=star(t,False)
        assert np.min(abs(np.linalg.eigvalsh(z)))>1/3
        assert np.linalg.norm(G(p)-(np.linalg.inv(D)-I))<1.e-7
        assert np.linalg.norm(G(z)-D)<TOL
        assert np.linalg.norm(projector(G(p))-projector(G(z)))<TOL
        assert np.linalg.norm(projector(G(p))-projector(D))<TOL
        for H in [p,z]:
            eig,V=np.linalg.eigh(H)
            assert np.max(abs(eig))<13
            assert np.min(np.sum(abs(V[:2,:])**2,axis=0))>1.e-11
    print('200 twists. Both Schur formulas and identical positive port projectors passed.')
    for b in product(range(2),repeat=3):
        t=np.pi*np.array(b)
        p=star(t,True);z=star(t,False)
        e,V=np.linalg.eigh(p); K=V[:,abs(e)<TOL]
        assert K.shape[1]==2 and np.linalg.norm(K[:2]@K[:2].conj().T-residue()*I)<TOL
        assert np.min(abs(np.linalg.eigvalsh(z)))>1/3 and np.linalg.norm(G(z))<TOL
    print('All eight corners. Pole dimension two and port residue %.9f. Rival gapped, port zero.'%residue())
    t=np.array([.5,.4,-.8])
    for m in [0,1,2,4,8,16]:
        p=star(t,True,m);z=star(t,False,m)
        assert np.linalg.norm(G(p)-G(star(t,True)))<1.e-8
        assert np.linalg.norm(G(z)-G(star(t,False)))<1.e-9
        x=y=np.eye(len(p),2)
        for k in range(4*m+1):
            assert np.array_equal(x[:2],y[:2])
            x=p@x;y=z@y
        assert np.array_equal(x[:2]-y[:2],I)
        print(f'{2*m:2d} extra edges. First different moment {k+1:2d}. Zero-frequency port formulas unchanged.')

if __name__=='__main__':run()
