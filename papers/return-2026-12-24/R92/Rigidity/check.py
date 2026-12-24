"""R92 cone and clock tests. Standard Python 3.10+ and NumPy."""
from itertools import combinations_with_replacement, product
from math import gcd, exp
import numpy as np


def close(a,b,tol=2e-10):
    assert np.max(np.abs(a-b))<tol


def rank(rows):
    """Exact elimination on a small integer test matrix."""
    pivots={}
    for row in rows:
        while any(row):
            k=next(i for i,x in enumerate(row) if x)
            if k not in pivots:
                pivots[k]=row
                break
            p=pivots[k]
            row=[p[k]*x-row[k]*y for x,y in zip(row,p)]
            g=gcd(*row)
            if g:
                row=[x//g for x in row]
    return len(pivots)


g=np.diag([-1.,1.,1.,1.])
directions=[(1,*(sign*int(i==j) for i in range(3)))
            for sign in (1,-1) for j in range(3)]
directions += [(5,3,4,0),(5,3,0,4),(5,0,3,4)]
indices=range(4)
pairs=list(combinations_with_replacement(indices,2))
elastic=list(combinations_with_replacement(range(10),2))


def ray_ranks():
    rows=[]
    acoustic=[]
    for v in directions:
        assert -v[0]**2+sum(c*c for c in v[1:])==0
        rows.append([v[a]*v[b] for a,b in pairs])
        for a,c in pairs:
            entry=[0]*55
            for b,d in product(indices,repeat=2):
                p=pairs.index(tuple(sorted((a,b))))
                q=pairs.index(tuple(sorted((c,d))))
                entry[elastic.index(tuple(sorted((p,q))))]+=v[b]*v[d]
            acoustic.append(entry)
    assert rank(rows)==9
    assert [rank(acoustic[:10*j]) for j in (8,9)]==[52,54]
    print("PASS nine null-dyad rank 9, eight/nine-ray constraints on 55 entries have exact ranks 52/54")


def polarizations():
    # Array conventions C[ab,cd] and D[ac,bd].
    rng=np.random.default_rng(92)
    for _ in range(32):
        C=rng.normal(size=(4,4,4,4))
        C=(C+C.swapaxes(0,1))/2
        C=(C+C.swapaxes(2,3))/2
        C=(C+C.transpose(2,3,0,1))/2
        D=(C.transpose(0,2,1,3)+C.transpose(0,2,3,1))/2
        close(D,D.transpose(2,3,0,1))
        close(C,D.transpose(0,2,1,3)+D.transpose(0,2,3,1)-D)
    u=np.zeros((4,4))
    u[2,3]=u[3,2]=1.
    H=2*(np.einsum('ab,cd->abcd',u,u)-np.einsum('ac,bd->abcd',u,u)
         -np.einsum('ad,bc->abcd',u,u))
    for i,v in enumerate(directions):
        test=4*np.einsum('abcd,b,d->ac',H,v,v)
        close(test,-8*(v@u@v)*u)
        assert (np.linalg.norm(test)==0)==(i<8)
    print("PASS Hessian index inversion and explicit Lorentz-scalar counterterm missed by eight rays")


def volume():
    rng=np.random.default_rng(918)
    for _ in range(32):
        X=np.eye(4)+.12*rng.normal(size=(4,4))
        B=X@g@X.T
        V=np.sqrt(-np.linalg.det(B))
        K=np.linalg.inv(B)
        close(V,abs(np.linalg.det(X)))
        Y=V*K/2
        close(B,2*np.sqrt(-np.linalg.det(Y))*np.linalg.inv(Y))
        H=V/4*(np.einsum('ab,cd->abcd',K,K)-np.einsum('ac,bd->abcd',K,K)
               -np.einsum('ad,bc->abcd',K,K))
        for xi in [*directions,rng.normal(size=4)]:
            v=X@g@xi
            close(v@K@v,xi@g@xi)
            P=2*(xi@g@xi)*Y+4*np.einsum('abcd,b,d->ac',H,v,v)
            close(P,np.zeros((4,4)))
            # A rank-one line through the gradient has affine determinant.
            A=np.outer(rng.normal(size=4),xi)
            close(np.linalg.det(X+A)+np.linalg.det(X-A),2*np.linalg.det(X))
    print("PASS 32 full-rank gradients, volume dual inverse, 320 null and off-cone symbol checks")


def lock():
    # Direct contraction of the connection difference at a product-normal point.
    rng=np.random.default_rng(920)
    for i in range(32):
        w=rng.normal(size=4)
        e=np.exp(-2*rng.uniform(-1,1))
        D=np.zeros((4,4,4))
        for a,mu,nu in product(indices,repeat=3):
            D[a,mu,nu]=-int(a==mu)*w[nu]-int(a==nu)*w[mu]+g[mu,nu]*(g@w)[a]
        close(np.einsum('mn,amn->a',e*g,D),2*e*g@w)
    R=np.diag([3.,1.,1.,1.])
    lam=.001
    r=1.01
    for a,b in ((1.,1.),(2/9,2/3)):
        h=np.diag([a,b,b,b])
        for scale in (.25,.8,1.,2.):
            X=scale*np.eye(4)
            close(np.trace(R@X@g@X.T),0.)
        X=np.diag([r,1.,1.,1.])
        J=np.trace(R@X@g@X.T)
        H=h-6*lam*J**2*R
        assert np.min(np.linalg.eigvalsh(H))>0
        def symbol(c):
            xi=np.array([-c,1.,0.,0.])
            v=R@X@g@xi
            return -(xi@g@xi)*H+24*lam*J*np.outer(v,v)
        c2=(1-24*lam*J/H[1,1])/(1+216*lam*J*r**2/H[0,0])
        assert c2>1
        assert np.linalg.matrix_rank(symbol(1.),tol=1e-10)==1
        assert np.linalg.matrix_rank(symbol(np.sqrt(c2)),tol=1e-10)==3
        print(f"PASS locked cubic invisible, off-lock a/b={a/b:.6f}, fourth speed {np.sqrt(c2):.9f}")
        # Local potential branch. Equations in the note use Ric = k h + (Lambda + k V)g.
        Hc=.35
        k=2*(1+Hc**2)/(a+b)
        for alpha in (-.4,0.,.7):
            r0=exp(Hc*alpha)
            V=a/r0**2
            Vprime=-2*Hc*V
            close(-2*a*Hc/r0**2,Vprime)
            close(k*a-k*V*r0**2,0.)
            close(k*b+k*V*r0**2,2+2*Hc**2)
    print("PASS conformal tension and local expanding potential example for both R91 ratios")


if __name__=="__main__":
    ray_ranks()
    polarizations()
    volume()
    lock()
