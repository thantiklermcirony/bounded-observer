from pathlib import Path
import numpy as np
from scipy.optimize import least_squares

data=np.loadtxt(Path(__file__).with_name('figure3.csv'),delimiter=',',skiprows=1)
t,y,base=data.T
assert np.array_equal(t,np.arange(0,71,2))
def predict(par,tc=t):
    a,p,g=par
    return np.sqrt(np.maximum(0,(1+np.exp(-g*(tc/40)**2)*np.cos(a*tc+p))/2))
def fit(z,M,damped):
    def score(v):
        return (base*predict(v if damped else [*v,0])-z)[M]
    best=None
    for a in (.07,.14,.21,.28):
        for p in (0,2,4):
            f=least_squares(score,[a,p,.2][:2+damped],bounds=([.02,-np.pi,0][:2+damped],[.35,3*np.pi,8][:2+damped]),ftol=1e-12,gtol=1e-12,xtol=1e-12)
            if best is None or f.cost<best.cost:best=f
    best.x[1]%=2*np.pi
    return best.x if damped else np.r_[best.x,0.]
def evaluate(cut,show=False):
    M=t<=cut
    A=fit(y,M,True)
    B=fit(y,M,False)
    control=np.polyval(np.polyfit(t[M],base[M],1),t)
    def rmse(v):return np.mean((v[~M]-y[~M])**2)**.5
    m=(base[M]@y[M])/(base[M]@base[M])
    err=[rmse(k) for k in (base*m,base,base*predict(B),base*predict(A),control*predict(A),control*predict(B),np.polyval(np.polyfit(t[M],y[M],1),t))]
    print('Through %2d  omega %.5f  phase %.4f  g %.4f   errors'%((cut,)+tuple(A)),*[f'{v:.5f}' for v in err])
    if show:
        extrap=predict(A)*control
        print('Training n',int(M.sum()),'later n',int((~M).sum()))
        for k in np.flatnonzero(~M):
            print('%2d  %.4f  %.4f  %.4f'%(t[k],y[k],base[k]*predict(A)[k],extrap[k]))
        for k in (1,2):
            print('Predicted phase extremum at %.3f microseconds'%(((2+k)*np.pi-A[1])/A[0]))
    return A,err
print('Errors in order: constant ratio / control alone / ideal / spread / spread + extrapolated control / ideal + extrapolated control / linear trend')
A,err=evaluate(36,True)
for cut in [30,32,34,38,40,42]:evaluate(cut)

assert .164<A[0]<.166
assert err[2]<err[3]<err[0] and .066<err[4]<.067
assert (y[-4:]>base[-4:]).all()
a=np.arange(38.,70.01,.001)
lin=np.polyval(np.polyfit(t[t<=36],base[t<=36],1),a)
print('Extrapolated dip and later high %.2f %.2f'%(a[np.argmin(lin*predict(A,a))],a[np.argmax(lin*predict(A,a))]))
print('Last four clock minus control',np.round(y[-4:]-base[-4:],5))
