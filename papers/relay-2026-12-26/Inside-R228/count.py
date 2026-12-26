"""R228. Infer the amount of recording matter from archived wave phases."""
import numpy as np
from scipy.interpolate import make_interp_spline
import coupled as cp

def acquire(sol,N,noise=0.):
    # Complete windows, then pass only the readings to the inverse.
    t=np.arange(N//8-1,5*N//8+2)/N
    origin=np.array([.1,.22,-.27])
    raw=cp.write(sol,t,1/N,origin)
    offsets=np.array([[1,0,0],[0,1,0],[0,0,1],[1,1,0],[1,0,1],[0,1,1]])
    positions=[origin+.4*sign*off for off in offsets for sign in (1,-1)]
    grid=np.vstack([raw[1]]+[cp.write(sol,t[1:2],1/N,pos)[0] for pos in positions])
    if noise:
        grid+=noise*np.cos(1.6*np.arange(13)[:,None]+1.25*np.arange(13)[None,:])
        raw+=noise*np.sin(np.arange(len(t))[:,None]*2.23+np.arange(13)[None,:]*.87)
        grid[0]=raw[1]
    return raw,grid,1/N

def projection(mat):
    return mat.sum(axis=(1,2))/3, (mat[:,0,0]+mat[:,1,1]-mat[:,1,0]-mat[:,0,1])/2

def extract(raw,grid,step):
    modes=cp.infer_modes(grid)
    ell,h,q=cp.reconstruct(raw,step,modes)
    powers=cp.read(raw,step)[1:-1]**2
    S=np.zeros_like(h)
    S[:,range(3),range(3)]=powers[:,1:]@modes[:,:3]
    for j,(a,b) in enumerate([(0,1),(0,2),(1,2)]):
        S[:,a,b]=S[:,b,a]=(powers[:,1:]@modes[:,3+j])/2
    for mat in (h,S):
        if max(np.max(abs(mat-np.roll(mat,(k,k),axis=(1,2)))) for k in [1,2])>=.01:
            raise ValueError("permutation symmetry lost")
    V=np.sqrt(np.linalg.det(h))
    jac=ell/V
    t=np.arange(len(jac))*step
    eta=make_interp_spline(t,jac,k=7).antiderivative()(t)
    hp,hm=projection(h)
    sp,sm=projection(S)
    D=.5*np.log(hp/hm)
    Y=V**2/ell*(sp/hp-sm/hm)
    a=ell**(-.5)
    z=eta/eta[-1]
    def chord(u):return u-u[0]-(u[-1]-u[0])*z
    def integral(v):
        return make_interp_spline(t,v*jac,k=7).integrate(t[0],t[-1])
    obs=[]
    for j in range(4):
        p=np.polynomial.Polynomial([0,1])
        w=p**(3+j)*(1-p)**3
        u=w(z)
        v=w.deriv(2)(z)/eta[-1]**2
        obs.append([integral(V**2*a*u),integral(V*a*u),-integral(chord(a)*v),
                    integral(chord(D)*v),integral(Y*u)])
    A=np.array(obs)
    if abs(np.linalg.det(A[:2,:2]))<1.e-10:raise ValueError("bad moment rank")
    mu,B=np.linalg.solve(A[:2,:2],A[:2,2])
    C=A[0,3]/A[0,4]
    if min(mu,B,C)<=0:raise ValueError("nonpositive coefficients")
    residual=max(max(abs((A[2:,:2]@[mu,B])/A[2:,2]-1)),
                 max(abs(C*A[1:,4]/A[1:,3]-1)))
    return np.array([mu,B,C,C*B,residual])

def check():
    sol=cp.evolve()
    # Ground truth for validation only. The inverse receives no constants.
    scale=sol(1/8)[19]**(-2)/cp.lam
    expected=np.array([cp.bare*scale**2,cp.lam*cp.n0/scale,1/(cp.lam*scale),cp.n0/scale**2])
    print("M, B, C, gravity-weighted count density, max held-out residual")
    def fmt(v):return ' '.join(f"{x:.7f}" for x in v)
    print("truth    "+fmt(expected))
    for N in [32,64,128,256,512]:
        x=extract(*acquire(sol,N))
        print(f"1/{N:<7}"+fmt(x))
    assert np.max(abs(x[:4]/expected-1))<.002
    assert x[-1]<.001
    for N in [32,64,128,256]:
        try:
            x=extract(*acquire(sol,N,1e-9))
            raise AssertionError("Expected a rejected disturbed reconstruction")
        except (ValueError,cp.NonPositive) as exc:
            print(f"1/{N:<7}disturbed rejected ({exc})" if isinstance(exc,ValueError) else f"1/{N:<7}disturbed rejected (nonpositive geometry)")
if __name__=='__main__':check()
