"""R331. Solve the flat angle equations. Check the resulting stiffness without fitting it."""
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


def solve(p,t):
    P,D = webs(p,t)
    B = incidence(P)
    u = np.zeros(len(p))
    # The numerical solver uses Newton steps. The paper also treats the continuous flow.
    for step in range(40):
        K,c,rho = angles(t,u,P)
        norm = np.linalg.norm(K)
        if norm < 1e-12:
            break
        L = (B.T@diags(c)@B).tocsc()
        h = np.r_[0.,splu(L[1:,1:]).solve(-K[1:])]
        h -= h.mean()
        for j in range(30):
            trial = u+h*2.**(-j)
            if np.linalg.norm(angles(t,trial,P)[0])<norm:
                u = trial
                break
        else:
            raise AssertionError('line search failed')
    assert norm < 1e-12
    G,lp,L,H = stiffness(P,c)
    Gd,ld,C,Hd = stiffness(D,1/c)
    assert np.max(abs(Gd-G)) < 1e-10
    assert abs(np.linalg.det(G)-1)<1e-10
    assert abs(ld-lp+np.log(c).sum()) < 1e-8
    v = np.cos(np.arange(len(p)))
    q = 1e-5
    delta = (angles(t,u+q*v,P)[0]-angles(t,u-q*v,P)[0])/(2*q)
    assert np.max(abs(delta-L@v))<1e-8
    face_mass = rho*np.exp(u[t]).sum(axis=1)
    site_mass = np.bincount(t.ravel(),weights=(rho[:,None]*np.exp(u[t])).ravel())
    assert abs(site_mass.sum()/face_mass.sum()-1)<1e-13
    assert abs(site_mass.sum()/(.5*np.sum(c*(np.exp(u[P[1]])+np.exp(u[P[2]]))**2))-1)<1e-12
    return step,c.min(),c.max(),np.exp(u.max()-u.min()),norm


if __name__=='__main__':
    for name, data in [('even',grid(6)),('subdivided',refine(*grid(6))),
                       ('strewn64',scattered(64,117)),('strewn400',scattered(400,130))]:
        step,lo,hi,r,err = solve(*data)
        print('%-12s %3d Newton steps %d  c %.5f to %.5f  radius ratio %.5f'%(name,len(data[0]),step,lo,hi,r))
    batch = np.array([solve(*scattered(1600,seed)) for seed in range(30)])
    print('30 meshes of 1600 sites, steps %d to %d, c %.6f to %.6f, max radius ratio %.4f'%(
        batch[:,0].min(),batch[:,0].max(),batch[:,1].min(),batch[:,2].max(),batch[:,3].max()))
    assert batch[:,4].max()<1e-12
    print('Each mesh passed residual < 1e-12, absolute determinant and paired tensor errors < 1e-10.')
    print('All checks are in floating point. The flat model is a new choice of couplings.')
