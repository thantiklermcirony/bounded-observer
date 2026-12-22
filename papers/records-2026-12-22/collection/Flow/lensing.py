"""Linear, Born and Limber CMB convergence comparison with the PR4 window."""
from weyl import *
from longer import values
from parameters import states,cases
from refit import fresh
from scipy.interpolate import RectBivariateSpline
from scipy.integrate import cumulative_simpson
ell=np.arange(8,401)
def S(d):return np.sin(sqrt(W)*d)/sqrt(W)
def geometry():
    t=np.linspace(0,log(1090.7243307),20001)
    y=np.exp(t)
    dist=cumulative_simpson(1./np.sqrt(A/y**2+C*y+R*y*y),x=t,initial=0.)
    return dist[-1],CubicSpline(dist,-t)
Dstar,Xstar=geometry()
def channels(bs,q):
    spec=q[:,:,:len(X)]
    ones=np.eye(7)[[0,4,5]]
    z=np.concatenate([states(bs),fresh(bs),values(bs)@ones],axis=1)
    v=np.einsum('bji,bit->bjt',z,spec[:,:7])
    names=['rest']+[t[0] for t in cases]+['rest4','move4','joint3','cos4','cos6','early','nu10']
    return names,np.concatenate([v,spec[:,7:]],axis=1)
def integrate(bs,q,count=192,top=80.,bottom=.05):
    names,a=channels(bs,q)
    def segment(bmax):
        t,w=np.polynomial.legendre.leggauss(count)
        b0=(ell+.5)/S(Dstar)
        low=np.log(np.maximum(bottom,b0))[:,None]
        half=(log(bmax)-low)*.5
        assert half.min()>0
        k=np.exp(low+(1.+t)*half)
        r=(ell[:,None]+.5)/k
        d=np.arcsin(r*sqrt(W))/sqrt(W)
        cos=np.cos(d*sqrt(W))
        dk=w*half
        pot=2*pi*pi/k**3*AS*(k/(RD*.05))**(NS-1)
        weight=dk*pot*(S(Dstar-d)/S(Dstar))**2/r**3/cos*(ell*(ell+1))[:,None]**2
        return k.ravel(),Xstar(d).ravel(),weight
    out=np.zeros((len(names),401))
    for j,name in enumerate(names):
        stop=min(40.,top) if name=='nu10' else top
        take=(bs<=40.00001) if name=='nu10' else np.ones_like(bs,dtype=bool)
        if j==0 or name=='nu10':
            k,x,w=segment(stop)
        interp=RectBivariateSpline(bs[take],X,a[take,j,:])
        out[j,8:]=np.sum(w*interp.ev(k,x).reshape(w.shape)**2,axis=1)
    return names,out
def bandpowers():
    obs=np.loadtxt(here/'lens_data.txt')
    cov=np.loadtxt(here/'lens_cov.txt')
    win=np.loadtxt(here/'lens_window.txt')
    assert win.shape==(len(obs),401) and abs(win[:,:8]).max()<1.e-15
    return obs,cov,win
def qfit(v,cov):
    return np.sum(v*np.linalg.solve(cov,v.T).T,axis=1)
def compare(bs,q):
    obs,cov,win=bandpowers()
    name,a=integrate(bs,q)
    rows=a@win.T
    cc=np.loadtxt(here/'lenscontrol.txt').T@win.T
    print('Bandpowers C_kk x 1e7 under linear projection and external controls')
    print('observed',' '.join('%.6f'%d for d in obs[:,1]*1.e7))
    for key,z in zip(name+['linear','nonlinear'],np.vstack([rows,cc])):
        print(key,' '.join('%.6f'%d for d in z*1.e7))
    print('model Q Q_shifted max_quad_change max_grid_change max_b40_change')
    diff=rows-obs[:,1]
    scores=qfit(diff,cov)
    shifted=qfit(diff+cc[1]-cc[0],cov)
    def change(B,Q,num,top):
        _,a=integrate(B,Q,count=num,top=top)
        return abs((a@win.T)/rows-1).max(axis=1)
    sel=np.unique(np.r_[0,np.arange(1,len(bs),2),np.where(np.isclose(bs,40.))[0],len(bs)-1])
    for tag,r in zip(name,zip(scores,shifted,change(bs,q,288,80.),change(bs[sel],q[sel],192,80.),change(bs,q,192,40.))):
        print(tag,' '.join('%.5g'%d for d in r))
    print('Max fractional band deviation of early vs CAMB linear', '%.5g'%abs(rows[-2]/cc[0]-1).max())
    print('Max normalized final constraint per column', ' '.join('%.4g'%v for v in abs(q[:,:,-1]).max(axis=0)))
    print('Max normalized final constraint b>=0.4', '%.4g'%abs(q[bs>=.4,:,-1]).max())
    assert abs(rows[-2]/cc[0]-1).max()<.0015
    assert scores[name.index('rest4')]>500 and scores[name.index('cos4')]<12
if __name__=='__main__':
    bs=frequency_mesh()
    q=run(bs)
    compare(bs,q)
