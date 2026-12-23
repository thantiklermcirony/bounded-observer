"""History probabilities from propagated states and exact finite-moment lower examples."""
from probe import np,X,Z,g,T,ev,G,gates,close,pi
from itertools import product
from fractions import Fraction as F
from math import comb
def weights(d,par):
    a={F(j,d):F(comb(d-1,j),2**(d-2)) for j in range(par,d,2)}
    if d%2:
        a[F(0)]=a.get(0,F(0))+1
        a={x:p/2 for x,p in a.items()}
    return list(a.items())
def build(d,w):
    S=np.eye(d)
    L=np.eye(d)
    rho=np.zeros((d,d))
    k=0
    for v,p in w:
        if v:
            S[k:k+2,k:k+2]=Z
            L[k:k+2,k:k+2]=np.sqrt(1-float(v))*Z+np.sqrt(float(v))*X.real
            rho[k:k+2,k:k+2]=float(p)*np.eye(2)/2
            k+=2
        else:zero=p
    if k<d:rho[k:,k:]=float(zero)*np.eye(d-k)/(d-k)
    assert np.linalg.eigvalsh(rho).min()>0
    close(np.trace(rho),1)
    return S,L,rho
def exact(w,n,k):
    return sum(p*v**k*(1-v)**(n-k) for v,p in w)
def run():
    print("d   last matched length   first length that separates   all-minus probability gap")
    total=0
    for d in range(2,15):
        u,v=[weights(d,p) for p in [0,1]]
        for n in range(d-1):
            for k in range(n+1):
                assert exact(u,n,k)==exact(v,n,k)
        gap=abs(exact(u,d-1,d-1)-exact(v,d-1,d-1))
        assert gap>0
        print("%2d          %2d                     %2d                  %s"%(d,d-2,d-1,str(gap)))
        for w in (u,v):
            S,L,rho=build(d,w)
            K=gates(ev(G(S,L),T))[::3]
            for n in range(1,min(7,d)):
                for s in product(range(2),repeat=n):
                    a=rho
                    for j in s:a=K[j]@a@K[j].conj().T
                    close(np.trace(a),float(exact(w,n,sum(s))))
                    total+=1
    print(total,"ordered strings tested against propagated states with no hidden reset.")
    # For a tracial memory choose two monic polynomials with positive,
    # simple roots in (0,1) and all but their constant coefficients equal.
    for d in range(2,17):
        r=d//2
        # T_r(2x-1)=c. Use distinct angle branches for each c.
        def levels(c):
            y=np.cos((np.arccos(c)+2*pi*np.arange(r))/r)
            assert len(np.unique(np.round(y,10)))==r
            return (1+y)/2
        u,v=levels(.75),levels(-.75)
        for j in range(r):close(np.sum(u**j),np.sum(v**j))
        assert abs(np.sum(u**r)-np.sum(v**r))>1e-8
    print("Tracial lower examples checked in dimensions 2 to 16.")
    for r in (0.,.1,.5,.9,1.):
        # lambda=0 with probability 1-r and 1 with probability r
        print("r %.1f  two yes retained %.3f  replaced %.3f"%(r,r,r*r))
if __name__=="__main__":
    if not __debug__:raise RuntimeError("Enable assertions")
    run()
