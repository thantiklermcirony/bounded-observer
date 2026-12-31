"""R503. A calibrated comparison from an ordinary real two-bit source.
Synthetic finite matrix checks. No physical observations.
"""
import numpy as np
from hidden import check
k=np.kron
I=np.eye(2)
X=np.array([[0.,1.],[1.,0.]])
Z=np.diag([1.,-1.])
R=X@Z
W=k(R,R)
xx,zz=k(X,X),k(Z,Z)
eye=np.eye(4)
rng=np.random.default_rng(50387)


def measure(a,b):
    return np.sum(a*b.T)


def source(s):
    return (eye+s*W)/4


def interval(a,b):
    return -1+abs(a+b),1-abs(a-b)


def test(sigma,s):
    x,z,t=[measure(sigma,g) for g in [xx,zz,W]]
    lo,hi=interval(x,z)
    assert lo-1e-10<=t<=hi+1e-10
    for v in (lo,hi):
        r=(eye+x*xx+z*zz+v*W)/4
        assert np.linalg.eigvalsh(r).min()>=-1e-10
        check([measure(r,g) for g in [xx,zz,W]],[x,z,v])
    half=sigma
    for rot in (k(R,I),k(I,R)):
        half=(half+rot@half@rot.T)/2
    check(half,source(t))
    # Order is A_target B_target A_ref B_ref. Partial transpose on both A's.
    d=k(source(s)-source(-s),sigma)
    f=d.reshape([2]*8).transpose(4,1,6,3,0,5,2,7).reshape(16,16)
    effect=k(W,W)
    visible=(d+f)/2
    check(visible,s*t*effect/8)
    upper=.5+.25*sum(abs(np.linalg.eigvalsh(visible)))
    check(upper,(1+abs(s*t))/2)
    # In A_target A_ref B_target B_ref order the sign is a local product.
    order=effect.reshape([2]*8).transpose(0,2,1,3,4,6,5,7).reshape(16,16)
    check(order,k(W,W))
    check(.5+.25*abs(measure(d,effect)),upper)
    return x,z,t,upper


def with_memory(omega,m):
    # Tensor order A, B, E. Helstrom bias for guessing the Z_A outcome from E.
    a=omega.reshape(4,m,4,m)
    sigma=np.einsum("aibi->ab",a)
    delta=a[0,:,0,:]+a[1,:,1,:]-a[2,:,2,:]-a[3,:,3,:]
    D=sum(abs(np.linalg.eigvalsh(delta)))
    x,z,t,upper=test(sigma,1.)
    assert D**2+t**2<=1+1e-10
    return D,x,z,t,upper


# Failure retained. Randomizing just A leaves a biased B marginal.
counter=k(I/2,(I+Z)/2)
rot=k(R,I)
check((counter+rot@counter@rot.T)/2,counter)
assert not np.allclose(counter,source(0.))
print("A single coin leaves the remote marginal intact for a general source.")
check(xx@zz,W)
check(k(Z,I)@W,-W@k(Z,I))
for _ in range(120):
    g=rng.normal(size=(4,4))
    test(g@g.T/np.sum(g*g),rng.uniform(-1,1))
for m in (1,2,3,5):
    for _ in range(40):
        g=rng.normal(size=(4*m,4*m))
        with_memory(g@g.T/np.sum(g*g),m)
print("120 general references and 160 states with side records passed.")
print("Overlap   Match Z     Match X     Side guess    Target guess")
for c in (0.,.28,.60,.80,.96,1.):
    w=np.zeros(8)
    w[0],w[6],w[7]=1,c,np.sqrt(1-c*c)
    D,x,z,t,best=with_memory(np.outer(w,w)/2,2)
    check([D,x,z,t,best],[np.sqrt(1-c*c),c,1,c,(1+c)/2])
    check(D**2+t**2,1.)
    print(f"{c:7.2f}   {(1+z)/2:7.3f}     {(1+x)/2:7.3f}     {(1+D)/2:8.3f}      {best:8.3f}")
print("Single unit-strength target, one reference. All checks synthetic.")
