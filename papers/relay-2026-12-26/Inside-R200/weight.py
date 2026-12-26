"""Numerical tests of the angular selection proof and its nonsmooth exception."""
import os
for key in ("OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","OMP_NUM_THREADS"):
    os.environ[key]='1'
import numpy as np
import math
rng=np.random.default_rng(200)
pi=np.pi

def grid(n,k):
    t,w=np.polynomial.legendre.leggauss(n)
    u=np.sqrt(1-t*t)
    phi=np.arange(k)*2*pi/k
    return np.c_[np.outer(u,np.cos(phi)).ravel(),np.outer(u,np.sin(phi)).ravel(),
                 np.repeat(t,k)],np.repeat(w*2*pi/k,k)
def gain(m):
    x,y,z=m.T
    return 1+.40*x-.16*y+.13*z*z+.07*x*z
def back(n,d):
    b=math.sqrt(1-d*d)
    return np.c_[d*n[:,0],d*n[:,1],n[:,2]+b]/(1+b*n[:,2:3])
def moments(u,q):
    return u.T@q, np.eye(3)*q.sum()-(u.T*q)@u
def f(v,u):
    return (v-u*(u@v)[:,None])/(1-u@v)[:,None]
def boost(v,d):
    b=math.sqrt(1-d*d)
    return np.r_[v[:2]*d,v[2]-b]/(1-b*v[2])
def D(v,w,u,q):
    x=f(v,u)-f(w,u)
    return q@np.sum(x*x,axis=1)

u,q=grid(72,92)
for _ in range(50):
    d=rng.uniform(.74,.98)
    v,w=rng.uniform(-.34,.34,size=(2,3))
    orig=D(v,w,u,q*gain(u))
    moved=D(boost(v,d),boost(w,d),u,q*gain(back(u,d)))
    assert abs(orig-moved)<5e-10
print('50 anisotropic angular integrals matched after change of coordinates.')
# The derivative-of-metric obstruction at zero from direct finite differences.
def metric(v):
    P=np.eye(3)-u[:,:,None]*u[:,None,:]
    J=(P+f(v,u)[:,:,None]*u[:,None,:])/(1-u@v)[:,None,None]
    return np.einsum('n,nki,nkj->ij',q*gain(u),J,J)
b,G=moments(u,q*gain(u))
assert np.max(abs(G-metric(np.zeros(3))))<1e-11
deriv=np.array([(metric(e)-metric(-e))/(2.e-5) for e in 1.e-5*np.eye(3)])
dot=np.eye(3)
rhs=np.einsum('k,ij->kij',b,dot)
assert np.max(abs((deriv-rhs)-(deriv-rhs).swapaxes(0,1)))<1e-7
print('All 27 metric derivative differences matched the first moment.')
u,q=grid(720,12)
grad=np.array([.47,-.16,0])
long=np.eye(3)[2]
limit=np.linalg.norm(np.cross(2*pi*grad, (2*pi/3)*(np.outer(grad,long)+np.outer(long,grad))@(2*pi*grad)))
print('Inverse gamma     |b x Gb| / inverse gamma cubed')
for d in [.3,.1,.03,.01,.003]:
    b,G=moments(u,q*gain(back(u,d)))
    ratio=np.linalg.norm(np.cross(b,G@b))/d**3
    print(f'{d:8.3f}            {ratio:10.6f}')
    assert ratio>0
print(f'Limit                  {limit:10.6f}')
assert abs(ratio/limit-1)<.002

# Discontinuity along the equator. Integrate the resulting surface explicitly.
A,B=1.,.6
ab,wt=np.polynomial.legendre.leggauss(36)
def integ(f,x,y):
    t=(y-x)*ab/2+(x+y)/2
    return np.dot(wt,f(t))*(y-x)/2
def ratio(t):
    z=np.tanh(t)
    return (8*A/3+4*B*(z-z**3/3))/(8*A/3+2*B*(z+z**3/3))
def tau(t):
    return np.exp(integ(lambda a: np.tanh(a)*(ratio(a)-1),0,t))
def axis(t):
    return tau(t)*ratio(t)
def P(t):
    return np.array([tau(t)*np.cosh(t),integ(lambda a:np.array([axis(z) for z in a])*np.cosh(a),0,t)])
worst=0.
for t in np.linspace(-2,2,61):
    z=np.tanh(t)
    def angular(f):
        return (A-B)*integ(f,-1,-z)+(A+B)*integ(f,-z,1)
    expected=angular(lambda x:1-x*x)/angular(lambda x:(1+x*x)/2)
    assert abs(expected-ratio(t))<1.e-11
    dp=(P(t+1.e-5)-P(t-1.e-5))/(2.e-5)
    assert np.max(abs(dp-axis(t)*np.array([np.sinh(t),np.cosh(t)])))<1.e-8
    assert abs(expected/axis(t)-1/tau(t))<1.e-11
    worst=max(worst,abs(ratio(t)-1))
assert worst>.10
print(f'61 hemisphere-step cases matched the unequal axes. Maximum ratio departure {worst:.6f}.')

# Match two equal-sum pairs at the center of the step-weight chart.
# One pair along the distinguished axis, one across it.
def mismatch(r):
    left,right=-r,r
    for _ in range(48):
        a=(left+right)/2
        if P(a+r)[1]+P(a-r)[1]<0:left=a
        else:right=a
    a=(left+right)/2
    pair=P(a+r)+P(a-r)
    assert abs(pair[1])<1.e-12
    y=np.arccosh(pair[0]/2)
    def signal(n):
        return integ(lambda t: ((np.tanh(a+r)/(1-t*np.tanh(a+r))-
                       np.tanh(a-r)/(1-t*np.tanh(a-r)))**2)*(1-t*t),*n)/4
    axial=((A-B)*signal((-1,0))+(A+B)*signal((0,1)))/A
    transverse=2*y/np.tanh(2*y)-1
    assert abs(np.cosh(y)-pair[0]/2)<1.e-13
    return (axial-transverse)/r**4
for B in [.6,-.4,.95]:
    pred=(3*B/(4*A))**2/3
    pts=[mismatch(r) for r in (.12,.06,.03,.015)]
    print('Step %+.2f. Scaled defect'%B,' '.join(f'{p:.7f}' for p in pts),f'limit {pred:.7f}')
    assert abs(pts[-1]/pred-1)<.002
