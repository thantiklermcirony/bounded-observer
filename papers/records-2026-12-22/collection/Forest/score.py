"""Compare fixed survey forecasts with a common additive nuisance space."""
import numpy as np
from scipy.special import eval_legendre
from scipy.linalg import solve_triangular
from project import Projection,ap
from release import read
from numpy.linalg import norm

class Metric:
    def __init__(self,d,minimum=40,perp=24,parallel=4,maximum=180,orders=3,sky=False):
        s=self.mask=d.mask(minimum,perp,parallel,maximum)
        self.n=s.sum()
        self.L=np.linalg.cholesky(d.cov[s][:,s])
        self.data=d
        r=d.r
        X=[eval_legendre(l,d.pp/r)*(100/r)**j for l in (0,2,4,6) for j in range(orders)]
        if sky:X.append(d.sky)
        self.U=np.zeros((self.n,0))
        if X:
            X=self.white(np.stack(X,axis=1))
            self.U,R=np.linalg.qr(X)
            assert np.linalg.matrix_rank(R)==len(R)
        self.rank=self.U.shape[1]
        self.y=self.clean(d.y)
    def white(self,a):
        return solve_triangular(self.L,a[self.mask],lower=True)
    def clean(self,a):
        b=self.white(a)
        return b-self.U@(self.U.T@b)
    def scores(self,a):
        x=self.clean(a)
        y=self.y[:,None]
        diff=x[:,0:1]-x[:,1:]
        gap=norm(diff,axis=0)
        q=np.sum((x-y)**2,axis=0)
        assert np.allclose(q[1:]-q[0],gap**2+2*(y-x[:,0:1]).T@diff,rtol=1e-9,atol=1e-8)
        amp=np.maximum(0,self.y@x/np.sum(x*x,axis=0))
        free=np.sum((x*amp-y)**2,axis=0)
        return np.r_[gap,q,q[1:]-q[0],amp,free,free[1:]-free[0]]
    def weights(self,difference):
        d=self.clean(difference)
        g=norm(d)
        w=np.zeros(len(self.mask))
        w[self.mask]=solve_triangular(self.L.T,d/g,lower=False)
        assert abs(w@self.data.cov@w-1)<1e-10 and abs(w@difference-g)<1e-10
        return w

def main():
    d=read()
    m=Metric(d)
    p=Projection(d)
    a=p.apply(('full','40','60','band','outside','above','below'))
    x=a['full']
    assert np.max(abs(x-a['band']-a['above']-a['below']+2*x[:,0:1]))<1e-12
    fine=np.hypot(d.p,d.t)[np.any(d.D[m.mask]!=0,axis=0)]
    print('minimum source separation %.6f   radial AP %.9f   transverse AP %.9f'%(fine.min(),*ap()))
    print('run n rank gap4 gap6 Q0 Q4 Q6 dQ4 dQ6 amp0 amp4 amp6 free0 free4 free6 dfree4 dfree6')
    def report(key,values=x,e=m):
        print(key,e.n,e.rank,*('%.5f'%v for v in e.scores(values)),flush=True)
    for k,v in a.items():report(k,v)
    for key,params in [('raw',dict(orders=0)),('sky',dict(sky=True)),('cubic',dict(orders=4)),
                       ('near',dict(minimum=25,perp=12)),('strict',dict(minimum=60,perp=32)),
                       ('wide',dict(minimum=40,perp=12)),('distant',dict(minimum=80))]:
        alt=Metric(d,**params)
        report(key,x,alt)
        report(key+'_band',a['band'],alt)
    for key,params in [('undamped',dict(sigma=0)),('soft',dict(sigma=4)),('broad',dict(sigma=6)),
                       ('noHCD',dict(hcd=0)),('shortHCD',dict(length=3)),('longHCD',dict(length=10)),
                       ('betaLow',dict(beta=1.4)),('betaHigh',dict(beta=2.1)),('baryon',dict(baryon=True,vel=True)),
                       ('metal',dict(metal=1)),('tail',dict(edge=(55,80))),('red',dict(tilt=-.1)),
                       ('blue',dict(tilt=.1)),('noBin',dict(window=False))]:
        w=p.apply(('full','band'),**params)
        report(key,w['full'])
        report(key+'_band',w['band'])
    for key,params in [('noAP',dict(geometry=False)),('thin',dict(thin=True)),('refine',dict(n=1024,dr=.5))]:
        w=Projection(d,**params).apply(('full','band'))
        for j,label in [('full',key),('band',key+'_band')]:
            report(label,w[j])
            print('change',label,*('%.7g'%v for v in norm(m.clean(w[j]-a[j]),axis=0)))
if __name__=='__main__':main()
