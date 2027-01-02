"""R577. Check the sharp signed threshold in the nine isospectral cases."""
from itertools import product
import numpy as np
if not __debug__:
    raise RuntimeError("Enable assertions")
I = np.eye(2,dtype=complex)
X = np.array([[0.,1.],[1.,0.]])
Y = np.array([[0.,-1j],[1j,0.]])
Z = np.diag([1.,-1.])
O = I*0
pauli = (X,Y,Z)
pi = np.pi
def dag(u):
    return u.conj().T
def rot(t,s):
    return I*np.cos(t)+1j*s*np.sin(t)
def near(u,v):
    assert np.max(np.abs(u-v))<3e-10,(u,v)
def values(k):
    x,y,z = [rot(t,s) for t,s in zip(k,pauli)]
    a,b = x@y@z,z@y@x
    return (a+b)/2,(b-a)/2
def tests(k):
    A,B = values(k)
    a = np.trace(A).real/2
    c = np.trace(B).real/2
    b2 = np.trace(B@dag(B)).real/2
    den = np.trace((I-A)@dag(I-A)).real/2
    f = -A-B@np.linalg.solve(I-A,B)
    near(f@dag(f),I)
    near(np.linalg.det(f),1.)
    near(f*den,b2*I-2*(1-a)*A-2*c*B)
    cx,cy,cz = np.cos(k)
    sx,sy,sz = np.sin(k)
    u,v = (1-a)*cx,c*sx
    yz = np.array([[u,-v],[v,u]])@np.array([sy*cz,cy*sz])
    near(-2*yz,den*np.array([np.trace(s@f).imag/2 for s in (Y,Z)]))
    return f
def triple(k,d):
    # Differentiate the unreduced two-branch symbol in ordinary branch coordinates.
    x,y,z = [rot(t,s) for t,s in zip(k,pauli)]
    coin = np.block([[I+d,I-d],[I-d,I+d]])/2
    def step(a,b):
        return np.block([[O,a],[b,O]])@coin
    v = step(x@y@z,z@y@x)
    l = np.array([step(X@x@y@z,z@y@x@X),
                  step(x@Y@y@z,z@Y@y@x),
                  step(x@y@z@Z,Z@z@y@x)])@dag(v)
    _,s,r = np.linalg.svd(v-np.eye(4))
    p = dag(r)[:,s<1e-9]
    assert p.shape[1]>0
    a,b,c = dag(p)@l@p
    op = c@a@b
    return (op-dag(op))/(2j)
rng = np.random.default_rng(577093)
for k in rng.uniform(-pi,pi,(512,3)):
    tests(k)
print("512 full-symbol Schur complements and both transverse equations matched.")
for s,t in product([pi/2,3*pi/2],[0.,pi]):
    for r in np.linspace(-pi,pi,65):
        for k in ([s,t,r],[s,r,t]):
            F=tests(k)
            assert np.trace(F).real>=-1e-10
print("520 degenerate transverse cases have nonnegative scalar part.")
for n in (1,2):
    theta = n*2*pi/3
    d = rot(-theta,X)
    # Each shift by pi in two coordinates preserves the full symbol.
    roots = [([0.,0.,0.],1.),([theta+pi,0.,0.],1/4),
             ([theta/2,pi/2,pi/2],-13/16),([theta/2+pi,pi/2,pi/2],-13/16)]
    for k,val in roots:
        for s in ([0,0,0],[0,1,1],[1,0,1],[1,1,0]):
            kk = k+pi*np.array(s)
            if val!=1:
                near(tests(kk),dag(d))
            h = triple(kk,d)
            assert h.shape==(2,2)
            near(h,val*I)
    print("n=%d. Primitive contacts have signed triples 1, 1/4, -13/16, -13/16."%n)
for m,n in product([1,2],range(3)):
    d = np.exp(2j*pi*m/3)*rot(-2*pi*n/3,X)
    near(triple([0.,0.,0.],d),I)
    # Choose a root of the positive X spin phase, away from the origin.
    x = pi+(n-m)*2*pi/3
    h = triple([x,0.,0.],d)
    assert h.shape==(1,1)
    near(h,0.)
print("All six nonunit-determinant choices have zero triple at a sampled rank-one contact.")
h = triple([pi/2,pi/2,0.],I)
near(h,-I)
print("The reference attains -1. Sharp separation from the other eight is 3/16.")
