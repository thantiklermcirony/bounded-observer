"""R72 independent full-ring replay. The interval code propagates only a path."""
import numpy as np
from scipy.optimize import root
def trial(q,k,v,amp):
    k,v,amp=[np.atleast_1d(a).astype(float)[:,None] for a in (k,v,amp)]
    u=np.full((len(k),64),.15)
    p=v+np.zeros_like(u)
    l=np.zeros_like(u)
    phi=amp*np.maximum(np.arange(-32,32)-15,0)/64
    def coeff(u):
        u0=np.clip(u,.1,1.55)
        a=np.tanh(20*(u-u0))
        w=u0+.05*a
        if q==0:return w,1-a*a
        if q==1:return np.sin(w),np.cos(w)*(1-a*a)
        return np.sinh(np.sqrt(-q)*w)/np.sqrt(-q),np.cosh(np.sqrt(-q)*w)*(1-a*a)
    def prev(a):return np.roll(a,1,axis=1)
    def ahead(a):return np.roll(a,-1,axis=1)
    for n in range(16):
        if n==8:early=phi[:,40].copy()
        if n<8:assert np.all(phi[:,40]==0)
        assert np.all(phi[:,32]==0)
        if n==1:u1=u[:,32].copy()
        a,b=coeff(u)
        d=phi-ahead(phi)
        d[:,-1]-=amp[:,0]*17/64
        B=(64+n)*(.5 if n==0 else 1)
        j=a*ahead(a)*np.sin(d)
        F=1-np.cos(d)
        p-=B*(2*u-prev(u)-ahead(u)+b*(ahead(a)*F+prev(a*F)))
        l-=B*(j-prev(j))
        r=1/(64.5+n)
        frac=.5+k*r
        u+=r*frac*p
        a,b=coeff(u)
        phi+=r*l/(a*a)
        p+=r*b*l*l/a**3
        u+=r*(1-frac)*p
    expected=.15+(u1-.15)*sum(64.5/(64.5+i) for i in range(16))
    return np.array([expected-u[:,32],phi[:,32],early])*1e6
target=trial(-1,0,6,1).ravel()
m=root(lambda x:(trial(0,x[0],6,x[1]).ravel()-target)[:2],[4.8,.98])
assert m.success
twin=trial(0,m.x[0],6,m.x[1]).ravel()
assert np.max(abs(twin[:2]-target[:2]))<1e-7
print('hyperbolic, flat, parameters',target,twin,m.x)
rng=np.random.default_rng(72071)
for q,(lo,hi) in zip((1,0,-1,-2),((.675,.715),(.497,.546),(.383,.441),(.306,.366))):
    corners=np.array(np.meshgrid([0.,5.],[5.94,6.06],[.7,1.3])).reshape(3,8)
    params=np.concatenate((corners,rng.uniform(np.array([0.,5.94,.7])[:,None],np.array([5.,6.06,1.3])[:,None],(3,1000))),axis=1)
    dx,y2,y1=trial(q,*params)
    L=((y2-.02)/(y1+.02)).min()
    H=((y2+.02)/(y1-.02)).max()
    assert lo<L and H<hi
    print('q',q,len(y1),'full-ring trials with adversarial reading errors',round(L,7),round(H,7))
print('All 4032 trials and the matched example passed.')
