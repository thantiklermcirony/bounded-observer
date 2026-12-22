"""DESI DR2. Exact box tests, example geometries and acoustic check."""
from pathlib import Path
from fractions import Fraction as F
from math import isqrt,sqrt
import hashlib
import numpy as np
from numpy.polynomial.legendre import leggauss
def table(which,digest):
    path=Path(__file__).parent/('desi_gaussian_bao_ALL_GCcomb_'+which+'.txt')
    raw=path.read_bytes()
    assert hashlib.sha256(raw).hexdigest()==digest
    return [s.split() for s in raw.decode().splitlines() if s.strip() and not s.startswith('#')]
m=table('mean','9ac154ab583ce759c0f7eef3c978c7c70a6ead2d18774caceadf1a350a640585')
cov=table('cov','252a143274c8a07c78694c119617d36594f6d7965d00319ca611c6ffb886e509')
ii=[i for i,row in enumerate(m) if row[2]=='DH_over_rs']
jj=[i for i,row in enumerate(m) if row[2]=='DM_over_rs']
assert ii==[2,4,6,8,10,11] and jj==[1,3,5,7,9,12] and m[0][2]=='DV_over_rs'
assert all(F(cov[i][j])==0 for i in ii for j in ii if i!=j)
y=[1+F(z) for z,_,_ in m]
dat=[F(d) for _,d,_ in m]
def rootupper(q):
    n=10**15
    r=F(isqrt((q.numerator*n*n)//q.denominator)+1,n)
    assert (r-F(1,n))**2<=q<r*r
    return r
err=[rootupper(F(cov[i][i])) for i in range(len(m))]
limit=F('2.51e-13')
def interp(i,j,k,p):
    return (y[j]**p-y[i]**p)/(y[k]**p-y[i]**p)
def bounds(t):
    assert all(di>t*s for di,s in zip(dat,err))
    l=[1/(di+t*s)**2 for di,s in zip(dat,err)]
    h=[1/(di-t*s)**2 for di,s in zip(dat,err)]
    i,j,k=2,6,11
    r=interp(i,j,k,2)
    bot=(1-r)*l[i]+r*l[k]
    curv=(1-r)*y[i]**6+r*y[k]**6-y[j]**6
    assert curv>0 and 0<r<1
    D=(bot-h[j])/curv
    fraction=1-(h[j]+limit*curv)/bot
    i,j,k=2,8,11
    s=interp(i,j,k,6)
    skew=y[j]**2-(1-s)*y[i]**2-s*y[k]**2
    assert skew>0 and 0<s<1
    B=(l[j]-(1-s)*h[i]-s*h[k])/skew
    return D,B,fraction
def trial(theta,n=96):
    A,B,C,D,R,w=theta
    z=np.array([float(q)-1 for q in y])
    nodes,weights=leggauss(n)
    def dh(z):
        u=1+z
        return 1/np.sqrt(A+B*u**2+C*u**3+D*u**6+R*u**4)
    d=dh(z)
    line=(dh(z[:,None]*(1+nodes)/2)@weights)*z/2
    dm=line*np.sinc(np.sqrt(w)*line/np.pi)
    d[jj]=dm[jj]
    d[0]=(dm[0]**2*z[0]*d[0])**(1/3)
    return d
v=np.array(cov,float)
data=np.array(dat,float)
geom=(.00027216,.00076163,0.,.00251563/729,0.,.000013522)
control=(.0008063,0.,.00034097,0.,9.1e-8,0.)
def score(pred):return float((pred-data)@np.linalg.solve(v,pred-data))
def plotrows():
    d1,d2=trial(geom),trial(control)
    return [[float(y[i])-1,data[i],sqrt(v[i,i]),d1[i],d2[i]] for i in ii]
def main():
    print('DESI DR2, hashes verified. All 13 rows, six radial.')
    print('box     lower D       lower B      missing fraction')
    for t in range(5):
        D,B,f=bounds(t)
        print('%d   %.9g   %.9g   %.9g'%(t,D,B,f))
    assert bounds(4)[0]>F('1.9e-8') and bounds(4)[1]>F('.00028')
    assert bounds(F('4.019'))[0]>0>bounds(F('4.020'))[0]
    assert bounds(F('6.334'))[1]>0>bounds(F('6.335'))[1]
    assert bounds(2)[2]>F('.1004') and bounds(3)[2]>F('.0519')
    assert 1/(4*(1-F(1,1000**6))*1000**4)<limit
    assert bounds(4)[0]/limit>75000
    # Three-row form. Reuse the same middle redshift for the B check.
    r=interp(2,6,11,6)
    assert 1/(dat[6]+4*err[6])**2>(1-r)/(dat[2]-4*err[2])**2+r/(dat[11]-4*err[11])**2
    assert 2.5e-13<limit<2.52e-13
    assert 4*(1-F(1,61**6))*61**4*bounds(4)[0]>1
    for name,q in [('return field',geom),('dust control',control)]:
        pred=trial(q)
        assert np.max(abs(pred-trial(q,n=160)))<1e-10
        assert np.all(np.abs((pred-data)/np.sqrt(v.diagonal()))<2)
        print('%s chi2 %.6f, worst marginal displacement %.5f'%(name,score(pred),np.max(abs((pred-data)/np.sqrt(v.diagonal())))))
    A,B,C,D,R,w=geom
    print('Material to gravity ratio %.5f, maximal fraction of a ruler at 1+z=1060 %.8f'%(2+2*B/w,1/(2*sqrt(D)*1060**2)))
    A,B,C,D,R,w=control
    nodes,weights=leggauss(96)
    x=(nodes+1)/(2*1060)
    speed=2*1060/(weights@(1/np.sqrt(R+C*x+A*x**4)))
    print('Control constant signal speed required %.8f'%speed)
    assert .49<speed<.51
    for row in plotrows():print('%5.3f  %.5f +/- %.5f   %.5f   %.5f'%tuple(row))
if __name__=='__main__':main()
