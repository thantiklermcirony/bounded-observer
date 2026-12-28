"""Two joint laws with identical single-face increments. No sampling needed."""
import numpy as np
from numpy.linalg import eigh,norm
from resonance import apparatus,incidence_blocks,matrix

def run(kind,n):
    mesh,c,m,q=apparatus(kind,n,0)
    P,D,B,F,ef,t=mesh
    X,Y=incidence_blocks(mesh,c,m,q,None)
    w,U=eigh(matrix(X,Y))
    # Unit covariance on the two independent stationary edge coordinates.
    V=U[len(B):,abs(w)<1e-9]/np.sqrt(c)[:,None]
    C=V@V.T
    z,R=eigh(C)
    Z=R[:,-2:]*np.sqrt(z[-2:])
    assert norm(F.T@Z)+norm(B.T@(c[:,None]*Z))<1e-10
    length=np.sqrt(np.diag(C))
    radii=np.linalg.lstsq(abs(B),length,rcond=None)[0]
    assert min(radii)>0 and norm(abs(B)@radii-length)<1e-10
    i,j=P[1:3]
    K=2*np.diag(radii**2)
    K[i,j]=K[j,i]=(radii[i]-radii[j])**2/2
    assert np.linalg.eigvalsh(K)[0]>0
    alt=B@K@B.T
    for edges in ef:
        block=np.ix_(edges,edges)
        assert norm((C-alt)[block])<1e-10
        s=edges[:2]
        extend=Z@np.linalg.inv(Z[s])
        assert norm(extend@alt[np.ix_(s,s)]@extend.T-C)<1e-10
    T=D[-1].T
    A=B.T*c
    assert norm(T@B)<1e-12
    assert norm(T@alt@T.T)<1e-11 and np.linalg.eigvalsh(T@C@T.T)[0]>1e-6
    assert norm(A@C@A.T)<1e-11 and min(np.diag(A@alt@A.T))>1e-6
    print(kind,'vertices',len(m),'matched individual face laws',len(t))
    print('  first cut variance. Stationary %.8f. Scores zero.'%(T@C@T.T)[0,0])
    print('  vertex 0 imbalance variance. Stationary zero. Scores %.8f.'%(A@alt@A.T)[0,0])
    print('  every face reconstruction and all vertex tests passed.')

def optimal(n):
    mesh,c,_,_=apparatus("even",n,0)
    B=mesh[2]
    a,b=np.indices((n,n)).reshape(2,-1)
    k=np.column_stack((a,b,a-b))*2*np.pi/n
    L=np.column_stack((np.sin(k),np.cos(k)))/(np.sqrt(12)*n*np.sin(np.pi/n))
    lam=8*np.sin(np.pi/n)**2
    assert abs(np.linalg.eigvalsh(B.T@B)[1]-lam)<1e-11
    assert norm((B@L)**2@np.ones(6)-2/(3*n*n))<1e-11
    assert norm(B.T@(B@L)-lam*L)<1e-11
    var=((B.T@(B@L))**2).sum(axis=1)
    assert max(abs(var-2*lam/(n*n)))<1e-11
    print('side %2d. Best worst vertex mean squared imbalance %.9f.'%(n,var[0]))

if __name__=='__main__':
    run('even',5)
    run('flipped',5)
    for n in (3,4,5,8,12,16):optimal(n)
