"""Three local rails. All coefficients fixed before use."""
import numpy as np
from scipy.linalg import eigh_tridiagonal

def block(W,reverse=False):
    j=np.arange(1.,W+1)
    A,B=np.sqrt((2*j-1)/(4*j)),np.sqrt((2*j+1)/(4*j))
    C,E=np.sqrt(j/(2*j-1)),np.sqrt((j-1)/(2*j-1))
    def step(f,g):
        if reverse:f,g=f[::-1],g[::-1]
        a,b=A*f+B*g,B*f-A*g
        v=C*a
        v[1:]+=E[1:]*b[:-1]
        h=b.copy()
        h[:-1]=E[1:]*a[1:]-C[1:]*b[:-1]
        if reverse:v,h=v[::-1],h[::-1]
        return v,h
    return step

def mix(h,r):
    norm=np.hypot(h,r)
    x,y=np.ones_like(norm),np.zeros_like(norm)
    np.divide(r,norm,out=x,where=norm!=0)
    np.divide(h,norm,out=y,where=norm!=0)
    return x,y

def walk(W,n):
    K=(np.eye(W)+np.eye(W,k=-1))*.5
    lam,F=eigh_tridiagonal(np.diag(K.T@K),np.diag(K.T@K,1))
    s=np.cos(np.arange(1,W+1)*np.pi/(2*W+1))
    assert np.max(np.abs(lam[::-1]-s*s))<5e-14
    f=F[:,-1]
    z=np.zeros(W)
    stages=[block(W),block(W,True)]
    for i,stage in enumerate(stages):
        U=np.stack([np.hstack(stage(v[:W],v[W:])) for v in np.eye(2*W)],axis=1)
        assert np.max(np.abs(U.T@U-np.eye(2*W)))<2e-15
        assert np.max(np.abs(U[:W,:W]-(K if not i else K.T)))<2e-15
        a,b=np.nonzero(U)
        assert max(abs(a%W-b%W))<=1
    rotations=[]
    r=z.copy()
    ref=f
    for i in range(n):
        ref,h=stages[i%2](ref,z)
        rotations.append(mix(h,r))
        r=np.hypot(h,r)
    def test(u,calibrated):
        g,r=z.copy(),z.copy()
        alt=u.copy()
        miss=[]
        for i,(x,y) in enumerate(rotations):
            alt=0.5*(alt+(np.r_[0.,alt[:-1]] if i%2==0 else np.r_[alt[1:],0.]))
            u,h=stages[i%2](u,g)
            g,r=x*h-y*r,y*h+x*r
            assert abs(u@u+g@g+r@r-1)<5e-13
            miss.append(np.linalg.norm(u-alt))
            if calibrated:
                assert np.linalg.norm(g)<2e-13 and miss[-1]<2e-13
                assert abs(u@u-s[0]**(2*(i+1)))<3e-13
        return max(miss),u@u,alt@alt
    err,p,q=test(f,True)
    e,a,b=test(np.eye(W)[W//2],False)
    assert err<2e-13 and e>1e-3
    print(f"{W:4d} {n:4d} {p:.9f} {q:.9f} {a:.9f} {b:.9f} {e:.6f}")
    return p

if __name__=='__main__':
    print('Programmed prefix errors below 2e-13. Fast terminal probabilities follow.')
    print('   W    n  programmed  fresh rails    site test fresh site   peak norm difference')
    for W,n in [(3,10),(5,12),(19,24),(65,64),(269,256)]:p=walk(W,n)
    M,r,W,n=2308,160,269,256
    common=135**2+26
    compact=common+3*W*(M-r)
    fresh=common+W*(M-r)+W*sum(M-r-i for i in range(n))
    assert fresh==139735775 and p*.998741802>.990093
    print('Three-rail modes',compact,'fresh modes',fresh,'ratio',round(fresh/compact,3))
    print('Product with inherited clock floor',f'{p*.998741802:.9f}')
    print('Site launch at flight entrance. Site probabilities sum over all fast exits.')
