"""Second-moment tomography using synthetic calibrated mode sums."""
import numpy as np
rng=np.random.default_rng(210)
tri=np.triu_indices(4)
def wave(P,m,A,u):
    E=P@u+np.sqrt(m*m+np.sum((P@A)*P,axis=1))
    return np.column_stack([E,P])
def grams(X,w):
    F=np.column_stack([np.ones(len(w)),(X[:,:,None]*X[:,None,:])[:,tri[0],tri[1]]])
    w=w/w.sum()
    def variance(z):
        return w@((F@z)**2)
    basis=np.eye(11)
    g=np.diag([variance(z) for z in basis])
    settings=11
    for i in range(11):
        for j in range(i):
            g[i,j]=g[j,i]=(variance(basis[i]+basis[j])-g[i,i]-g[j,j])/2
            settings+=1
    assert settings==66
    assert np.max(abs(g-F.T@(w[:,None]*F)))<2e-11
    return g
def recover(G):
    l,V=np.linalg.eigh(G)
    q=V[:,0]/V[1,0]
    Q=np.zeros((4,4))
    Q[tri]=q[1:]
    Q=(Q+Q.T)/2
    u=-Q[0,1:]
    return -q[0],np.outer(u,u)-Q[1:,1:],u
def residual(G,A,u):
    q=np.empty((4,4))
    q[0,0]=1
    q[0,1:]=q[1:,0]=-u
    q[1:,1:]=np.outer(u,u)-A
    c=np.r_[0,(2*q-np.diag(np.diag(q)))[tri]]
    c[0]=-(G[0]@c)/G[0,0]
    return c@G@c,-c[0]
for i in range(120):
    P=rng.normal(size=(336,3))
    w=rng.uniform(.04,1,len(P))
    R=rng.normal(size=(3,3))
    A=np.eye(3)+R.T@R/5
    u=rng.uniform(-.2,.2,3)
    m=rng.uniform(.5,2)
    X=wave(P,m,A,u)
    G=grams(X,w)
    a,b,d=recover(G)
    assert max(abs(a-m*m),np.max(abs(b-A)),np.max(abs(u-d)))<2e-8
    assert abs(residual(G,b,d)[0])<1e-9
    H=grams(wave(P,2.2,A,u),w)
    assert abs(residual(H,b,d)[0])<1e-8
    diff=A+.2*np.eye(3)
    K=grams(wave(P,2.2,diff,u),w)
    assert abs(np.linalg.eigvalsh(K)[0])<1e-10 and residual(K,b,d)[0]>.04
    assert np.linalg.eigvalsh((G+H)/2)[0]>1e-9
    # A linear coordinate change sends k to k P0 and preserves the signature.
    P0=np.eye(3)+rng.normal(size=(3,3))*.11
    assert abs(np.linalg.det(P0))>.12
    Y=X.copy()
    Y[:,1:]=P@P0
    aa,bb,dd=recover(grams(Y,w))
    assert abs(aa-a)<2e-8 and np.max(abs(P0@bb@P0.T-A))<2e-8
    assert np.max(abs(P0@dd-u))<2e-8
print('120 synthetic systems, 66 settings per Gram matrix.')
print('Drift, anisotropy, mass and nonorthogonal coordinate changes recovered.')
print('All 120 different-speed controls pass individually and fail the shared-form test.')
print('All 120 two-mass mixtures lose the exact zero.')
# Weighted toy quadrature for identical axes at k=0, +/- ei, +/-2ei.
P=np.vstack([np.zeros((1,3)),np.eye(3),-np.eye(3),2*np.eye(3),-2*np.eye(3)])
w=np.ones(len(P))
for speed in [1.,1.01,1.1,1.2]:
    H=grams(wave(P,1.6,speed**2*np.eye(3),np.zeros(3)),w)
    r,m2=residual(H,np.eye(3),np.zeros(3))
    assert abs(r-(speed**2-1)**2*(102/13-(30/13)**2))<1e-10
    print('Second speed %.2f   best mass squared %.7f   residual %.8f'%(speed,m2,abs(r)))
