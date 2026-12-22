"""Random channels, finite word gains and optimizing two-dimensional rotations."""
import numpy as np
from math import sin,cos,pi,sqrt,log,sinh,hypot
from itertools import product
from scipy.linalg import expm
if not __debug__:raise RuntimeError('Enable assertions')
rng=np.random.default_rng(147053)
def gain(p,z):
    k=1.
    for i,j in product(range(len(p)),repeat=2):
        x=log(p[i]/p[j])/2
        if abs(x)<1e-12:
            if abs(z[i]-z[j])>1e-8:return float('inf')
            continue
        r=abs(z[i]-z[j])/(2*abs(sinh(x)))
        k=max(k,r+hypot(1,r))
    return k
def error(d,U,V):
    M=np.einsum('iea,a,jfa->ijef',U,d,V)
    C=np.einsum('i,iief->ef',d.conj(),M)
    rem=M-np.einsum('ij,ef->ijef',np.diag(d),C)
    # Independent cross-check by summing squared amplitudes in the environment.
    assert abs(np.vdot(rem,rem).real+np.vdot(C,C).real-1)<5e-12
    return np.linalg.norm(rem)
def channel(n,m,scale):
    A=rng.normal(size=(n*m,n*m))+1j*rng.normal(size=(n*m,n*m))
    return expm(scale*(A-A.T.conj())/sqrt(n*m)).reshape(n,m,n,m)[:,:,:,0]
def test(p,z,ncase):
    n=len(p)
    k1=gain(p,z)
    k2=gain(np.kron(p,p),np.kron(z,z))
    assert k1<=k2+1e-9
    assert np.isfinite(k2)
    for h in range(ncase):
        m,l=(1,1) if h%3==0 else (h%3+1,1+h%4)
        U=channel(n,m,10**rng.uniform(-4,0))
        V=channel(n,l,10**rng.uniform(-4,0))
        r=error(np.sqrt(p),U,V)
        s=error(np.sqrt(p)*z,U,V)
        assert s<=(k1 if m==l==1 else k2)*r+1e-10
    return ncase
def limit(a,b,theta):
    # The ratio that maximises the squared chord comparison.
    r=abs(sin(theta/2))/abs(sinh(log(a/b)))
    k=r+hypot(1,r)
    X,Y=k*k-cos(theta),-sin(theta)
    z=complex(X,Y)/hypot(X,Y)
    assert abs(abs(a*np.exp(1j*theta)-b*z)/abs(a-b*z)-k)<1e-8
    w=1e-4
    # U_01=z sin w, V_01=sin w. The two derivative entries have the same norm.
    U=np.array([[cos(w),sin(w)*z],[-sin(w)*z.conjugate(),cos(w)]]).reshape(2,1,2)
    V=np.array([[cos(w),sin(w)],[-sin(w),cos(w)]]).reshape(2,1,2)
    D=np.array([a,b])
    E=D*np.array([np.exp(1j*theta),1])
    actual=error(E,U,V)/error(D,U,V)
    assert abs(k-actual)<1e-6*k
    return k,actual
total=0
for n in [2,3,4,6]:
    for run in range(15):
        p=rng.dirichlet(np.ones(n))
        t=rng.uniform(-10,10)
        z=np.exp(1j*t*np.log(p))
        assert gain(np.kron(p,p),np.kron(z,z))<=abs(t)+hypot(1,t)+1e-8
        total+=test(p,z,30)
        total+=test(p,np.exp(1j*rng.uniform(-pi,pi,n)),30)
print(total,'product operations matched the finite bounds, including',total*2//3,'with local environments')
for p,t in [(.6,1),(.8,-2),(.51,3),(.5002,1)]:
    k,actual=limit(sqrt(p),sqrt(1-p),t*log(p/(1-p)))
    print('p %.4f t %2d sharp %.7f  rotation %.7f'%(p,t,k,actual))
print('dense t=1 limit %.8f   equal rotation phases %.8f'%(sqrt(2)+1,sqrt(5)))
# Nonuniform log spacings and a rational lattice
for p in [np.array([3.,2.,1.])/6,np.array([4.,2.,1.])/7]:
    z=np.exp(1j*np.log(p))
    q=p
    for n in [1,2,3,4]:
        kn=gain(q,np.exp(1j*np.log(q)))
        if p[0]>.55:assert abs(kn-gain(p,z))<1e-9
        print('p0 %.6f n %d  reversible gain %.7f'%(p[0],n,kn))
        q=np.kron(q,p)
# A factor of 2 in the copy limit cannot simply be dropped from the proof.
p=np.array([4.,2.,1.])/7
z=np.array([1.,1.,-1.])
print('one word gain %.6f   two word gain'%gain(p,z),gain(np.kron(p,p),np.kron(z,z)))
print('All rotation and environment checks passed.')
