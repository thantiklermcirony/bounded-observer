"""Synthetic tests of the linear comparisons in Axes.md. Python 3.12 + NumPy."""
from math import sin, cos, sinh, cosh, asin, sqrt, pi, degrees
import numpy as np


def unit(v):
    return v/np.linalg.norm(v)


def skew(v):
    x, y, z = v
    return np.array([[0., -z, y],[z, 0., -x],[-y, x, 0.]])


def rot(v, t):
    w = skew(v)
    q = np.eye(4)
    q[1:, 1:] += sin(t)*w + (1-cos(t))*w@w
    return q


def boost(v, r):
    q = np.eye(4)
    q[0, 0] = cosh(r)
    q[0, 1:] = q[1:, 0] = sinh(r)*v
    q[1:, 1:] += (cosh(r)-1)*np.outer(v,v)
    return q


def bracket(a,b):
    return a@b-b@a


def gen(a,b):
    q = np.zeros((4,4))
    q[1:,1:] = skew(a)
    q[0,1:] = q[1:,0] = b
    return q


def rank(gens):
    return np.linalg.matrix_rank(np.vstack([q.ravel() for q in gens]),tol=1.e-8)


def closure(gens):
    a = list(gens)
    while True:
        n = rank(a)
        for x in a.copy():
            for y in a.copy():
                w = bracket(x,y)
                if rank(a+[w])>rank(a):
                    a.append(w)
        if rank(a)==n:
            return n


def close(a,b):
    np.testing.assert_allclose(a,b,atol=2.e-10,rtol=1.e-10)


def threshold(r,rho):
    return 2*asin(sinh(r/2)*sqrt((1-rho*rho)/(cosh(r)+rho*sinh(r))))


def minimal(m,d,r):
    # Send rest to the requested velocity, preserving the null ray (1,m).
    v = np.r_[1.,m]
    target = boost(d,-r)@v
    w = target[1:]/target[0]
    h = np.cross(m,w)
    theta = np.arctan2(np.linalg.norm(h),m@w)
    R = rot(unit(h),theta) if np.linalg.norm(h)>1.e-13 else np.eye(4)
    q = boost(d,r)@R
    close(q@v,v/target[0])
    close(q[:,0],np.r_[cosh(r),sinh(r)*d])
    close(q.T@metric@q,metric)
    return theta


def comm(a,b):
    return a@b@np.linalg.inv(a)@np.linalg.inv(b)


metric = np.diag([1.,-1.,-1.,-1.])
axes = np.eye(3)
m = axes[2]
z = np.zeros(3)
pure = [gen(z,d) for d in axes]
an = [gen(-np.cross(m,d),d) for d in axes]
twist = an[:2]+[gen(.7*m,m)]
k = gen(m,z)
other = gen(axes[0],z)
dims = [closure(f) for f in [pure[:2],pure,an,twist,an+[k],an+[other]]]
assert dims==[3,6,3,3,4,6]
print("Tangent algebra dimensions")
print("two boosts, three boosts, AN, twisted AN, SIM(2), AN + tilted rotation")
print(*dims)
for d in axes:
    for v in [gen(-np.cross(m,d),d),gen(-np.cross(m,d)+(d@m)*m*.7,d)]:
        close(v@np.r_[1.,m],(d@m)*np.r_[1.,m])

rng = np.random.default_rng(204)
for _ in range(256):
    A = rng.normal(size=(3,3))
    S = (A+A.T)/2
    K = (A-A.T)/2
    co = np.array([np.cross(A[:,i],A[:,j]) for i,j in [(1,2),(2,0),(0,1)]]).T
    t = np.trace(A)
    c = (t*t-np.trace(A@A))/2
    close(co-np.eye(3)-A@(t*np.eye(3)-A.T), 2*S@(S-K)-2*t*S+(c-1)*np.eye(3))
    # The sharp angular bound, including arbitrary orientation, spin and errors.
    m = unit(rng.normal(size=3))
    b = rng.normal(size=(6,3))
    w = -np.cross(m,b)+np.outer(rng.normal(size=6),m)
    true = np.sqrt(np.sum(np.linalg.svd(b,compute_uv=False)[1:]**2))
    assert true <= np.linalg.norm(w)+1.e-12
    db,dw = rng.normal(size=(2,6,3))*.04
    measured = np.sqrt(np.sum(np.linalg.svd(b+db,compute_uv=False)[1:]**2))
    assert measured <= np.linalg.norm(w+dw)+np.linalg.norm(dw)+np.linalg.norm(db)+1.e-12
    v = unit(rng.normal(size=3))
    n = unit(np.cross(v,unit(rng.normal(size=3))))
    h = rng.uniform(-1.5,1.5)
    H = 3.1*rot(n,pi)
    close(comm(.6*boost(v,h/2),H),boost(v,h))
    close(comm(7.2*rot(v,h/2),H),rot(v,h))
    # Smallest residual rest rotations compatible with a fixed common null ray.
    ds = np.array([unit(x) for x in b])
    rho = np.linalg.svd(ds,compute_uv=False)[0]/sqrt(len(ds))
    rs = rng.uniform(.1,1.5,len(ds))
    actual = [minimal(m,d,r) for d,r in zip(ds,rs)]
    assert max(actual) >= threshold(min(rs),rho)-1.e-12
print("256 trials of the cofactor identity, angular errors and scalar cancellation")
print("1536 fixed-ray comparisons in 256 finite angle tests")
for n in [2,3]:
    dirs = axes[:n]
    v = -unit(dirs.sum(axis=0))
    rate = max(np.linalg.norm(np.cross(v,d)) for d in dirs)
    close(rate,sqrt(1.-1./n))
    r = .5
    angles = [minimal(v,d,r) for d in dirs]
    close(angles,np.full(n,threshold(r,1/sqrt(n))))
    print("%d orthogonal changes: max angular rate %.7f, finite angle %.7f degrees at rapidity 0.5"%
          (n,rate,degrees(angles[0])))
print("Explicit equality examples passed. All calculations concern matrices, without field data.")
