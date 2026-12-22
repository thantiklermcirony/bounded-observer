"""Exact polynomial derivatives, numerical localization of a static medium in three dimensions."""
import numpy as np
from numpy.polynomial.legendre import leggauss
# Local background fields in the cube [-1,1]^3
def medium(x):
    s,t,u=x.T
    L=np.zeros((len(x),3,3))
    L[:,0,0]=1.1+.17*s
    L[:,1,1]=.88-.09*t
    L[:,2,2]=1.26+.13*u
    L[:,1,0]=.23+.03*u
    L[:,2,0]=-.19+.04*s
    L[:,2,1]=.08+.06*s*t
    return L@L.transpose(0,2,1),1.14+.11*t+.05*s*u
def calculation(size,n=10):
    c=np.array([.18,-.24,.16])
    h,N=medium(c[None,:])
    Q=N[0]**2*np.linalg.inv(h[0])
    a,w=leggauss(n)
    grid=lambda y:np.array(np.meshgrid(y,y,y,indexing='ij')).reshape(3,-1).T
    y=grid(a); x=c+size*y
    weights=grid(w).prod(axis=1)*size**3
    g,n0=medium(x)
    v=np.sqrt(np.linalg.det(g))
    A=(n0*v)[:,None,None]*np.linalg.inv(g)
    B=n0/v
    # Arbitrary compact test with value and gradient zero on the boundary.
    rho=(1-y*y).prod(axis=1)**2
    rho/=weights@rho
    drho=-4*y*rho[:,None]/(size*(1-y*y))
    e=np.broadcast_to(np.eye(3)[:,None,:],(3,len(x),3))
    rng=x.T
    def work(o):
        return .5*weights@np.einsum('ki,kij,kj->k',o,A,o)
    def pair(o,p):return (work(o+p)-work(o-p))/2
    def extract(i,j):
        a,b=e[i],e[j]
        dij=a*rng[j,:,None]+b*rng[i,:,None]
        return .5*(pair(a,b*rho[:,None]+drho*rng[j,:,None])
              +pair(b,a*rho[:,None]+drho*rng[i,:,None])-pair(dij,drho))
    Ar=np.array([[extract(i,j) for i in range(3)] for j in range(3)])
    reconB=(weights*rho)@B
    error=np.max(abs(Ar-np.einsum('k,kij->ij',weights*rho,A)))
    assert error<1e-8
    # Independently measure kinetic kick on momentum by polarization.
    def kinetic(p):return .5*weights@(B*p*p)
    Br=(kinetic(1+rho)-kinetic(1-rho))/2
    assert abs(Br-reconB)<1.e-9
    cone=Br*Ar
    N0=(np.linalg.det(Ar)*Br)**.25
    g0=N0*N0*np.linalg.inv(cone)
    dif=np.array([np.max(abs(cone-Q)),abs(N0-N[0]),np.max(abs(g0-h[0]))])
    print("width %.3f    cone %.7g   lapse %.7g   metric %.7g"%(size,*dif))
    if size==.05:
        print("optical inverse metric from finite averages")
        for row in cone:print("   % .7f % .7f % .7f"%tuple(row))
        factor=1.7
        alpha=1/factor**2
        B2=N0*factor/(alpha*np.sqrt(np.linalg.det(factor**2*g0)))
        A2=alpha*N0*factor*np.sqrt(np.linalg.det(factor**2*g0))*np.linalg.inv(factor**2*g0)
        assert abs(Br-B2)<1.e-11 and np.max(abs(A2-Ar))<1.e-11
        print("constant conformal rescaling compensated by field normalization agrees to 1e-11")
    return dif
errors=np.array([calculation(h) for h in (.4,.2,.1,.05)])
assert np.max(errors[1:]/errors[:-1])<.26
