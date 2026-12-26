"""R213 first-order photon loss in one anisotropic charged equation."""
from math import sqrt,pi,cos,sin
import numpy as np

alpha=1/137
eta=np.diag([1.,-1.,-1.,-1.])
rng=np.random.default_rng(213)
def unit(x):return x/np.linalg.norm(x)
directions=[]
ab,wt=np.polynomial.legendre.leggauss(5)
for u,w in zip(ab,wt):
    for phi in np.arange(12)*pi/6:
        directions.append((np.array([sqrt(1-u*u)*cos(phi),sqrt(1-u*u)*sin(phi),u]),w/24))
def check(B,d,n,a):
    vals,R=np.linalg.eigh(B+np.outer(d,d))
    S=R@np.diag(np.sqrt(vals))@R.T
    J=np.linalg.det(S)
    E=8.
    m=.5
    K=E*np.r_[1-d@n,S@n]
    A=np.r_[-d@a,S@a]
    s=K@eta@K
    q=1.-2*d@n-n@B@n
    assert s>4*m*m and abs(s-E*E*q)<1e-12
    v=sqrt(1-4*m*m/s)
    exact=alpha/(3*J)*v*(1+2*m*m/s)*(q*a.conj()@B@a+abs(a@(d+B@n))**2)
    # Rest-frame differential spin trace boosted back, Ward identity pointwise.
    r=K[1:]/sqrt(s)
    gamma=K[0]/sqrt(s)
    boost=np.eye(4)
    boost[0,0]=gamma
    boost[0,1:]=boost[1:,0]=r
    boost[1:,1:]+=np.outer(r,r)/(gamma+1)
    integral=0.
    for u,w in directions:
        P=boost@np.r_[sqrt(s)/2,u*v*sqrt(s)/2]
        Q=K-P
        trace=4*(np.outer(P,Q)+np.outer(Q,P)-(P@eta@Q+m*m)*eta)
        assert max(abs(trace@eta@K))<1e-10
        integral+=w*(A.conj()@eta@trace@eta@A).real
    value=integral*(4*pi*alpha)*v/(8*pi)/(2*E*E*J)
    assert abs(value/exact-1)<1e-11
    assert value>=alpha*np.linalg.eigvalsh(B)[0]/(3*J)*(q-4*m*m/E**2)
for _ in range(24):
    n=unit(rng.normal(size=3))
    a=unit(np.cross(n,rng.normal(size=3)))
    b=np.cross(n,a)
    rot=np.linalg.qr(rng.normal(size=(3,3)))[0]
    B=rot@np.diag([.53,.65,.73])@rot.T
    d=.09*unit(rng.normal(size=3))
    for p in (a,b,(a+1j*b)/sqrt(2)):check(B,d,n,p)
print('72 tilted spin-sum integrations. Ward identity, coefficient and bound pass.')
kappa=alpha/(18*sqrt(3))
m=0.51099895069e6 # eV
threshold=8.060661e12 # rounded scenario from sky.txt
q=(2*m/threshold)**2
print('coarse kappa %.7g    q %.7g'%(kappa,q))
for E in [10e12,19.4e12]:
    width=kappa*E*(q-(2*m/E)**2)
    length=1.973269804e-7/width
    print('M87 scenario %4.1f TeV: tree width >= %.6g eV, e-fold distance <= %.6g m'%(E/1e12,width,length))
