"""Finite-dimensional dual witnesses for the free initial stream test."""
import numpy as np
from scipy.optimize import minimize
from power import sample,design,survey,SCALE,UNIT,Y,H2,y
def weights(k):
    dk=np.diff(k)
    return (np.r_[0.,dk]+np.r_[dk,0.])*.5*UNIT*(Y*np.sqrt(H2)/(SCALE*y**2))**2/(2*np.pi**2)

def minimum(data,q):
    k,d,cov=data
    n=len(k)
    X=design(n)
    inv=np.linalg.inv(cov)
    cost=np.r_[np.zeros(2*n),weights(k)]
    def score(v):
        r=X@v-d
        return r@inv@r
    def grad(v):
        return 2*X.T@inv@(X@v-d)
    def psd(v):return v[:n]*v[2*n:]-v[n:2*n]**2
    def jac(v):return np.c_[np.diag(v[2*n:]),np.diag(-2*v[n:2*n]),np.diag(v[:n])]
    z=minimize(lambda v: cost@v/20,np.r_[d[:n],np.zeros(n),np.full(n,.15)],
         jac=lambda v:cost/20,constraints=[dict(type='ineq',fun=psd,jac=jac),
         dict(type='ineq',fun=lambda v:(q-score(v))/100,jac=lambda v:-grad(v)/100)],
         bounds=[(1.e-10,None)]*n+[(None,None)]*n+[(1.e-10,None)]*n,
         method='SLSQP',options={'ftol':2.e-13,'maxiter':1500})
    v=z.x
    l=inv@(d-X@v)
    l*=cost@v/(l@X@v)
    a,b,c=np.split(cost-X.T@l,3)
    # Each 2 by 2 slack matrix must be positive semidefinite.
    eps=np.maximum(0.,.5*(np.hypot(a-c,b)-a-c))+1.e-5
    l-=np.linalg.solve(X.T,np.r_[eps,np.zeros(n),eps])
    a,b,c=np.split(cost-X.T@l,3)
    assert np.all(a>0) and np.all(c>0) and np.all(4*a*c>b*b)
    lower=l@d-np.sqrt(q*(l@cov@l))
    return lower,cost@v,score(v),psd(v).min(),l


def cases():
    for cap in survey.CAPS:
        raw=survey.read(cap)
        main=survey.unpack(raw,'linear')
        for mode,lo,hi,noise in [('linear',.02,.1,0),('linear',.03,.1,0),('linear',.02,.08,0),
            ('linear',.02,.1,-.2),('linear',.02,.1,.2),('steps',.02,.1,0),
            ('flat tail',.02,.1,0),('AP',.02,.1,0)]:
            base=mode=='linear' and lo==.02 and hi==.1 and not noise
            data=sample(main if mode=='linear' else survey.unpack(raw,mode),lo,hi,noise)
            for q in ([24,30,36,42,48,54,60,64] if base else [36]):
                yield cap,mode,lo,hi,noise,q,base,data

def witnesses():
    from pathlib import Path
    result=[]
    for *_,q,base,data in cases():
        *_,l=minimum(data,q)
        result.append(' '.join('%.8f'%v for v in l))
    Path(__file__).with_name('stream_duals.txt').write_bytes(('\n'.join(result)+'\n').encode())

def table(verbose=False):
    from pathlib import Path
    lines=Path(__file__).with_name('stream_duals.txt').read_text().splitlines()
    output=[]
    if verbose:print('cap  model       k range  noise    q  rms lower  coasting start limit  potential lower')
    for r,line in zip(cases(),lines,strict=True):
        cap,mode,lo,hi,noise,q,base,(k,d,cov)=r
        l=np.array([float(v) for v in line.split()])
        n=len(k)
        cost=np.r_[np.zeros(2*n),weights(k)]
        a,b,c=np.split(cost-design(n).T@l,3)
        assert np.all(a>1e-6) and np.all(c>1e-6)
        assert np.all(4*a*c-b*b>1e-10)
        assert np.linalg.cholesky(cov).shape==(3*n,3*n)
        lower=l@d-np.sqrt(q*(l@cov@l))
        s=.99999*np.sqrt(max(0.,lower))
        p=max(s-1,0.)/(18*Y*SCALE*np.sqrt((k[-1]**2-k[0]**2)/2))
        if base:output.append([cap,q,s,Y/s,p])
        if verbose:
            print(f'{cap}  {mode:9} {lo:.2f}-.{round(hi*100):02} {noise:5.1f} {q:4} {s:10.5f} {Y/s:13.2f} {p:18.5g}')
    return output

if __name__=='__main__':
    import sys
    if '--refit' in sys.argv:witnesses()
    rows=table(True)
    base=[r for r in rows if r[1]==36]
    assert base[0][2]>3.34 and base[1][2]>2.28
    assert 2/(3*np.sqrt(.00034124*.99997)*1.61**1.5)<18
    assert np.sqrt(.00034124*.99997*Y**3)>2e4
    assert np.log(.095/.025)<1.34
    u=Y*3.e-14*(.4*18/2.5+3.21e7/(2e4*2.5**3))*np.sqrt(1.34)
    assert u<5e-8 and 5e-8*np.sqrt(1+2*3.e14)<1.28
    print('Witness inequalities passed; source ceiling for unit reference ratio %.6g'%u)
