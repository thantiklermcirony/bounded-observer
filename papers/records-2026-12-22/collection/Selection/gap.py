"""Finite-angle error interval from six types of observed covariance.
Compare to the known answer only AFTER constructing the bounds.
"""
from fractions import Fraction as Q
from math import comb, sin, sqrt, log
import numpy as np
from shell import shell, curve, x_of_N, state, ZOBS
N=-log(1+ZOBS)
H=.06
def filt(p):
    return [Q(2*(-1)**(j+1)*comb(2*p,p-j),comb(2*p,p)) for j in range(1,p+1)]
def norm(p):return Q(4**p,comb(2*p,p))-1
def kernel(n,d):return sin((n+1)*d)/((n+1)*sin(d))
def exact():
    for p in range(1,19):
        weights=filt(p)
        assert sum(weights)==1 and sum(map(abs,weights))==norm(p)
        for x in [Q(1),Q(-1),Q(3,5),Q(-4,5),Q(5000,5001)]:
            z=[Q(1),x]
            for j in range(2,p+1):z.append(2*x*z[-1]-z[-2])
            assert 1-sum(a*b for a,b in zip(weights,z[1:]))==(2-2*x)**p/comb(2*p,p)
    print('18 filter identities at five rational cosines, exact normalization and noise factors passed.')
def setup(lat=.10,h=H):
    t=[N-h,N,N+h]
    r=[x_of_N(k) for k in t]
    sep=max(r)-min(r)
    X=np.array([curve(state(k)[0],lat=lat)[0] for k in t])
    d=np.array([state(k)[0] for k in t])
    a=(d[1]-d[0])/(d[2]-d[0])
    return r,sep,X,np.array([1-a,-1.,a])
def simulate(h,lat,tail=0.,base=16):
    r,sep,X,w=setup(lat,h)
    count=int(min(2*min(r),np.pi)/sep)
    truth=np.linalg.norm(w@X)**2
    cov=X@X.T
    observations=[]
    for j in range(1,count+1):
        d=j*sep
        y=(1-tail)*kernel(base,d)+tail*kernel(4096,d)
        observations.append(y*cov)
    return np.array(observations),np.diag(cov),w,truth
def estimate(obs,diagonal,w,p,err=0.):
    assert 0<p<=len(obs)
    lam=np.asarray(filt(p),float)
    C=np.einsum('i,ijk->jk',lam,obs[:p])
    a=float(norm(p))
    E=float(w@C@w)
    spread=a*err*np.sum(abs(w))**2
    H=diagonal-C.diagonal()
    assert np.min(H)>-(1+a)*err-1e-13
    rem=np.sqrt(np.maximum(H+(1+a)*err,0))*abs(w)
    # Include the direct lower bound from any single-separation kernel.
    low=max(0,E-spread,np.max(abs(obs[:p]@w@w))-np.sum(abs(w))**2*err)
    upper=E+spread+sum(rem)**2
    return low,max(upper,0.),E
def table():
    rows=[]
    for lat in (1.,.25,.10):
        for tail in (0,1e-10,1e-7,.01):
            obs,g,w,y=simulate(H,lat,tail)
            for err in (0.,1e-12,1e-10,1e-8):
                for p in range(1,len(obs)+1):
                    lo,hi,est=estimate(obs,g,w,p,err)
                    assert lo<=y+1e-13 and hi>=y-1e-13
                    rows.append([lat,tail,err,p,float(y),float(lo),float(hi)])
    return rows
def rational():
    # One rational orthogonal shift per frequency. Evaluate the signed
    # combination and the Gram matrix of p-th differences separately.
    for p in range(1,13):
        w=filt(p)
        for c,s in ((Q(3,5),Q(4,5)),(Q(-5,13),Q(12,13)),(Q(9999,10001),Q(200,10001))):
            assert c*c+s*s==1
            v=[(Q(1),Q(0))]
            for j in range(p):
                x,y=v[-1]
                v.append((x*c-y*s,x*s+y*c))
            u=sum(a*b[0] for a,b in zip(w,v[1:]))
            delta=[sum(Q((-1)**j*comb(p,j))*v[j][i] for j in range(p+1)) for i in range(2)]
            assert 1-u==sum(a*a for a in delta)/comb(2*p,p)>=0
    print('36 exact orthogonal-shift vs p-th difference identities passed.')
def check():
    rational()
    exact()
    rows=table()
    assert len(rows)==240
    print('z=0.51, h=0.06, latitude=.1, spatial degree 16. Truth %.11g'%rows[-1][4])
    print('tail at 4096   per-entry error    order     lower         upper')
    for lat,t,e,p,y,l,u in rows:
        if lat==.1 and ((e==0 and t==0) or (p==3 and (e==0 or t==0))):
            print('%10g      %10g          %d    %.10g  %.10g'%(t,e,p,l,u))
    print('240 intervals. Numerical slack 1e-13, no noise added to central values.')
    # Random mixtures: unrelated temporal coefficients at every degree,
    # bounded errors added to every measured pair and variance.
    rng=np.random.default_rng(62532)
    worst=0.
    for _ in range(120):
        n=rng.integers(2,100001,12)
        vectors=rng.normal(size=(12,3,4))
        M=vectors@vectors.transpose(0,2,1)
        r,sep,X,w=setup()
        truth=w@M.sum(0)@w
        obs=np.array([sum(kernel(a,i*sep)*m for a,m in zip(n,M)) for i in range(1,6)])
        d=M.sum(0).diagonal()
        err=10.**rng.uniform(-8,-1)
        e=rng.uniform(-err,err,obs.shape)
        for p in range(1,6):
            l,u,_=estimate(obs+(e+e.transpose(0,2,1))/2,d+rng.uniform(-err,err,3),w,p,err)
            assert l<=truth+1e-11 and u>=truth-1e-11
            worst=max(worst,(u-l)/truth)
    print('600 noisy random mixture checks. Largest width / truth %.3f'%worst)
    print('Indistinguishable single-distance example, degree 16 and 4096.')
    r,d,X,w=setup()
    a,b=kernel(16,d),kernel(4096,d)
    p=-b/(a-b)
    assert 0<p<1 and abs(p*a+(1-p)*b)<1e-14
    print('Power fraction at 16 = %.10g, first matched covariance zero, true variance %.10g'%(p,np.linalg.norm(w@X)**2))
    assert abs(p*kernel(16,2*d)+(1-p)*kernel(4096,2*d))>.01
if __name__=='__main__':check()
