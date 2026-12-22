"""Check rotation conventions and conditional binomial error bounds."""
from fractions import Fraction as F
from math import atan,sin,cos,sqrt
import numpy as np
from scipy.stats import binom
if not __debug__:raise RuntimeError('Enable assertions')
t=atan(1/5)
R=np.array([[cos(t),-sin(t)],[sin(t),cos(t)]])
Z=np.diag([1.,-1.])
C=np.eye(4)[[0,1,3,2]]
assert np.allclose(R@Z,np.array([[5,1],[1,-5]])/sqrt(26))
for s in (1,-1):
    T=np.kron(np.diag([1.,s]),np.eye(2))@C@np.kron(R,np.eye(2))
    assert np.allclose(T[:,0],np.array([5,0,0,s])/sqrt(26))
    assert np.allclose(T.T@T,np.eye(4))
print('Preparation, correction and inverse rotations checked for both signs.')
N=12000
for d,u,fa,miss in [(0,.065,.00876,.00119),(.001,.06384,.015,.00540),(.002,.063,.0398,.0197)]:
    l=binom.cdf(708,N,u)
    r=binom.sf(1847,N,2.25*u+3.25*d)
    m=binom.sf(708,N,463/8788+d)+binom.cdf(1847,N,1463/8788-d)
    print('budget %.3f   split %.5f   null <= %.9f   miss <= %.9f'%(d,u,max(l,r),m))
    assert max(l,r)<fa and m<miss
print('These conditional numbers require independent trials and externally established tolerances.')
