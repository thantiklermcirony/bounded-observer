"""Two doublets, two fixed spectator occupations. No body or trajectory evolution.
M_ij is the coefficient of A_i B_j. a and b correspond to AA and BB.
"""
import numpy as np
from math import sqrt
from itertools import combinations,product
dag=lambda x:x.conj().T
ket=lambda x:np.outer(x,x.conj())
I=np.eye(2,dtype=complex)
X=np.array([[0,1],[1,0]],complex)
Y=np.array([[0,-1j],[1j,0]],complex)
Z=np.diag([1.,-1.])
sy=np.kron(Y,Y)
def close(a,b,eps=3e-10):
    assert np.linalg.norm(a-b)<eps,(a,b)
def pt(R):
    return R.reshape(2,2,2,2).transpose(2,1,0,3).reshape(4,4)
def neg(R):
    return max(0.,-np.linalg.eigvalsh(pt(R))[0])
def half_concurrence(V):
    # R=V V*. Singular values of the symmetric spin-flip form in any ensemble.
    d=np.linalg.svd(V.T@sy@V,compute_uv=False)
    return max(0.,d[0]-.5*d.sum())
def ch(rng,*size):
    return rng.normal(size=size)+1j*rng.normal(size=size)
def minors(U):
    return np.array([np.linalg.det(U[[i,j],:]) for i,j in combinations(range(4),2)])
def order(V):
    return np.linalg.eigh(pt(V@dag(V)))
def example():
    # Bell cross block with adjustable AA and BB probability. All units normalized.
    z=np.array([1,0,0,1],complex)/sqrt(2)
    for u in (.001,.01,.1,.5,1,2,10,100):
        v=1/(2*u)
        row=np.array([u,*z,v])
        U=np.array([[1,0],[0,u],[-z[2]/u,z[0]],[-z[3]/u,z[1]]])
        close(minors(U),row)
        close(neg(ket(z)),u*v)
    # Rank <=2 alone is insufficient. This support has four nonzero probabilities.
    plus=np.ones(4)/2
    P=.5*(ket(plus)+ket(np.array([1,1,-1,-1])/2))
    close(np.diag(P),np.full(4,.25))
    assert np.linalg.matrix_rank(P)==2
    close(neg(P),0)
    H=ket(z)
    close(neg(H),.5)
    print("Eight boundary-saturating Slaters and a rank-two separable control passed.")

def mixed():
    rng=np.random.default_rng(28001)
    total=0
    for r in (1,2,4,8):
        for _ in range(100):
            # Test a general four-particle Slater projected onto the occupied
            # spectator doublet, rather than assuming the remaining minor law.
            cols=[]
            for j in range(r):
                U=np.linalg.qr(ch(rng,6,4))[0]
                w=np.array([np.linalg.det(U[[i,k,4,5]]) for i,k in combinations(range(4),2)])
                close(w[0]*w[5],w[1]*w[4]-w[2]*w[3])
                cols.append(w)
            V=np.column_stack(cols)
            V/=np.linalg.norm(V)
            R=V[1:5]@dag(V[1:5])
            a,b=[np.linalg.norm(V[t])**2 for t in (0,5)]
            cc=half_concurrence(V[1:5])
            assert neg(R)<=cc+2.e-10 and cc<=sqrt(a*b)+2.e-10
            total+=1
    print(total,"random mixtures of projected six-mode Slater determinants obey both bounds.")

def corners():
    # A 4 by 2 corner of a complex Haar isometry. The full output space is
    # dimension 2464. A Bartlett factor represents all remaining rows.
    rng=np.random.default_rng(28002)
    D=2464
    n=10000
    W=ch(rng,n,4,2)/sqrt(2)
    L=np.zeros((n,2,2),complex)
    L[:,0,0]=np.sqrt(rng.gamma(D-4,1,n))
    L[:,1,0]=ch(rng,n)/sqrt(2)
    L[:,1,1]=np.sqrt(rng.gamma(D-5,1,n))
    adj=lambda a:a.swapaxes(-1,-2).conj()
    S=adj(W)@W+L@adj(L)
    V=W@np.linalg.inv(adj(np.linalg.cholesky(S)))/sqrt(2)
    R=V@adj(V)
    p=R.trace(axis1=1,axis2=2).real
    R/=p[:,None,None]
    low=np.linalg.eigvalsh(R.reshape(n,2,2,2,2).transpose(0,3,2,1,4).reshape(n,4,4))[:,0]
    assert abs(p.mean()-4/D)<6*p.std()/sqrt(n)
    assert np.all(low<0)
    print('Haar corners',n,'negative partial transposes',int(np.sum(low<0)))
    print('Mean event probability %.8f, exact mean %.8f'%(p.mean(),4/D))
    print('Conditional negativity quantiles 5%, 50%, 95%',np.round(np.quantile(-low,[.05,.5,.95]),6))
    print('Mean state negativity',round(neg(R.mean(axis=0)),6))
    assert neg(R.mean(axis=0))==0

if __name__=='__main__':
    example()
    mixed()
    corners()
