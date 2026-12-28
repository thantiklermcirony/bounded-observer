"""Reconstruct the periodic spectrum up to translation. Integer gap example."""
import numpy as np
from numpy.linalg import norm,eigvalsh
from twist import pair
from meshes import complex_data
from resonance import matrix,apparatus,incidence_blocks,spectrum,measures,predict

def sign_copy(X,Y,n):
    _,_,B,D,_,_=complex_data('even',n)
    # Reader accepts one-step strengths in common units and orientations only.
    return B*np.sqrt(abs(X)**2),D*np.sqrt(abs(Y)**2)

def measured_phase(X,n,step):
    a=1.+0j
    for r in range(n):
        i,j=step*r,step*((r+1)%n)
        e=np.flatnonzero((X[:,i]!=0)&(X[:,j]!=0)).item()
        a*=-X[e,i]/X[e,j]
    return np.angle(a)

def exact_gap():
    n=3
    X,Y=pair(n,0.,2.)
    # Verify the rational example itself as signed incidences in half-units.
    def integer(R):
        assert np.array_equal(2*R,(2*R.real).astype(int))
        return (2*R.real).astype(int).astype(object)
    B,D=integer(X),integer(Y)
    assert np.all(B.T@D==0)
    assert np.all((B!=0).sum(1)==2) and np.all((D!=0).sum(1)==2)
    def minors(A,k):
        # Bareiss elimination. Pivots are successive leading principal minors.
        L=k*k*(A.T@A)-4*np.eye(A.shape[1],dtype=int).astype(object)
        prev=1
        seq=[]
        while len(L):
            p=L[0,0]
            seq.append(p)
            assert p
            R=p*L[1:,1:]-np.outer(L[1:,0],L[0,1:])
            assert np.all(R%prev==0)
            L=R//prev
            prev=p
        return seq
    for name,A in [('vertex',B),('face',D)]:
        s=minors(A,7)
        assert min(s)>0
        print('%s. %d positive leading minors at 1/7. Final: %d'%(name,len(s),s[-1]))
    high=minors(D,6)[-1]
    assert high<0
    print('face determinant at 1/6:',high)
    print('Certified generator gap over every boundary phase: 1/7 < gap < 1/6.')

def recover():
    rng=np.random.default_rng(336)
    for gain in [1.,2.]:
        n=4
        X,Y=pair(n,.73,gain)
        P,Q=sign_copy(X,Y,n)
        assert norm(P.T@Q)<1e-12
        gen=lambda k:np.exp(2j*np.pi*rng.random(k))
        g=gen(len(X))[:,None]
        u,v=gen(X.shape[1]),gen(Y.shape[1])
        kx,ky=[measured_phase(g*X*u,n,step) for step in (n,1)]
        assert abs(ky)<1e-12
        for theta in np.linspace(-3.,3.,13):
            A,B=pair(n,theta+.73,gain)
            L,R=pair(n,theta-kx)
            assert np.max(abs(eigvalsh(matrix(g*A*u,g*B*v))-
                              eigvalsh(matrix(L*abs(P),R*abs(Q)))))<1e-12
    print('26 entire spectra agree using measured loop phases (error < 1e-12).')
    for layout in ['even','refined','flipped']:
        for seed in range(6):
            mesh,c,m,q=apparatus(layout,4,seed)
            X,Y=incidence_blocks(mesh,c,m,q,seed)
            B,D,ef=mesh[2:5]
            P,Q=B*abs(X),D*abs(Y)
            r=[]
            for A,F in [(X,Y),(P,Q)]:
                _,_,h=spectrum(A,F)
                r.append(predict(ef,*measures(A,F,h))[0])
            assert abs(r[0]-r[1])<1e-10
    print('18 return-based ratios recovered from signed square roots of the first-step data.')

if __name__=='__main__':
    exact_gap()
    recover()
