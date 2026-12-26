"""Setting read from an unlabelled scalar event. Kinematics only, mass one."""
from math import sqrt,cos,sin,acos,floor
import numpy as np
rng=np.random.default_rng(207103)
def unit():
    z=rng.normal(size=3)
    return z/np.linalg.norm(z)
def E(p):
    return np.sqrt(1+np.sum(p*p,axis=1))
def boost(p,b):
    g=1/sqrt(1-b@b)
    return p+np.outer(g*(E(p)+g/(1+g)*(p@b)),b)
def angle(p,k):
    return abs(p@k/(np.linalg.norm(p)*np.linalg.norm(k)))
def signed(a,x,b):
    s=sin((4*a+3)*acos(x)) if b==2 else cos(a*x)
    return s>0
def decode(p):
    # Least energy in total rest, then move to the active rest frame.
    t=boost(p,-p.sum(0)/sum(E(p)))
    idx=E(t).argmin()
    rest=np.delete(p,idx,axis=0)
    y=boost(p,-rest.sum(0)/sum(E(rest)))
    k=y[idx]
    y=np.delete(y,idx,axis=0)
    q=np.linalg.norm(k)
    a=floor(1/q)
    x=angle(y[0],k) if len(y)==2 else E(y)@E(y)
    return idx,a,q,signed(a,x,len(y))
def test(b,a):
    while True:
        p=rng.normal(size=(b,3))
        p-=p.mean(0)
        if min(np.linalg.norm(p,axis=1))>.25:break
    w=sum(E(p))
    q=1/(a+rng.uniform(.2,.8))
    k=q*unit()
    x=angle(p[0],k) if b==2 else E(p)@E(p)
    sign=signed(a,x,b)
    allp=np.vstack([p,k])
    perm=rng.permutation(b+1)
    idx,z,h,y=decode(boost(allp[perm],unit()*rng.uniform(.01,.88)))
    assert perm[idx]==b and z==a and y==sign and abs(q-h)<1.e-11
    W=sqrt(w*w+1+2*w*sqrt(1+q*q))
    c=q/W
    v=w*q/(w*sqrt(1+q*q)+1)
    assert c<1/(3*a) and 3/(5*a)<v<1/a and sqrt(1+c*c)-1<1/(128*a)
    # Independently propagate centers in the two slices after a small common boost.
    total=boost(allp,-k/sum(E(allp)))
    t=boost(total,unit()/a**2)
    vel=t/E(t)[:,None]
    active=t[:-1]
    g=sum(E(active))/w
    lo,hi=1-1/(64*a),1+1/(64*a)
    assert lo<g<hi
    for r in (lo,hi):
        inner=np.linalg.norm(active.sum(0)/w+vel[:-1]*(r-g),axis=1).max()
        for s in (lo,hi):
            gap=s*np.linalg.norm(vel[-1])-inner-abs(s-r)
            assert gap>1/(8*a)
for b in range(2,8):
    for a in [32,33,51,64,100,128,256,512]:
        for _ in range(50):test(b,a)
print("2400 unordered boosted events passed tag, setting and sign tests.")
print("9600 same-slice and crossed-slice spacelike margins exceeded 1/(8a) in units of T.")
# Fixed absolute readout blur for an input at each bin midpoint.
err=1.e-5
print("a   interval width   exact success with uniform +/-0.00001 additive q noise")
for a in [32,64,128,256,512,1024]:
    width=1/(a*(a+1))
    exact=min(1.,width/(2*err))
    mid=(1/a+1/(a+1))/2
    grid=mid+np.linspace(-err,err,100001)
    assert abs(np.mean(np.floor(1/grid)==a)-exact)<.00003
    print("%4d   %.10f   %.6f"%(a,width,exact))
# One truly stationary active constituent violates the unique slow-particle premise.
p=np.array([[0.,0.,0.],[1.,0.,0.],[-1.,0.,0.],[0.,1./64.5,0.]])
y=boost(p,-p.sum(0)/sum(E(p)))
assert E(y).argmin()==0
print("A stationary active particle defeats the tag when the support cut is removed.")
