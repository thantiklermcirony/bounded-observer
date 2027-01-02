"""Check the scale response without fitting the stiffness. NumPy and SciPy."""
import numpy as np
from conformal import triangulate


def network(X,M,edges,dual):
    n,d=X.shape
    m=len(edges)
    D=np.zeros((m,n))
    P=np.zeros((m,d))
    w=np.empty(m)
    for e,(left,right) in enumerate(edges):
        i=left[0]
        j,*shift=right
        D[e,i]-=1
        D[e,j]+=1
        P[e]=X[j]-X[i]+np.asarray(shift)@M
        w[e]=dual[left,right]/np.linalg.norm(P[e])
    np.testing.assert_allclose(D.T@(w[:,None]*P),0,atol=1.e-10)
    V=abs(np.linalg.det(M))
    np.testing.assert_allclose(P.T@(w[:,None]*P),V*np.eye(d),atol=1.e-10)
    return D,P,w


def check(X,M,info,rng):
    n,d=X.shape
    V=abs(np.linalg.det(M))
    c={3:2,4:6}[d]
    edges,dual,K,idx,_=info
    D,P,w=network(X,M,edges,dual)
    L=D.T@(w[:,None]*D)
    H=np.zeros((len(edges),len(edges)))
    np.add.at(H,(idx[:,:,None],idx[:,None,:]),K)
    C=np.zeros_like(D)
    for e,(left,right) in enumerate(edges):
        for end in (left,right):
            C[e,end[0]]+=P[e]@P[e]
    # Compare inverse of the scale restriction of the assembled angle Hessian
    # with two independent eliminations on the dual network.
    Omega=np.linalg.pinv(C.T@H@C,hermitian=True,rcond=1.e-9)
    Lr=L[:3,:3]-L[:3,3:]@np.linalg.solve(L[3:,3:],L[3:,:3])
    reduced=np.linalg.pinv(c*Lr,hermitian=True,rcond=1.e-9)
    for j in (1,2):
        b=np.eye(n)[0]-np.eye(n)[j]
        full=b@Omega@b
        short=b[:3]@reduced@b[:3]
        pinned=b[:-1]@np.linalg.solve(c*L[:-1,:-1],b[:-1])
        assert full>0
        np.testing.assert_allclose([short,pinned],full,rtol=1.e-8)
    # Use physical plane waves with vertex offsets included.
    worst=0.
    deviations=[]
    for _ in range(5):
        u=rng.normal(size=d)
        u/=np.linalg.norm(u)
        coord=P@u
        m=np.zeros(n)
        for e,ends in enumerate(edges):
            for end in ends:
                m[end[0]]+=w[e]*coord[e]**2/2
        r=m-V/n
        np.testing.assert_allclose(r.sum(),0,atol=1.e-10)
        quartic=(np.sum(w*coord**4)/12+r@np.linalg.pinv(L,hermitian=True)@r)/V
        assert quartic>0
        deviations.append(quartic)
        for t in (0.12,0.06,0.02,0.01):
            F=D.astype(complex)
            for e,(_,right) in enumerate(edges):
                F[e,right[0]]+=np.expm1(1j*t*(P[e]@u))
            val=np.linalg.eigvalsh(c*F.conj().T@(w[:,None]*F))[0]
            err=1.-val/(t*t*c*V/n)
            assert err>0
            if t>0.04:
                residual=abs(err/(t*t*quartic)-1.)
                if t>0.1:oldq=residual
                else:assert residual<0.3*oldq+2.e-6 and residual<.002
                continue
            if t>0.015:old=err
            else:
                assert err<0.3*old+1.e-9,(err,old)
                worst=max(worst,err)
    assert worst<2.e-5
    print("relative quartic range %.6f to %.6f"%(min(deviations),max(deviations)))
    print("d",d,"N",n,"E",len(edges),"response 0 to 2 %.6f"%full,
          "stiffness %.6f"%(c*V/n),"five directions below 2e-5 at t=0.01")


if __name__=="__main__":
    rng=np.random.default_rng(15722027)
    for d,n in [(3,8),(3,15),(4,8),(4,13)]:
        M=np.diag(np.linspace(.8,1.3,d))
        M[-1,0]=.38
        X=rng.random((n,d))@M
        check(X,M,triangulate(X,M),rng)
    print("Local balance, exact moment, retained differences and small-wave tests passed")
