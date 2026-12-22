"""Geometric bounds for finite sets of alternative predictions, after looking."""
import numpy as np
from numpy.linalg import norm
from scipy.optimize import minimize
from score import Metric,Projection,read
from project import rise

def choices(p):
    z=p.apply()['full']
    mild=[z]
    for kw in [dict(sigma=0),dict(sigma=4),dict(length=3),dict(length=10),dict(beta=1.4),
               dict(beta=2.1),dict(hcd=0),dict(metal=1),dict(tilt=.1),dict(tilt=-.1),
               dict(baryon=True,vel=True)]:
        mild.append(p.apply(**kw)['full'])
    # The response to a local power change in the least secure part of Cos4.
    def sensitivity(cfg):
        base=p.sources(**cfg)
        q=rise(p.b,33,40)*(1-rise(p.b,51,60))
        return p.data.D@np.stack([p.transform(base[:,:,j]*q) for j in range(3)],axis=1)
    def stretch(pool):
        return np.stack([a*k for a in pool for k in (.8,1.2)],axis=-1)
    ext=mild+[p.apply(sigma=6)['full']]
    for st in [2,4,6]:
        cfg=dict(sigma=st)
        k=p.apply(**cfg)['full']
        delta=.25*sensitivity(cfg)
        ext=ext+[k+delta,k-delta]
    return [('fixed',z[:,:,None]),('mild',stretch(mild)),('wide',stretch(ext))]
def bounds(A,B,y):
    # Witness approximating the nearest pair. Bounds use only verified simplex
    # feasibility and a unit-vector inequality, irrespective of solver status.
    n=A.shape[1]
    V=np.column_stack([A,-B])
    G=V.T@V
    if n>1:
        F=np.kron(np.eye(2),np.ones((1,n)))
        z=minimize(lambda u:.5*u@(G@u),np.ones(2*n)/n,jac=lambda u:G@u,
                   method='SLSQP',bounds=[(0.,1.)]*(2*n),
                   constraints=dict(type='eq',fun=lambda u:F@u-1,jac=lambda u:F),
                   options={'ftol':1.e-12,'maxiter':2000})
        weights=np.maximum(0,z.x.reshape(2,n))
        weights/=weights.sum(axis=1)[:,None]
    else:weights=np.ones((2,1))
    D=A@weights[0]-B@weights[1]
    upper=norm(D)
    w=D/upper
    lo=np.min(w@A)
    hi=np.max(w@B)
    lower=lo-hi
    assert abs(norm(w)-1)<1.e-10 and lower>0 and -1.e-10<upper-lower<.0005
    return lower,upper,w@y-(lo+hi)/2,w
def main():
    d=read()
    opts=choices(Projection(d))
    print('cut t families vertices model lower upper observed_margin lower_half')
    for r,t in [(40,24),(25,24),(25,12),(60,32)]:
        m=Metric(d,r,t)
        for key,X in opts:
            a,b,c=[m.clean(X[:,j]) for j in range(3)]
            for j,k in enumerate((b,c)):
                lower,upper,tie,w=bounds(a,k,m.y)
                print(r,t,key,X.shape[2],'Cos'+str(4+2*j),*('%.6f'%u for u in [lower,upper,tie,lower/2]),flush=True)
if __name__=='__main__':main()
