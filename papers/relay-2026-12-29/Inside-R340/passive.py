"""Mean work at a joint setting, ordinary Frobenius norm."""
import numpy as np

rng=np.random.default_rng(340)

def stats(E,p,V):
    T=abs(V)**2
    gap=E[None,:]-E[:,None]
    diff=p[:,None]-p[None,:]
    m=min(diff[gap>0]/gap[gap>0])
    r2=np.linalg.norm(V*gap,'fro')**2
    W=E@(T@p-p)
    assert W+1e-12>=m*r2/2
    return W,m*r2/2,r2

cases=0
for d in (2,3,4,8,13,16):
    for j in range(75):
        E=np.sort(rng.integers(-4,5,size=d)).astype(float)
        E[0],E[-1]=-4,4
        V,_=np.linalg.qr(rng.normal(size=(d,d))+1j*rng.normal(size=(d,d)))
        p=np.exp(-E*rng.uniform(.02,.9))
        W,b,r2=stats(E,p/p.sum(),V)
        assert b>0 and r2>0
        p=5-E
        W,b,_=stats(E,p/p.sum(),V)
        assert abs(W-b)<1e-12
        W,b,_=stats(E,np.ones(d)/d,V)
        assert abs(W)<1e-12 and b==0
        cases+=1
print("%d unitaries at six dimensions, each with Gibbs, affine and flat inputs."%cases)
print("All passivity bounds hold. Affine equality and flat-state cancellation within 1e-12.")
S=np.eye(4)[[0,2,1,3]]
for a,b in [(1.,1.),(1.,2.)]:
    A=np.diag([a,a,-a,-a])
    E=np.diag(A)+np.array([b,-b,b,-b])
    p=np.exp(-E/2)
    W,L,r=stats(E,p/p.sum(),S)
    flat=stats(E,np.ones(4)/4,S)[0]
    assert (W<1e-12)==(a==b) and abs(r-8*(a-b)**2)<1e-12
    assert np.linalg.norm(A@S-S@A)>0 and flat==0
    print("Swap a=%.1f b=%.1f  Gibbs work %.7f >= %.7f  flat work %.1f  norm squared %.1f"%(a,b,W,L,flat,r))
