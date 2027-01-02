"""Two-body matrix element and the finite-box tuning of a resonant transition."""
from fractions import Fraction as F
from math import isqrt
import numpy as np

S=10**24
def bound(x):
    q=isqrt(x.numerator*S*S//x.denominator)
    return F(q,S),F(q+1,S)
def E(p,eta,sign):
    r=9+eta**2
    avg=p**2+169+r
    R=bound(169*r+eta**2*p*p)
    l,u=sorted(avg+2*sign*x for x in R)
    return bound(l)[0],bound(u)[1]
def cost(s,eta):
    a,b=E(88-2*s,eta,1)
    c,d=E(s,eta,-1)
    x,y=E(88,eta,1)
    return a+2*c-y,b+2*d-x
def bracket(fn,lo,hi):
    assert fn(lo)[0]>0 and fn(hi)[1]<0
    for j in range(36):
        mid=(lo+hi)/2
        x,y=fn(mid)
        assert x>0 or y<0
        if x>0:lo=mid
        else:hi=mid
    assert hi-lo<F(1,10**12)
    return lo,hi

a,b=F(2129,100),F(213,10)
p,q=88-2*b,88-2*a
assert 169*25+16*b*b<108**2 and 169*25+16*q*q<194**2
assert a*a+194-2*108>F(207,10)**2 and q*q+194+2*194<52**2
vminus=b*(1-F(16,108))/F(207,10)
vplus=p*(1+F(16,194))/52
assert 2*(vminus-vplus)<-F(13,100)
print("Bound on slope of continuum margin < -0.13")
sl,sr=bracket(lambda s:cost(s,F(4)),a,b)
el,er=bracket(lambda e:cost(F(22),e),F(39,10),F(394,100))
print("Continuum s positive and negative endpoints",sl,sr)
print("Integer box eta positive and negative endpoints",el,er)
print("Integer box eta approximately %.10f"%float(el))
I=np.eye(2)
Z=np.diag([1.,-1.])
X=np.array([[0.,1.],[1.,0.]])
def vec(p,spin,j,eta):
    W,V=np.linalg.eigh(np.kron(Z,13*I+3*Z)+eta*np.kron(I,X)+p*spin*np.kron(X,I))
    spinor=np.array([1,0] if spin==1 else [0,1])
    full=np.einsum("ac,b->abc",V[:,j].reshape(2,2),spinor).ravel()
    return W[j],full
def test(s,eta):
    ei,u=vec(88,1,3,eta)
    eo,v=vec(88-2*s,1,3,eta)
    eh,w=vec(-s,-1,1,eta)
    ep,z=vec(s,-1,2,eta)
    assert abs(ei+eh-eo-ep)<1e-10
    assert abs(u@z)+abs(w@v)<1e-12
    direct=(v@u)*(z@w)
    swap=(v@w)*(z@u)
    R=np.sqrt(169*(9+eta**2)+eta**2*s*s)
    target=13*3*s/(R*ep)
    assert abs(abs(z@w)-target)<1e-12
    assert abs(direct-swap)>0.3
    # Direct check by action on a two-particle exterior basis for the four momenta.
    # Only two-to-two replacements with those same momenta can link the determinants.
    v1=np.outer(v,z)
    two_in=np.outer(u,w)-np.outer(w,u)
    assert abs((v1*two_in).sum()-(direct-swap))<1e-13
    print("Absolute carrier and pair overlaps %.9f %.9f, squared matrix factor %.9f"%
          (abs(v@u),abs(z@w),(direct-swap)**2))
test(float(sl),4.)
test(22.,float(el))
