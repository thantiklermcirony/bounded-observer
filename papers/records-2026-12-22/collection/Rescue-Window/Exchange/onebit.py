"""Exploratory stress tests. Chosen after the planned comparisons."""
from particles import *
def fit(train,test,kind):
    y,x,v,_=train.T
    X=np.column_stack([np.ones(len(x)),x])
    A=np.linalg.lstsq(X,v,rcond=None)[0]
    def columns(data):
        y,x,v,_=data.T
        U=np.column_stack([np.ones(len(x)),x])
        if kind=='present':return U
        if kind=='all':return np.column_stack([U,v])
        if kind=='zero':return np.column_stack([U,v>0])
        if kind=='70':return np.column_stack([U,v>70])
        if kind=='recent':return np.column_stack([U,v>x])
        if kind=='residual':return np.column_stack([U,v>U@A])
    coeff=np.linalg.lstsq(columns(train),y,rcond=None)[0]
    return np.sum((test[:,0]-columns(test)@coeff)**2)
def losses(data):
    vals=[]
    for i,T in enumerate(data):
        R=np.vstack([r for k,r in enumerate(data) if k!=i])
        vals.append([fit(R,T,k) for k in ['present','70','zero','recent','residual','all']])
    out=np.array(vals)
    return out
def frac(v):return 100*(1-v[1:]/v[0])
print('Exploratory. Binary thresholds 70nm, 0, present, predicted previous, then full previous')
vals=losses(primary)
for j,line in enumerate(vals):print(j+1,fmt(frac(line)))
print('pooled',fmt(frac(vals.sum(axis=0))))
shifted=np.array([frac(losses([rows(x,t) for x in raw]).sum(axis=0)) for t in (10,20,30,40,50,60,70,80,90)])
print('additional phase min, max');print(fmt(shifted.min(axis=0)));print(fmt(shifted.max(axis=0)))
# Use the first 200 seconds of each file for centring. No future calibration.
past=[rows(x-x[:20000].mean()) for x in raw]
print('early calibration',fmt(frac(losses(past).sum(axis=0))))
print('forward only, first four train, last five test',fmt(frac(np.array([fit(np.vstack(past[:4]),np.vstack(past[4:]),k) for k in ['present','70','zero','recent','residual','all']]))))
# Compute per-file autocorrelation, including positive lags only in the second minor.
def corr(x,n):
    return (x[n:]@x[:-n])/(len(x)-n)/np.mean(x*x)
print('lag s, r1,r2,r3 mean, mean direct minor, positive lag minor mean min max, positive lag count')
for n in (10,25,50,100,200,500,1000,2000):
    rs=np.array([[corr(x,k*n) for k in (1,2,3)] for x in raw])
    a,b,c=rs.T
    d0=b-a*a
    d1=a*c-b*b
    print(n/100,fmt([*rs.mean(axis=0),d0.mean(),d1.mean(),d1.min(),d1.max()]),sum(d1>0))
    if n==100:
        train=raw[:4]
        r,s=[np.mean([corr(x,k*n) for x in train]) for k in [1,2]]
        g=((s-r*r)/(1-r*r))**2
        print('first four correlations predict percent reductions full and Gaussian residual sign bit',fmt([100*g,200*g/np.pi]))

train4=np.vstack(primary[:4])
test5=np.vstack(primary[4:])
y4,x4,u4,_=train4.T
ax=np.column_stack([np.ones(len(x4)),x4])
ru=np.linalg.lstsq(ax,u4,rcond=None)[0]
ry=np.linalg.lstsq(ax,y4,rcond=None)[0]
u4r=u4-ax@ru
y4r=y4-ax@ry
rho=np.corrcoef(u4r,y4r)[0,1]
print('first four one-second residual correlation, Fisher transform',fmt([rho,np.arctanh(rho)]))
print('expected full and sign gains from one-second stats',fmt([100*rho**2,200*rho**2/np.pi]))
print('first four train, final five test, primary calibration',fmt(frac(np.array([fit(train4,test5,k) for k in ['present','70','zero','recent','residual','all']]))))
print('fraction of pooled gain from adaptive sign, theoretical normal ratio',fmt([frac(vals.sum(axis=0))[3]/frac(vals.sum(axis=0))[4],2/np.pi]))
print('held-out block gains primary calibration, sign and full')
for test in primary[4:]:
    print(fmt(frac(np.array([fit(train4,test,k) for k in ['present','residual','all']]))))
