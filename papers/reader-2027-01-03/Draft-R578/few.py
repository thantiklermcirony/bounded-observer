"""Tilt bounds. Python 3.11 with NumPy, no external data."""
import numpy as np
from fractions import Fraction as F
if not __debug__:
    raise RuntimeError("Enable assertions")
def near(a,b,eps=1e-11):
    assert np.max(abs(np.asarray(a)-b))<eps,(a,b)
def response(s,B,M):
    Y=np.eye(len(B))-s*B
    assert np.min(np.linalg.eigvalsh(Y))>0
    L=np.linalg.solve(Y,M)
    return np.linalg.det(Y)**(2/len(B))*np.trace(L@L).real/np.trace(M@M).real
t=9*((4/3)**(2/3)-1)/11
B=np.diag([-1,0,1])
M=np.diag(np.sqrt([t/2,1-t,t/2]))
for s in [-.5,0,.5]:
    near(response(s,B,M),1)
assert np.linalg.norm(B@M+M@B)>0
print('Three eigenvalues, opposite tilts. Outer weight %.12f, R(1/4) %.12f'%(t,response(.25,B,M)))
assert abs(response(.25,B,M)-1)>1e-4
# Match all Taylor coefficients through order five with k=4.
u=(43-24*np.sqrt(3))/11
t=(1-5*u)/(6*(1-u))
assert 0<t<1 and 0<u<1
from math import comb
central=lambda j:F(comb(2*j,j),4**j)
for j in range(4):
    H=(2*j+1)*(t+(1-t)*u**j)
    target=sum(float(central(h)*central(j-h))*u**h for h in range(j+1))
    if j<3:near(H,target)
    else:assert abs(H-target)>.01
    print('Four eigenvalues. Coefficient H-target at degree %d = %.10f'%(2*j,H-target))
# k=3: any two given additional tilt locations, not just opposite.
# Endpoints fixed at -1,+1, middle x. Center before evaluating.
def nodes(x,st):
    b=np.array([-1.,x,1.])
    b=.4*(b-b.mean())
    y=1-np.outer(st,b)
    T=np.prod(y,axis=1)**(-2/3)
    return b,np.linalg.solve(1/y**2,T)
for ss in [[0,-.8,.4],[0,.25,.9],[0,-.9,-.35]]:
    def grid(x):
        b,w=nodes(x,ss)
        return np.min(w)
    candidates=[(grid(x),x) for x in np.linspace(-.9,.9,181)]
    _,x=max(candidates)
    b,w=nodes(x,ss)
    assert min(w)>0 and abs(sum(w)-1)<1e-10
    for s in ss:near(response(s,np.diag(b),np.diag(np.sqrt(w))),1)
    print('Exact-design numerical check. Tilts',ss,'minimum weight %.7f'%min(w))
# Verify generic exterior derivative count using direct homogeneous formulas.
from numpy.polynomial import Polynomial as Poly
rng=np.random.default_rng(578)
checked=0
for k in range(2,8):
    for _ in range(24):
        mult=rng.integers(1,4,size=k)
        lam=np.linspace(-1.,1.,k)+rng.uniform(-.08,.08,k)
        lam-=np.average(lam,weights=mult)
        if np.min(abs(lam))<.01:continue
        roots=sorted(1/lam)
        p=[Poly([1.,-a]) for a in lam]
        def product(ps):
            P=Poly([1.])
            for q in ps:P=P*q
            return P
        P=product(p)
        blocks=[product(p[:i]+p[i+1:]) for i in range(k)]
        M=rng.normal(size=(k,k))+1j*rng.normal(size=(k,k))
        M+=M.conj().T
        W=abs(M)**2
        W/=W.sum()
        N=sum(blocks[i]*blocks[j]*W[i,j] for i in range(k) for j in range(k))
        A=P*N.deriv()-N*sum((2-2*mult[i]/mult.sum())*blocks[i]*p[i].deriv() for i in range(k))
        assert sum(abs(A.coef[3*k-3:]))<1e-9
        A=Poly(A.coef[:3*k-3])
        z=A.roots()
        real=[v.real for v in z if abs(v.imag)<1e-7]
        lo=max(x for x in roots if x<0)
        hi=min(x for x in roots if x>0)
        assert len([v for v in real if v<lo or v>hi])>=k-1
        assert len([v for v in z if lo<v.real<hi and abs(v.imag)<1e-7])<=2*k-3
        checked+=1
print('Sampled derivative polynomials with exterior extrema and interior bound:',checked)
B=np.diag([-2.,-2.,2.,2.])
X=rng.normal(size=(2,2))+1j*rng.normal(size=(2,2))
O=np.zeros_like(X)
M=np.block([[O,X],[X.conj().T,O]])
for s in np.linspace(-.45,.45,29):near(response(s,B,M),1)
print('Matched opposite blocks. All 29 settings passed.')
