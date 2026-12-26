"""R211. Exact cone tests, then independent floating-point quadratures."""
from fractions import Fraction as Q
from itertools import product
from math import pi, log, cosh, exp, sinh, asinh
import numpy as np
from scipy.integrate import quad
from scipy.special import kv

def g(x,y,c):
    return x[0]*y[0]-x[1]*y[1]-x[2]*y[2]-Q(x[3]*y[3],c*c)

def b(x,y,c):
    return g(x,y,c)/(c*g(x,x,c)**3)

def affinity(h,c,x,y,z):
    def m(i,j):
        return b(i,j,1)+h*b(i,j,c)
    return m(x,y)*m(y,z)*m(z,x)/(m(y,x)*m(z,y)*m(x,z))

e=(1,0,0,0)
anchors=[e,(2,1,0,0),(2,0,1,0),(2,0,0,1)]
c=2
tilt=(4,1,0,-3)
for i,j,k in product(anchors+[tilt],repeat=3):
    assert affinity(0,c,i,j,k)==1
    def r(x,y):
        return (x[0]+x[2]+2)*b(x,y,c)*(y[0]+y[3]+3)
    assert r(i,j)*r(j,k)*r(k,i)==r(i,k)*r(k,j)*r(j,i)
print('125 exact ordinary and 125 anisotropic triangles, including separable gains')
for h in [Q(0),Q(3,4),Q(-3,4),Q(-1,4)]:
    A=affinity(h,c,e,anchors[-1],tilt)
    assert (A==1)==(h==0)
    print('hidden weight %+5.2f   ratio %s   log ratio %+.7f' % (h,A,log(A)))
print('triple boost ratio',Q(1,1)/(1+(1-Q(1,c*c)))**4)

# Independent 3+1 shell integral. Angular quadrature at fixed radial momentum
# for a collinear tilt; all three masses are retained.
nodes,weights=np.polynomial.legendre.leggauss(40)
def direction(x,y,m):
    t,r=x
    def term(k):
        E=(k*k+m*m)**.5
        return pi*k*k/E*np.dot(weights,(E*y[0]-k*nodes*y[1])*np.exp(-t*E+r*k*nodes))
    return quad(term,0,np.inf,epsabs=2e-11,epsrel=2e-12)[0]
def theory(x,y,m):
    q=x[0]**2-x[1]**2
    return 2*pi*m*m*kv(2,m*q**.5)/q*(x[0]*y[0]-x[1]*y[1])
readings={}
rays=[(1.,0.),(1.3,.54),(1.1,-.67)]
for x,y in product(rays,repeat=2):
    acc=0
    for m in (.4,1.,2.3):
        v=direction(x,y,m)
        assert abs(v/theory(x,y,m)-1)<2e-11
        acc+=v
    readings[x,y]=acc
i,j,k=rays
assert abs(readings[i,j]*readings[j,k]*readings[k,i]/(readings[j,i]*readings[k,j]*readings[i,k])-1)<1e-10
print('27 massive-shell integrals versus Bessel K2 and mixed triangle OK')

# Unknown column gains. Construct an unknown drift and anisotropic form.
T=np.array([[1,.1,.05,-.1],[0,1,.12,.03],[.06,0,.8,.2],[0,0,0,1.1]])
G=T.T@np.diag([1.,-1.,-1.,-1.])@T
X=np.array(anchors,float)
q=np.diag(X@G@X.T)
assert np.all(q>0)
rows=np.array([.6,4.,3.,.5])/q**3
cols=np.array([5.,.9,.7,2.])
R=np.diag(rows)@X@G@X.T@np.diag(cols)
l=np.array([.1,.2,.3,.4])
extra=1.3*np.diag(rows)@X@G@X.T@l
corr=np.linalg.solve(R,extra)/l
assert max(abs(corr-1.3/cols))<1e-11
A=R@np.diag(corr)
D=A[0,:]/A[:,0]
Gi=np.linalg.inv(X)@np.diag(D)@A@np.linalg.inv(X.T)
assert max(abs((Gi/Gi[0,0]-G/G[0,0]).ravel()))<1e-11
print('unknown pulse, column and row gains: normalized 4x4 geometry recovered')
