"""Delay forecasts and paired count checks. Rudinger et al., doi:10.5281/zenodo.5146074.
Use Python 3.10+, NumPy and SciPy. Offline. Run with assertions enabled.
"""
if not __debug__:
    raise RuntimeError("Enable assertions")
from pathlib import Path
import numpy as np
import hashlib
F=['','Gx','Gy','GxGx','GxGxGx','GyGyGy']
D=np.array([0,1,1,2,3,3])
T=np.arange(500,2021,40)
src=Path(__file__).resolve().parent / Path('../Earlier/R98/Hardware/PD192v1_QILGST_Q3_ZeroDrive_200515-final.txt')
assert hashlib.sha256(src.read_bytes()).hexdigest()=='2ce200cc68ab65f508429c5ae61ded7233ecf51b4cb2e87ce9a8b7ee110be972'
A=np.zeros((39,6,6,2,2),dtype=int)
G={}
for line in src.read_text().splitlines()[1:]:
    word,*v=line.split()
    if '(Iz)' not in word:
        label=word.replace('{}','').replace('(','').replace(')','')
        G[label]=np.array([int(v[6*i]) for i in range(len(T))])
        assert all(G[label][i]+int(v[6*i+1])==1024 for i in range(len(T)))
    else:
        i,j=map(F.index,word.split('(Iz)'))
        A[:,i,j]=np.array([[int(x) for x in v[6*k+2:6*k+6]] for k in range(len(T))]).reshape(-1,2,2)
assert len(G)==92 and np.all(A.sum((3,4))==1024)

from scipy.optimize import least_squares, minimize
from scipy.special import xlogy

def marginal(B):
    a=B.sum((0,2,4))
    return a/a.sum(-1,keepdims=True)

def calibrate(idx):
    # Only controls with repeated pulses on the same axis, including the identity.
    keys=[k for k in G if 'Gx' not in k or 'Gy' not in k]
    M=np.array([k.count('Gx')+k.count('Gy') for k in keys])
    Y=np.array([G[k][idx].mean()/1024 for k in keys])
    def residual(x):
        p=.5+x[0]*np.cos(x[1]*M)
        return (p-Y)/np.sqrt(p*(1-p))
    fit=least_squares(residual,[.47,1.56],bounds=([.44,1.50],[.48,1.64]))
    assert fit.success
    return len(keys),fit.x.round(4)

def rota(t,angle,amp):
    # z component of a state initially +z, after m equal-axis rotations
    q=amp*2*np.exp(-(t[:,None]-500)/242)
    x=y=q*0
    z=x+1
    out=[z]
    for i in range(3):
        u=q*np.exp(-60*i/242)
        w=np.sqrt(angle*angle+u*u)
        k,v=angle/w,u/w
        c,s=np.cos(w),np.sin(w)
        h=(1-c)*(k*x+v*z)
        x,y,z=c*x-s*v*y+h*k,c*y+s*(v*x-k*z),c*z+s*k*y+h*v
        out.append(z)
    return np.stack(out,axis=1)[:,D]

def weights(m):
    # Posterior mixture of two physical preparation end points, given reported b.
    s=np.stack([m[:,0]-m[3,0],m[0,0]-m[:,0]],1)/(m[0,0]-m[3,0])
    w=s[:,None,:]*m[[0,3]].T[None,:,:]/m[:,:,None]
    assert w.min()>=0 and np.max(abs(w.sum(-1)-1))<1e-10
    return w

def forecast(t,w,c,u,v,relax=True,power=2,frequency=12.5):
    r,angle=c
    zz=u[:4].reshape(2,2)
    z=1-(1-zz)*np.exp(-(t[:,None,None]-500)/(70200 if relax else np.inf))
    initial=np.einsum('ibs,tbs->tib',w,z)
    q=rota(t,angle,v[:2])
    age=t[:,None,None]-500+60*D[None,:,None]
    theta=age*np.pi/40*(frequency/12.5)
    off=(u[4:6]*np.cos(theta)+v[4:6]*np.sin(theta))*np.exp(-age/484)
    d=np.cumsum(np.r_[0,np.exp(-np.arange(3)*60/242*power)])[D]
    dep=np.exp(-np.exp(-(t[:,None,None]-500)*power/242)*d[None,:,None]*v[2:4])
    return .5+off[:,None,:,:]+r*initial[:,:,None,:]*(q*dep)[:,None,:,:]

def fit(idx,cycle=True,power=2):
    k,c=calibrate(idx)
    m=marginal(A[idx])
    w=weights(m)
    def ml(guess,bounds,fn,obs):
        # Complex-step gradient for the analytic logarithm on positive probabilities.
        def obj(x):
            p=fn(x)
            return -(np.sum(obs[...,0]*np.log(p)+obs[...,1]*np.log(1-p)))/1000
        def grad(x):
            return np.array([obj(x+1j*h*1e-15).imag/1e-15 for h in np.eye(len(x))])
        result=minimize(obj,guess,jac=grad,method='L-BFGS-B',bounds=bounds,
                        options={'ftol':1e-14,'gtol':1e-9,'maxiter':300})
        assert result.success
        return result.x.round(4)
    lim=.021 if cycle else 0
    u=ml([.95,-.1,.1,-.95,0,0],[(-1,1)]*4+[(-lim,lim)]*2,
         lambda x:forecast(T[idx],w,c,x,np.zeros(6))[:,:,0],A[idx,:,0])
    v=ml([1.2,.4,.15,.01,0,0],[(.1,2)]*2+[(0,.4)]*2+[(-lim,lim)]*2,
         lambda y:forecast(T[idx],w,c,u,y,power=power)[:,:,1:],A[idx,:,1:])
    assert c[0]+np.hypot(u[4:],v[4:]).max()<.5
    return m,w,c,u,v

def lik(B,p):
    return xlogy(B[...,0],p)+xlogy(B[...,1],1-p)
def best(idx):
    B=A[idx].sum(0)
    return B[...,0]/B.sum(-1)

train=slice(4)
short=slice(4,13)
late=slice(13,None)
test=slice(4,None)
m,w,c,u,v=fit(train)
for name,x in [('control count',calibrate(train)[0]),('r angle',c),('z cos',u),('alpha noise sin',v)]:
    print(name,x)
P=forecast(T,w,c,u,v)
_,w0,c0,u0,v0=fit(train,False)
_,w1,c1,u1,v1=fit(train,True,1)
_,wl,cl,ul,vl=fit(slice(13))
latep=forecast(T,wl,cl,ul,vl)
base=best(train)
r98anchor=np.round(base[:,0,:],3)
r98=.5+(r98anchor[None,:,None,:]-.5)*rota(T,np.pi/2,np.array([1.235,.405]))[:,None,:,:]
fields={
    'Static trained':np.broadcast_to(base,P.shape),
    'R98 two':np.broadcast_to(.5+np.array([.441,-.433])*rota(T,np.pi/2,np.array([1.235,.405]))[:,None,:,:],P.shape),
    'R98 twelve':r98,
    'No cycle refit':forecast(T,w0,c0,u0,v0),
    'Linear noise refit':forecast(T,w1,c1,u1,v1,power=1),
    'No relaxation':forecast(T,w,c,u,v,False),
    'No depolarization':forecast(T,w,c,u,v*np.array([1,1,0,0,1,1])),
    'No rotation shift':forecast(T,w,c,u,v*np.array([0,0,1,1,1,1])),
    'No cycle':forecast(T,w,c,u*np.array([1,1,1,1,0,0]),v*np.array([1,1,1,1,0,0])),
    'Device':P,
}
def gain(p,idx):
    return (lik(A[idx],p[idx])-lik(A[idx],best(idx))).sum()
print('Conditional log gain over 72 static probabilities refitted in each scoring window (nats)')
print('Forecast             500-620      660-980    1020-2020     660-2020')
for label,p in fields.items():
    assert p.shape==A.shape[:-1] and p.min()>0 and p.max()<1
    print(f'{label:18}',*(f'{gain(p,i):12.2f}' for i in [train,short,late,test]))
assert abs(gain(r98,test)-7091.41)<.01 and abs(gain(fields['R98 two'],test)-2779.75)<.01
print('Refit through 980 ns, evaluated 1020-2020:',f'{gain(latep,late):.2f}')
for idx in (short,late,test):
    print('Held-out',T[idx][0],T[idx][-1],A[idx].sum(),'shots')
    g=lik(A[idx],P[idx])-lik(A[idx],best(idx))
    print('  Gain per bit',g.sum((0,1,2)).round(2),'and per prefix',g.sum((0,2,3)).round(2))
    print('  Gain per suffix',g.sum((0,1,3)).round(2))
    truth=A[idx]/1024
    s=m[None,:,None,:,None]*np.stack([P[idx],1-P[idx]],axis=-1)
    assert abs(s.sum((-2,-1))-1).max()<1e-12
    oracle=truth.mean(0)
    J=(xlogy(A[idx],s)-xlogy(A[idx],oracle)).sum()
    print(f'  Joint gain over test-fitted static oracle {J:.2f}')
    print(f'  Four-cell joint RMSE {np.mean((s-truth)**2)**.5:.6f}')
    print(f'  Mean TV distance {.5*np.abs(s-truth).sum((-2,-1)).mean():.6f}')
    print(f'  Final zero marginal RMSE {np.mean((s[...,0].sum(-1)-truth[...,0].sum(-1))**2)**.5:.6f}')
print('No suffix. Observed and predicted P(final zero | b), pooled prefixes.')
for j,t in enumerate(T):
    a=A[j,:,0]
    b=a.sum(-1)
    x=a[...,0].sum(0)/b.sum(0)
    y=(P[j,:,0]*m).sum(0)/m.sum(0)
    print(t,*(f'{val:.5f}' for val in [x[0],y[0],x[1],y[1]]))

def joint(p):return m[None,:,None,:,None]*np.stack([p,1-p],axis=-1)
for idx in (short,late,test):
    # Remove shot noise in mean squared error under independent, identically distributed shots.
    obs=A[idx]/1024
    noise=np.mean(obs*(1-obs)/1023)
    print('Joint cell RMSE, independent-shot correction, window begins',T[idx][0])
    for label,p in [('R98 twelve',r98),('Device',P)]:
        y=joint(p)[idx]
        e=np.mean((obs-y)**2)
        print(f'  {label:12} observed {e**.5:.6f} corrected MSE {e-noise:.9f} sqrt {max(0,e-noise)**.5:.6f}')

# A future test at a new delay breaks an exact frequency alias on this circuit set.
# Conditional probabilities for empty prefix, zero suffix, both reported outcomes.
print('At 670 ns, 12.5 vs 62.5 MHz, conditional final zero for each b')
for sign in [1,-1]:
    a=np.array([1,1,1,1,sign,sign])
    p=forecast(np.array([670]),w,c,u*a,v*a)
    print('  ',*(f'{z:.6f}' for z in p[0,0,0]))
age=T[:,None]-500+60*D[None,:]
assert np.all(age%20==0)
assert np.allclose(np.exp(1j*np.pi*age/40),np.exp(1j*5*np.pi*age/40),atol=1e-12)
assert abs(gain(P,test)-7465.74)<.01
assert abs(gain(P,late)+77.32)<.01

from math import comb, log, factorial
from fractions import Fraction as Fr

def match(a,c,d,e,q):
    # Pair each shot in the smaller group to a different one in the larger group.
    # Return the exact mean product of bets over uniformly random matchings.
    if a+c>d+e:
        a,c,d,e,q=d,e,a,c,-q
    n,m=a+c,d+e
    r=m-n
    # [x^d] H, H=(100+q+100x)^a(100+(100-q)x)^c(1+x)^r
    A,B,C,D=100+q,100,100,100-q
    t0,t1,t2=A*C,A*D+B*C,B*D
    d0,d1,d2,d3=t0,t0+t1,t1+t2,t2
    e0,e1,e2=(a*B*C+c*D*A+r*t0,
              a*B*(C+D)+c*D*(A+B)+r*t1,
              a*B*D+c*D*B+r*t2)
    u,v,w=A**a*C**c,0,0
    for k in range(1,d+1):
        h,rem=divmod((e0-(k-1)*d1)*u+(e1-(k-2)*d2)*v+(e2-(k-3)*d3)*w,d0*k)
        assert rem==0 and h>0
        u,v,w=h,u,v
    return u,comb(m,d)*100**n,n

def exact_test(A):
    for a in range(4):
        for c in range(4):
            for m in range(a+c,8):
                for d in range(m+1):
                    g,h,n=match(a,c,d,m-d,21)
                    brute=sum(comb(a,k)*comb(c,j)*comb(m-n,d-k-j)*121**(a-k)*79**j*100**(n-(a-k)-j)
                              for k in range(a+1) for j in range(c+1) if 0<=d-k-j<=m-n)
                    assert g==brute and h==comb(m,d)*100**n
    scale=10**24
    obs=[]
    for j in range(4,38):
        hi,lo=(j,j+1) if j%2 else (j+1,j)
        q=round(25*Fr(23,25)**j)
        # Keep only upper 9-decimal bound for the tolerance.
        c=10**9
        t=int(T[j])
        delta=Fr(43,25)*Fr(18,25)**((t-40)//40)
        eps=-((-delta*c)//1)
        assert delta<=Fr(eps,c)
        line=[]
        for i in range(6):
            for b in range(2):
                g,h,n=match(*map(int,A[hi,i,0,b]),*map(int,A[lo,i,0,b]),q)
                u=scale*g//h
                v=(scale*g*(100*c)**n)//(h*(100*c+q*eps)**n)
                assert 0<v<=u
                line.append((u,v))
        obs.append(line)
    for mode in (0,1):
        from math import prod
        evidence=prod(min(prod(row[s][mode] for row in obs[j::2]) for j in (0,1)) for s in range(12))
        denom=scale**(12*17)
        print('log E floor, rounded',mode,round(log(evidence)-log(denom),4))
        assert evidence>denom*(10**18 if mode==0 else 17*10**9)
    assert 6*780*2*50*100*2==93600000
    z=Fr(314159,100000)**2/30
    assert sum(z**i/factorial(i) for i in range(6))>Fr(25,18)

from scipy.stats import binom
N=10000
print('Illustrative comparison, 10,000 conditional shots, final zero probabilities')
for i,b in ((0,0),(3,1)):
    pp=[]
    for sign in [1,-1]:
        a=np.array([1,1,1,1,sign,sign])
        pp.append(forecast(np.array([670]),w,c,u*a,v*a)[0,i,0,b])
    k=int(np.floor(N*np.mean(pp)))
    assert pp[0]<pp[1]
    print(f'  pre {i} bit {b}   {pp[0]:.6f} {pp[1]:.6f}   choose low at most {k}  '
          f'errors {binom.sf(k,N,pp[0]):.2e} {binom.cdf(k,N,pp[1]):.2e}')

def control_forecast(c):
    # Only control circuits. Hypothesize the same driven pulse angle and
    # visibility with a common small z detuning. The idle acts as identity.
    r,a=c
    keys=sorted(G)
    counts=np.array([G[k] for k in keys]).T
    def predict(delta):
        theta=np.hypot(a,delta)
        k=a/theta
        h=delta/theta
        cc=np.cos(theta)
        ss=np.sin(theta)
        vals=[]
        for key in keys:
            x,y,z=0.,0.,1.
            for j in range(0,len(key),2):
                g=key[j:j+2]
                if g=='Gi':continue
                assert g=='Gx' or g=='Gy'
                l,m=(k,0) if g=='Gx' else (0,k)
                b=(1-cc)*(l*x+m*y+h*z)
                x,y,z=(cc*x+ss*(m*z-h*y)+b*l,cc*y+ss*(h*x-l*z)+b*m,
                       cc*z+ss*(l*y-m*x)+b*h)
            vals.append(.5+r*z)
        return np.array(vals)
    def objective(x):
        p=predict(x[0])
        return (counts[:4].mean(0)/1024-p)/np.sqrt(p*(1-p))
    result=least_squares(objective,[0.],bounds=(-.1,.1))
    assert result.success
    d=result.x.round(4)[0]
    print('Control detuning angle',d)
    return keys,counts,predict(d)
keys,counts,values=control_forecast(c)

# Calibrate one physical qubit instrument from the endpoint preparations.
z=(values[[keys.index(k) for k in F]]-.5)/c[0]
e=np.stack([(1+z)/2,(1-z)/2],1)
assert e.min()>=-1e-14
ij=e[[0,3]]
B=np.linalg.solve(ij,m[[0,3]])
Z=u[:4].reshape(2,2)
R=np.linalg.solve(ij,m[[0,3]]*Z.T)
zstar=R/B
assert B.min()>0 and abs(B.sum(1)-1).max()<1e-12 and abs(zstar).max()<1
print('Instrument row probabilities',B.round(6))
print('Conditional z',zstar.round(6))
# Pure input table returns the joint probabilities of both bits.
pure=np.einsum('ab,tbjop->tajop',np.linalg.inv(ij),joint(P)[:,[0,3]])
assert pure.min()>0 and abs(pure.sum(-1)-B[None,:,None,:]).max()<1e-12
full=np.einsum('ia,tajop->tijop',e,pure)
assert full.min()>0 and abs(full.sum((-2,-1))-1).max()<1e-12
cond=full[...,0]/full.sum(-1)
Gidx=[keys.index(i+'Gi'+j) for i in F for j in F]
term=np.vstack([values[Gidx].reshape(6,6),full[0,...,0].sum(-1)])
spectrum=np.linalg.svd(np.c_[np.ones(12),term],compute_uv=False)
print('500 ns singular values with normalization',spectrum.round(6))
assert spectrum[5]>.01 and spectrum[6]<1e-12
print('Unified model with a common prefix, all controls, both Iz bits')
for idx in (train,short,late,test):
    truth=A[idx]/1024
    err=full[idx,...,0].sum(-1)-truth[...,0].sum(-1)
    gJ=(xlogy(A[idx],full[idx])-xlogy(A[idx],truth.mean(0))).sum()
    print(f'  {T[idx][0]}-{T[idx][-1]} ns, Iz conditional {gain(cond,idx):.2f} joint {gJ:.2f} nats')
    for subset in (Gidx,slice(None)):
        y=counts[idx,subset]/1024
        p=values[subset]
        st=counts[:4,subset].mean(0)/1024
        def llc(r):
            return (xlogy(1024*y,r)+xlogy(1024*(1-y),1-r)).sum()
        combined=np.c_[p-y,err.reshape(len(err),-1)]
        print(f'    {combined.shape[1]} circuits, final RMSE {np.mean(combined**2)**.5:.6f}, '
              f'joint gain {gJ+llc(p)-llc(y.mean(0)):.2f} nats, '
              f'control RMSE {np.mean((p-y)**2)**.5:.6f} versus trained static {np.mean((st-y)**2)**.5:.6f}')
    if idx==test:
        assert combined.size==35*128
        assert .013<np.mean(combined**2)**.5<.015

# Falsification check for the unified point forecast, full holdout.
diff=A[test,...,0]-A[test].sum(-1)*cond[test]
sz=A[test].sum((-1,0))
gap=diff.sum(0)/sz
radius=np.sqrt(np.log(2*72/.01)/(2*sz))
print('Failed cells under nominal 99 percent simultaneous Hoeffding bands')
for i,j,b in np.argwhere(abs(gap)>radius):
    print(i,j,b,sz[i,j,b],f'{gap[i,j,b]:+.5f} {radius[i,j,b]:.5f}')

exact_test(A)
# Deliberate change of fitting order, same four-delay training data.
print('Calibration sensitivity. Fit u and v simultaneously on all training suffixes')
def joint_refit(frequency):
    def pred(params,t):
        return forecast(t,w,c,params[:6],params[6:],frequency=frequency)
    def obj(x):
        p=pred(x,T[train])
        obs=A[train]
        return -np.sum(obs[...,0]*np.log(p)+obs[...,1]*np.log(1-p))/1000
    def grad(x):
        return np.array([obj(x+1j*h*1e-15).imag/1e-15 for h in np.eye(len(x))])
    lim=.021
    bounds=[(-1,1)]*4+[(-lim,lim)]*2+[(.1,2)]*2+[(0,.4)]*2+[(-lim,lim)]*2
    opt=minimize(obj,np.r_[u,v],jac=grad,method='L-BFGS-B',bounds=bounds,
                 options={'ftol':1e-14,'gtol':1e-9,'maxiter':300})
    assert opt.success
    q=opt.x.round(4)
    p=pred(q,T)
    assert p.min()>0 and p.max()<1 and c[0]+np.hypot(q[4:6],q[10:]).max()<.5
    rate=pred(q,np.array([670]))[0,0,0,0]
    print(f'{frequency:.1f} MHz conditional train gain {gain(p,train):.2f}, later gain {gain(p,test):.2f}, 670 ns empty/0 {rate:.6f}')
    return rate
p12=joint_refit(12.5)
p13=joint_refit(13.0)
assert .93<p13<p12<.947
print('Device checks passed.')


