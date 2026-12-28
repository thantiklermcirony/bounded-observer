"""R315. The three clock choices. Tests a proof, not an empirical sample."""
from math import pi, cos, comb, sqrt
from fractions import Fraction as F
import numpy as np

assert __debug__
X=np.array([[0,1],[1,0]],complex)
Y=np.array([[0,-1j],[1j,0]])
Z=np.diag([1.,-1.])
M=np.stack([X,Y,Z])
angles=np.array([2*pi/3,0.,-2*pi/3])
weights=np.exp(-1j*angles)
assert abs(weights.sum())<1e-14

# The analytic bound is sharp even for a classical bit.
achieved=(1+np.cos(angles-np.array([pi,0,pi])))/2
assert abs(achieved.mean()-5/6)<1e-15
print('Two-label optimal scores',*(format(x,'.2f') for x in achieved),'average 5/6.')
print('Three labels suffice for score one at each setting.')

rng=np.random.default_rng(315)
for _ in range(2048):
    s=rng.normal(size=(3,3))
    s/=np.linalg.norm(s,axis=1)[:,None]
    if rng.integers(2): s*=rng.random((3,1))
    messages=(np.eye(2)[None]+np.einsum("ra,aij->rij",s,M))/2
    v=weights@s
    A=np.einsum("r,rij->ij",weights,messages)
    actual=np.linalg.svd(A,compute_uv=False).sum()
    exact=sqrt((np.vdot(v,v).real+abs(v@v))/2)
    phi=-np.angle(v@v)/2
    coeff=(weights*np.exp(1j*phi)).real
    radial=np.linalg.norm(coeff@s)
    assert sum(abs(coeff))<2+1e-14
    assert abs(actual-exact)<1e-13 and abs(actual-radial)<1e-13
    assert .5+actual/6<=5/6+1e-14
print('2048 dimension-two checks passed, pure and mixed encodings.')

def pass_chance(p):
    return sum(comb(57,k)*p**k*(1-p)**(57-k) for k in range(54,58))
fp=pass_chance(F(5,6))
fn=1-pass_chance(F(99,100))
assert fp<F(9517,1000000) and fn<F(2591,1000000)
print('Threshold 54 of 57. False pass bound %.10f, miss bound %.10f.'%(float(fp),float(fn)))
