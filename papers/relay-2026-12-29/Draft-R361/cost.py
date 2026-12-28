"""Check the discount, the score, and the propagation of Schmidt potential."""
from fractions import Fraction as F
from math import exp, sqrt, cos, sin
from itertools import product
import numpy as np

x=F(69,10)
a=s=F(1)
for j in range(1,48):
    a *= x/j
    s += a
assert s+a*x/48/(1-x/49)<1000
m=1-F(171,51200)
z=F(7,8)
v=m**48000/z**1128
assert v*1000<F(48,1000)
print(f"Exact rational budget test. Joint event at B<=3.45 below {float(v*1000):.8f} using exp(6.9)<1000.")


def nu(w):
    return np.linalg.svd(w,compute_uv=False).sum()


def orth(n):
    return np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))[0]


# Two memory dimensions retained on each side, perfect question selectors
# and local binary reflections. Leave the devices untouched on audit modes.
# This simplified game uses fair questions and zero audit errors. The
# win-only loss probability on any product input is at least 1/4.
rng=np.random.default_rng(361)
I=np.eye(4)
Z=np.diag([1.,1.,-1.,-1.])
largest=0.
for case in range(100):
    la,ra,lb,rb=[orth(4) for _ in range(4)]
    p,q=la@Z@la.conj().T,ra@Z@ra.conj().T
    for w in (np.outer(lb[:,0],rb[:,0]),lb@np.diag(np.sqrt(rng.dirichlet(np.ones(4))))@rb.T):
        b=rng.uniform(0,.8)
        h=cos(b)*w-1j*sin(b)*p@w@q.T
        assert nu(h)<=exp(b)*nu(w)+1.e-11
        us=[orth(4) for _ in range(4)]
        r=[u@Z@u.conj().T for u in us]
        pay=prob=0.
        for xl,yr,a0,b0 in product([0,1],repeat=4):
            k=(I+(-1)**a0*r[xl])/2
            l=(I+(-1)**b0*r[2+yr])/2
            out=k@h@l.T
            prob+=np.linalg.norm(out)**2/4
            pay+=nu(out)**2*float(z)**int((a0^b0)!=xl*yr)/4
        assert abs(prob-1)<1.e-10
        node=(9*pay+55*nu(h)**2)/64
        ratio=exp(-2*b)*node/(float(m)*nu(w)**2)
        largest=max(ratio,largest)
        assert ratio<=1+1.e-11
print("200 product and entangled inputs checked with a rank-one crossing term.")
print(f"Largest discounted node ratio in this sample {largest:.8f}.")
