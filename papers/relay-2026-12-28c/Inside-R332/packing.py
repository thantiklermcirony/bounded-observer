"""R331 incidence and angle functions reused in R332."""
from web import np, grid, scattered, refine, webs, stiffness, incidence, splu
from scipy.sparse import diags


def angles(t,u,P):
    a = np.exp(u[t])
    rho = np.sqrt(a.prod(axis=1)/a.sum(axis=1))
    ang = 2*np.arctan(rho[:,None]/a)
    assert abs(ang.sum(axis=1)-np.pi).max()<1e-12
    K = 2*np.pi-np.bincount(t.ravel(),weights=ang.ravel())
    n,i,j,_ = P
    v = t.ravel()
    w = np.roll(t,-1,axis=1).ravel()
    inv = np.argsort(v*n+w)
    even = np.repeat(rho,3)[inv]
    e = np.sort(v*n+w)
    c = (even[np.searchsorted(e,i*n+j)]+even[np.searchsorted(e,j*n+i)])/(np.exp(u[i])+np.exp(u[j]))
    return K,c,rho


