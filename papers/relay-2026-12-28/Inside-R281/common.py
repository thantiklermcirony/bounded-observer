"""One fixed Gaussian success instrument for k<=3, before a sharp energy filter.
The common attenuation is explicit. Reproduction of the measured subchannels
is up to that one constant, not a promise about every discarded output.
"""
from steer import *

# Even four-mode basis [vac, AA, A0B0, A0B1, A1B0, A1B1, BB, full].
J=np.fliplr(np.diag([1,-1,1,-1,-1,1,-1,1])).astype(complex)
def gauss_columns(F):
    close(F.T@J@F,0.)

def coordinates(L,T):
    # y=Lx, order AA, vac1, vac2. Extend the map on im L.
    assert L.shape[0]==3 and np.linalg.matrix_rank(L)==L.shape[1]
    B=T@np.linalg.pinv(L)
    close(B@L,T)
    P=B.T@H@B
    # det M = y0 v - w z.
    v=np.r_[P[0,0],2*P[0,1:]]
    a,b,c=P[1,1],P[1,2],P[2,2]
    if abs(a)>=abs(c) and abs(a)>1e-11:
        h=np.sqrt(b*b-a*c+0j)
        w=np.array([0,a,b+h])
        z=-np.array([0,1,(b-h)/a])
    elif abs(c)>1e-11:
        h=np.sqrt(b*b-a*c+0j)
        w=np.array([0,b+h,c])
        z=-np.array([0,(b-h)/c,1])
    else:
        w=np.array([0,1,0],complex)
        z=-np.array([0,0,2*b])
    t=np.linalg.norm(w)
    w=w/t
    z=z*t
    r=np.array([0,-w[2].conjugate(),w[1].conjugate()])
    close(np.outer(w.conj(),w)+np.outer(r.conj(),r),np.diag([0,1,1]))
    F=np.vstack([w@L,L[0],T,v@L,z@L])
    G=np.zeros_like(F);G[0]=r@L
    gauss_columns(F);gauss_columns(G)
    return F,G

def automorphism(F):
    # Demonstrate that an orthonormal isotropic k-frame comes from one
    # real special orthogonal transformation in an antiunitary-real basis.
    B,s,V=np.linalg.svd(F,full_matrices=False)
    keep=s>1.e-13
    if not keep.any():
        close(F,0.)
        return
    B,s,V=B[:,keep],s[keep],V[keep,:]
    gauss_columns(B)
    def real_frame(Y):
        W=(np.eye(8)+J)/2+1j*(np.eye(8)-J)/2
        close(W.T@J@W,np.eye(8))
        Z=adj(W)@Y
        A=np.column_stack([Z.real,Z.imag])*sqrt(2)
        close(A.T@A,np.eye(A.shape[1]))
        U,S,Vh=np.linalg.svd(A,full_matrices=True)
        O=np.column_stack([A,U[:,len(S):]])
        if np.linalg.det(O)<0:O[:,-1]*=-1
        close(np.linalg.det(O),1.)
        close(O.T@O,np.eye(8))
        return W,O
    W,R=real_frame(B)
    # One occupied ancillary orbital and one of k available rails.
    src=np.eye(8)[:,1:1+len(s)]
    W,P=real_frame(src)
    U=W@R@P.T@adj(W)
    close(U@src,B)
    close(U.T@J@U,J)
    close(U@src@np.diag(s)@V,F)

def reproduce(L,T):
    F,G=coordinates(L,T)
    # Randomly pick one contraction. Its singular values must be <= 1.
    q=np.linalg.norm(F,2)**2+np.linalg.norm(G,2)**2
    eta=min(1.,1/q)
    for B in [F,G]:
        p=eta*np.linalg.norm(B,2)**2
        if p>1e-16:assert np.linalg.norm(B*sqrt(eta/p),2)<=1+1e-10
    close(eta*sum(np.linalg.norm(B,2)**2 for B in (F,G)),min(q,1))
    automorphism(F)
    automorphism(G)
    # Compare all matrix units, including complex cross terms between inputs.
    for i,j in product(range(T.shape[1]),repeat=2):
        X=sum(np.outer(B[:,i],B[:,j].conj()) for B in (F,G))
        close(X[0,0],L[1:,j].conj()@L[1:,i])
        close(X[1,1],L[0,j].conj()*L[0,i])
        close(X[2:6,2:6],np.outer(T[:,i],T[:,j].conj()))
    return eta

def main():
    assert reproduce(np.eye(3),np.zeros((4,3)))>0
    assert reproduce(np.eye(1,3).T,np.zeros((4,1)))>0
    # Full-rank input chart where the only dark direction is a product,
    # but a common coherent Gaussian instrument is impossible.
    L=np.eye(3,4)/2
    T=np.array([[0,1,0,0],[1,0,1,0],[-1,0,1,0],[0,0,0,1]])/2
    close(adj(L)@L+adj(T)@T,np.diag([.75,.5,.75,.25]))
    close(det(T@null(L)[:,0]),0)
    B=T[:,1:].T@H@T[:,1:]
    close(np.linalg.det(B),1/256.)
    print('Zero AB determinants on the dark line. Rank-three restricted quadratic still obstructs every common instrument.')
    rng=np.random.default_rng(28102)
    for k in (1,2,3):
        rates=[]
        for _ in range(150):
            L,T=corner(rng,k)
            rates.append(reproduce(L,T))
        print("k",k,"150 exact-channel numerical tests. Minimum common multiplier %.8f, unit multiplier %d."%(min(rates),sum(x==1 for x in rates)))
    # Counterexample if L and T are both known but parameters are not generic.
    # At k=3, L rank 2 can miss a signal direction.
    L=np.diag([.5,.5,0.])
    T=np.zeros((4,3))
    T[[0,3],2]=.25
    x=null(L)[:,0]
    assert abs(det(T@x))>.06
    print("Three controls can already exclude selection if a lower row is missing.")
if __name__=='__main__':main()
