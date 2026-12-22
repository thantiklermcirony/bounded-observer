"""Three shells on a round spatial sphere and two locally indistinguishable histories."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'Structure'))
import growth
import numpy as np
from math import sqrt, sin, cos, atan, log, exp
w=1.e-7
B=.96429
T=.35
ZOBS=.51
def state(N):
    a=exp(N)
    D,v=np.array(growth.growing(a))/growth.growing(1)[0]
    om=growth.omega(a)
    q=1.5*om*D/v-2+1.5*om
    return D,v,q
def x_of_N(N):
    return sqrt(w)*growth.quad(lambda y:1/growth.E(1/y),1,exp(-N))[0]
def curve(D,sig=T,bias=B,lat=1.):
    # lat is sine of the polar angle of an auxiliary small circle.
    p=D+bias
    a=atan(p/sig)
    phi=a/lat
    R=sqrt(sig**2+p*p)
    U=np.array([lat*cos(phi),lat*sin(phi),sqrt(1-lat**2)])
    V=np.array([-sin(phi),cos(phi),0])
    G=R*U
    Gd=(p*U+sig*V)/R
    Gdd=sig**2/R**3*(U-np.array([cos(phi),sin(phi),0])/lat)
    return G,Gd,Gdd
def shell(N,h,lat,n):
    times=[N-h,N,N+h]
    dv=np.array([state(t) for t in times])
    d,v,q=dv.T
    r=np.array([x_of_N(t) for t in times])
    sep=r[0]-r[-1]
    assert 0<sep<=2*min(r) and 2*max(r)<np.pi
    s=(np.sin(.5*sep)**2-np.sin(.5*(r[:,None]-r))**2)/np.outer(np.sin(r),np.sin(r))
    assert s.min()>-1e-12 and s.max()<1+1e-12
    angles=2*np.arcsin(np.sqrt(np.clip(s,0,1)))
    X=np.array([curve(t,lat=lat)[0] for t in d])
    z=sin((n+1)*sep)/((n+1)*sin(sep))
    cov=(X@X.T)*z
    alpha=(d[1]-d[0])/(d[2]-d[0])
    a=np.array([1-alpha,-1.,alpha])
    exact=np.linalg.norm(a@X)**2
    obs=a@cov@a
    assert abs(obs-z*exact)<1e-13
    grad=n*(n+2)*(np.abs(a)@np.linalg.norm(X,axis=1))**2
    assert abs(obs)<=exact+1.e-13 and exact<=obs+sep**2*grad/6+1.e-13
    b=np.array([-1,0,1])/(2*h)
    c=np.array([1,-2,1])/h**2
    X1=b@X
    X2=c@X
    gram=np.array([[b@cov@b,b@cov@c],[c@cov@b,c@cov@c]])
    direct=z*np.array([[X1@X1,X1@X2],[X1@X2,X2@X2]])
    assert np.max(abs(direct-gram))<5e-14/h**4
    return sep,angles,alpha,z,obs,exact,gram,grad,cov

def fold(lat):
    N=-log(1+ZOBS)
    rows=[]
    for h in (.005,.01,.02,.04,.06,.08):
        sep,_,a,z,obs,exact,gram,grad,_=shell(N,h,lat,16)
        rows.append([h,sep,a,z,obs,exact,abs(obs)/4])
    return rows
def checks():
    N=-log(1+ZOBS)
    d,v,q=state(N)
    print('z=%.2f D=%.8f dD/dN=%.8f q=%.8f'%(ZOBS,d,v,q))
    for lat in (1.,.6,.25,.10):
        G,U,A=curve(d,lat=lat)
        assert abs(U@U-1)<1e-13 and abs(G@U-d-B)<1e-13
        assert abs(A@U)+abs(G@A)<1.e-12
        assert abs(G@G-(d+B)**2-T*T)<1.e-13
        assert np.isclose(A@A,T**4*((1/lat)**2-1)/(T**2+(d+B)**2)**3)
        print('latitude parameter %.2f: |G|^2 %.8f <G,G_D> %.8f |G_D|^2 %.8f |G_DD|^2 %.10g'%(
            lat,G@G,G@U,U@U,A@A))
        for t in np.linspace(.1,1,33):
            x,y,_=curve(t,lat=lat)
            assert np.allclose([x@x,x@y,y@y],[(t+B)**2+T*T,t+B,1],rtol=1.e-13)
    sep,angles,a,z,obs,exact,g,grad,cov=shell(N,.06,.1,16)
    print('Three redshifts',*(round(exp(-N-off)-1,6) for off in (-.06,0,.06)))
    print('Pair angles in degrees (i<=j):',*(round(x,5) for x in np.degrees(angles[np.triu_indices(3)])))
    print('Separation %.9g alpha %.9g. Six covariances:'%(sep,a),*(round(x,12) for x in cov[np.triu_indices(3)]))
    print('degree 16. h, Z_n, matched covariance, same-point variance, sufficient per-entry precision')
    for h,sep,a,z,o,e,eps in fold(.1):print('%.4f %.9f %.9g %.9g %.9g'%(h,z,o,e,eps))
    print('Harder test at fixed h=0.06. n, kernel, matched, exact, gradient upper')
    for n in (2,16,512,2048,4096,16384):
        sep,_,a,z,o,e,g,grad,_=shell(N,.06,.1,n)
        print('%5d % .7f % .9g %.9g %.7f'%(n,z,o,e,o+sep**2*grad/6))
    print('Local Gram reconstruction, n=16, latitude=.10')
    G,U,A=curve(d,lat=.1)
    truth=np.array([v*v,q,v**4*(A@A)])
    for h in (.08,.04,.02,.01,.005):
        _,_,_,_,_,_,g,_,_=shell(N,h,.1,16)
        estimate=np.array([g[0,0],g[0,1]/g[0,0],g[1,1]-g[0,1]**2/g[0,0]])
        print('%.3f   speed^2 %.8f   q %.8f   residual %.9g'%(h,*estimate))
    print('limit   speed^2 %.8f   q %.8f   residual %.9g'%tuple(truth))
    assert np.max(abs(estimate-truth))<1.e-4
    assert abs((q+2-1.5*growth.omega(exp(N)))/(1.5*growth.omega(exp(N)))-d/v)<1e-13
    print('All shell, smooth-clock and covariance checks passed.')
if __name__=='__main__':checks()
