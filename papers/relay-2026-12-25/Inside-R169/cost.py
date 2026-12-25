"""Static pressure test for multiple polarizations. Numerical examples only."""
import numpy as np
from itertools import product
R=np.random.default_rng(93)
n=3
m=4
I=np.eye(m)
E=np.eye(n)
# A drifted ellipsoid on a non-orthogonal basis. Inputs to the test are endpoint
# costs at the axes and the values of their maximizing velocity on all axes.
Q=np.array([[4.,1.,-1.],[1.,3.,0.],[-1.,0.,2.]])
w=np.array([.25,-.125,.5])
F=Q-np.outer(w,w)
assert np.linalg.eigvalsh(F).min()>1
a=np.sqrt(np.diag(Q))+w
b=np.sqrt(np.diag(Q))-w
u=w+Q/np.sqrt(np.diag(Q))[:,None]
S=(a+b)[:,None]*u/2-np.outer(a,(a-b)/2)
assert np.allclose(S,F)
p=R.normal(size=(m,m))
K=p.T@p+I
def slopes(x,extra=None):
    B=(x@w)*K
    D=(x@F@x)*K
    if extra is not None:D=D+extra(x)
    return B,D
def speeds(x,extra=None):
    B,D=slopes(x,extra)
    c=np.linalg.solve(K,D)
    # y^2 K - 2y B - D = 0
    vals=np.sort(np.linalg.eigvalsh(np.linalg.cholesky(K).T@c@np.linalg.inv(np.linalg.cholesky(K).T)))
    return np.sqrt((x@w)**2+vals)
def defect(x,extra=None):
    _,d=slopes(x,extra)
    return np.trace(np.linalg.solve(K,d))-m*(x@F@x)
for _ in range(100):
    t=R.normal(size=n)
    v=w+Q@t/np.sqrt(t@Q@t)
    x=R.normal(size=n)
    B,D=slopes(x)
    assert np.linalg.eigvalsh(D+2*(x@v)*B-(x@v)**2*K).min()>-1e-10
    assert np.allclose(speeds(x),np.sqrt(x@Q@x))
print('100 examples. Common oblique form and drift recovered from the supporting velocities.')
print('Covariant stiffness',S.tolist())
# Third direction missing from the experiment. Still admissible for the full ellipsoid.
extra=lambda x:(x[2]**2)*np.diag([2.,0,0,0])
assert max(abs(defect(e,extra)) for e in E[:2])<1e-10
assert defect(E[2],extra)>.01
print('Unseen third-axis trace excess %.6f'%defect(E[2],extra))
# Choose a shear hidden from all axes if only the discrete orientations are checked.
shear=lambda x:x[0]*x[1]*np.diag([1.,0,0,0])
assert max(abs(defect(e,shear)) for e in E)<1e-10
x=E[0]-.1*E[1]
B,D=slopes(x,shear)
v=x@u[0]
assert np.linalg.eigvalsh(D+2*v*B-v*v*K).min()<0
print('Checking axis costs alone misses a shear. A nearby tilted cost is negative.')
# Log-volume comparison in whitened variables, plus oscillator energies in rest coordinates.
for j,i in product(range(10),range(n)):
    h=R.normal(size=m)
    P=np.outer(h,h)*j/10
    ratio=np.linalg.det(I+P)
    assert ratio>1-1e-8 and abs(ratio-(1+h@h*j/10))<1e-8
    assert (j==0)==bool(abs(ratio-1)<1e-8)
print('30 whitened volume comparisons. Nonzero rank-one extras increase the determinant.')
print('PASS. Constructed data only.')
