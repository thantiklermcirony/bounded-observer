"""Independent replay of calibrated velocity powers, including archived CAMB tables."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'Origin'))
from power import survey,design,sample,UNIT
from bath import *
from scipy.optimize import minimize,least_squares
def results():
    lines=Path(__file__).with_name('plasma.txt').read_text().splitlines()
    return np.loadtxt(lines[1:3]),np.loadtxt(lines[4:]).reshape(2,8,7)
def cost(data,cmb):
    k,obs,c=data
    n=len(k)
    idx=np.searchsorted(cmb[:,1],k-1e-6)
    assert max(abs(cmb[idx,1]-k))<1e-7
    den,D,Bv=cmb[idx,3:6].T/UNIT
    X=design(n)
    white=np.linalg.inv(np.linalg.cholesky(c))
    def residual(x):
        return white@(X@x-obs)
    def bias(b):
        return residual(np.r_[den*b*b,Bv*b,D])
    fit=least_squares(bias,[2.],bounds=(0,np.inf))
    per=least_squares(bias,np.full(n,2.),bounds=(0,np.inf))
    # Fixed velocity powers and arbitrary positive tracer covariance
    Cx=X[:,:2*n]
    g=X[:,2*n:]@D
    W=np.linalg.inv(c)
    def fun(x):
        r=Cx@x+g-obs
        return r@W@r
    def jac(x):return 2*Cx.T@W@(Cx@x+g-obs)
    def con(x):return x[:n]-x[n:]**2/D
    opt=minimize(lambda x:fun(x)/100,np.r_[den*4,2*Bv],
        jac=lambda x:jac(x)/100,method='SLSQP',
        constraints=dict(type='ineq',fun=con,jac=lambda x:np.c_[np.eye(n),-2*np.diag(x[n:]/D)]),
        options={'ftol':1.e-13,'maxiter':500})
    x=opt.x.copy()
    x[:n]=np.maximum(x[:n],x[n:]**2/D)+1e-12
    upper=fun(x)
    u=W@(Cx@x+g-obs)
    a,b=np.split(Cx.T@u,2)
    # At an inactive node, zero both coefficients; keep all a strictly positive.
    small=a<1e-5
    a[small]=1e-8
    b[small]=0
    u+=np.linalg.lstsq(Cx.T,np.r_[a,b]-Cx.T@u,rcond=None)[0]
    a,b=np.split(Cx.T@u,2)
    assert min(a)>0
    lower=2*u@(g-obs)-u@c@u-np.dot(D,b*b/(2*a))
    assert -1e-6<upper-lower<.002,(lower,upper)
    assert upper<2*per.cost+.002<2*fit.cost+.005
    return fit.x[0],2*fit.cost,2*per.cost,lower,upper
def table():
    cases,cal=results()
    return [[cap,i,*cost(sample(survey.unpack(survey.read(cap),'linear')),cal[i])]
            for cap in survey.CAPS for i in (0,1)]
def check():
    rows,cal=results()
    assert max(abs(rows[:,5]-1.04109))<.002
    for c,t in zip(rows,cal):
        i,r,ct,H,dc,theta,zdrag,rs,zs,q,sp,sr,sv=c
        assert abs(parameters(r,ct)[0]-H)<1.e-6
        assert abs(parameters(r,ct)[1]-dc)<1.e-7
        assert abs(sv**3-sp**2*sr)<.01
        assert abs(sky.score(sky.trial([A,0,ct,0,OR*(r/L)**2,w]))-q)<1.e-5
        assert abs(radii(r,ct=ct,yd=1+zdrag)[8]-1)<.0001
        assert abs(100*rs/r/radii(r,ct=ct,yd=1+zs)[9]-theta)<.0001
        assert max(abs(t[:,1]*sv/r-t[:,2]))<1.e-10
        assert max(abs(t[:,5]**2/(t[:,3]*t[:,4])-1))<.0001
        print('case %d: theta difference in benchmark errors %.3f, baryon-CDM velocity power spread %.6g'%
              (i,(theta-1.04109)/.00030,max(abs(t[:,6]/t[:,4]-1))))
    print('cap case response    bias   Q_one   Q_per_node   Q_flexible_low  Q_flexible_high')
    for cap in survey.CAPS:
        raw=survey.read(cap)
        for i,case in enumerate(cal):
            for mode,l,h,noise in (('linear',.02,.1,0),('steps',.02,.1,0),('linear',.02,.08,0),
                     ('linear',.02,.1,-.2),('linear',.02,.1,.2)):
                out=cost(sample(survey.unpack(raw,mode),l,h,noise),case)
                name='low_k' if h==.08 else ('sn%+.1f'%noise if noise else mode)
                print('%s %d   %-10s %6.3f %8.3f %9.3f %13.5f %13.5f'%((cap,i,name)+out))
    print('No velocity normalization fitted.')
if __name__=='__main__':check()
