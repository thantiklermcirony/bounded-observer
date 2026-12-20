"""Verify all held-out forecasts via direct dummy-variable least squares and 5x5 determinant."""
from study import x,y,ideal,np,here
from csv import DictReader
def det(A):
    return np.linalg.det(np.vstack([A.reshape(4,5),np.ones(5)]))*1e5
err=[]
b,f=np.meshgrid(np.array([1,-1,3,-3,0])*np.pi/4,-np.array([1,-1,3,-3])*np.pi/4)
p=((1-np.cos(b)*np.cos(f)+np.sin(b)*np.sin(f)*np.cos(b-f))/2).ravel().round(12)
assert np.max(abs(p-ideal)) < 1.e-12
for row in DictReader((here/'per_job.csv').open()):
    j=int(row['job']);tr=np.arange(11) if j>=11 else np.arange(11,22)
    form=row['form'];h=p if form=='linear' else (p>=.5 if form=='ties_high' else p>.5).astype(float)
    response=[];cov=[];zt=[];nxt=[];obs=[]
    for s in range(20):
        response.append(np.stack([y[i,x[i]==s] for i in tr]))
        cov.append(np.stack([h[np.roll(x[i],1)[x[i]==s]] for i in tr]))
        zt.append(h[np.roll(x[j],1)[x[j]==s]].mean())
        nxt.append(h[np.roll(x[j],-1)[x[j]==s]].mean())
        obs.append(y[j,x[j]==s].mean())
    rhs=np.repeat(np.eye(11),10,axis=0)
    beta=np.array([np.linalg.lstsq(np.c_[rhs,a.ravel()],t.ravel(),rcond=None)[0][-1] for a,t in zip(cov,response)])
    if form=='shared':
        d=np.c_[np.kron(np.eye(20),rhs),np.array(cov).ravel()]
        beta=np.linalg.lstsq(d,np.array(response).ravel(),rcond=None)[0][-1]
    mean=lambda t:np.mean(t,axis=(1,2))
    a=mean(response)-beta*mean(cov)
    for v,u in zip(['obs','predict','future','baseline'],[obs,a+beta*np.array(zt),a+beta*np.array(nxt),a+beta*h.mean()]):
        err.append(abs(float(row[v])-det(np.array(u))))
print('Direct OLS checks',len(err),'maximum absolute discrepancy',max(err))
assert len(err)==352 and max(err)<1.e-7
