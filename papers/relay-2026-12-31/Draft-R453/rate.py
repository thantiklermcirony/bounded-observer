"""R453. Solve arbitrary qubit examples by a Bloch-ball quadratic program.
The rate is checked against an independent spectral upper bound.
"""
import os
for key in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS'):
    os.environ[key]='1'
import numpy as np

I=np.eye(2,dtype=complex)
P=np.array([[[0,1],[1,0]],[[0,-1j],[1j,0]],[[1,0],[0,-1]]])
def dag(A):
    return A.conj().T

def rate(F):
    # tr(rho S) - sum |tr(rho F)|^2 = a + 2 b.r - r^T G r
    S=sum(dag(x)@x for x in F)
    h=np.trace(F,axis1=1,axis2=2)/2
    M=np.einsum('rij,kji->rk',F,P)/2
    b=(np.einsum('ij,kji->k',S,P)/4-h.conj()@M).real
    G=(dag(M)@M).real
    r=np.linalg.pinv(G,rcond=1e-11)@b
    if np.linalg.norm(r)>1 or np.linalg.norm(G@r-b)>1e-10:
        left,right=0.,1+np.linalg.norm(b)
        for _ in range(90):
            t=(left+right)/2
            r=np.linalg.solve(G+t*np.eye(3),b)
            if np.linalg.norm(r)>1:
                left=t
            else:
                right=t
        r=np.linalg.solve(G+right*np.eye(3),b)
    rho=(I+np.einsum('k,kij->ij',r,P))/2
    c=np.einsum('ij,kji->k',rho,F)
    ans=np.trace(rho@S).real-np.linalg.norm(c)**2
    J=F-c[:,None,None]*I
    L=sum(dag(x)@x for x in J)
    H0=.5j*sum(z.conjugate()*x-z*dag(x) for x,z in zip(J,c))
    assert np.linalg.norm(r)<=1+1e-10
    assert np.linalg.norm(L@rho-ans*rho)<1e-8
    assert abs(ans-np.linalg.eigvalsh(L)[-1])<1e-8
    return ans,rho,J,H0

def generator(H,F,x):
    return -1j*(H@x-x@H)+sum(a@x@dag(a)-.5*(dag(a)@a@x+x@dag(a)@a) for a in F)

if __name__=='__main__':
    rng=np.random.default_rng(453)
    for name,F in [('decay',np.array([[[0.,1.],[0.,0.]]])),('dephase',P[2:]),
                   ('isotropic',P/np.sqrt(3)),('drift only',I[None,:,:])]:
        R,rho,J,H=rate(F)
        assert abs(R-(0 if name=='drift only' else 1))<1e-10
        print(name,f"R={R:.6f} purity at a maximizer={np.trace(rho@rho).real:.6f}")
    def draw(n):
        return rng.normal(size=n)+1j*rng.normal(size=n)
    for k in range(1,6):
        for rep in range(50):
            F=draw((k,2,2))/np.sqrt(2*k)
            R,rho,J,H=rate(F)
            for x in [I,*P]:
                assert np.linalg.norm(generator(0*I,F,x)-generator(H,J,x))<1e-8
            # Arbitrary shifts plus isometric mixing with one more label.
            V=np.linalg.qr(draw((k+1,k)),mode="reduced")[0]
            G=np.einsum('rk,kij->rij',V,F)+draw((k+1,1,1))*I
            S=rate(G)[0]
            assert abs(S-R)<1e-8
            e,U=np.linalg.eigh(rho)
            u=(U@np.diag(np.sqrt(np.maximum(e,0)))@dag(U)).ravel()
            assert abs(np.vdot(u,u)-1)<1e-9
            state=np.outer(u,u.conj())
            deriv=generator(np.kron(H,I),[np.kron(x,I) for x in J],state)
            assert abs(np.vdot(u,deriv@u)+R)<1e-8
            assert max(abs(np.vdot(u,np.kron(x,I)@u)) for x in J)<1e-8
    print("250 random lists. Shift invariance, label mixing, top eigenvalue,")
    print("1000 generator basis tests and 250 purification slopes passed.")
