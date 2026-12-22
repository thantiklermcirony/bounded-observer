"""One use of a binary channel, simulated at the level of density matrices.
Sign preparation and the final projection are outside the two laboratories.
"""
import numpy as np
from fractions import Fraction as F
from math import sqrt
from scipy.stats import binom
if not __debug__:raise RuntimeError('Enable assertions')
I=np.eye(2)
Z=np.diag([1.,-1.])
def vector(m,sign):
    return np.array([m,0.,0.,sign])/sqrt(m*m+1)
def run(m,e0,e1):
    U=np.array([[m,1],[1,-m]])/sqrt(m*m+1)
    assert np.linalg.norm(U.T@U-I)<1e-12
    # The identical instrument for both inputs. A resets to zero.
    K=[]
    for sent in range(2):
        A=np.array([[1,(-1)**sent],[0,0]])/sqrt(2.)
        for fail in range(2):
            error=[e0,e1][sent]
            B=U@(Z if (sent^fail) else I)
            K.append(sqrt(error if fail else 1-error)*np.kron(A,B))
    assert np.linalg.norm(sum(k.T@k for k in K)-np.eye(4))<1e-12
    ans=[]
    for sign in [1,-1]:
        v=vector(m,sign)
        P=np.outer(v,v)
        assert np.allclose(np.trace(P.reshape(2,2,2,2),axis1=0,axis2=2),
                           np.diag([m*m,1])/(m*m+1))
        rho=sum(k@P@k.T for k in K)
        ans.append(1-np.trace(P@rho))
    return ans
def formula(m,e):
    q=F(1,m*m+1)
    a=4*(1-q)**2*q
    return q+a*e,q+a*(1-e),F((m+1)**2,(m-1)**2)
def report(m,e):
    x,y,g=formula(m,e)
    print('m=%4d  error=%.4f   x=%.9f   y=%.9f   K^2*x=%.9f   margin=%.9g'%(m,e,x,y,g*x,y-g*x))
    return x,y,g
count=0
for m in range(2,32):
    for i in range(11):
        for j in range(11):
            e=F(i+j,20)
            x,y,g=formula(m,e)
            assert np.allclose(run(m,i/10,j/10),[float(x),float(y)],atol=1e-12,rtol=0)
            assert (y>g*x)==(3*m**4+2*m**2+1 < m**3*(m*m+1)*(1-2*e))
            if e==F(1,2):assert x==y
            count+=1
print(count,'matrix tests passed. Includes asymmetric decoding errors.')
for e in [F(0),F(1,10),F(1,5),F(1,2)]:
    report(5,e)
x,y,g=formula(5,F(1,10))
assert (x,y,g)==(F(463,8788),F(1463,8788),F(9,4))
for e in [F(2,5),F(49,100),F(499,1000)]:
    m=int(3/(1-2*e))+1
    u,v,k=report(m,e)
    assert v>k*u
N=12000
a,b=708,1848
p=.065
false=max(binom.cdf(a,N,p),binom.sf(b-1,N,float(g)*p))
miss=binom.sf(a,N,float(x))+binom.cdf(b-1,N,float(y))
print('fixed protocol m=5 error=1/10   trials per arm',N)
print('thresholds X <=',a,'and Y >=',b,'   null upper %.9f   miss upper %.9f'%(false,miss))
assert false<.009 and miss<.0012
# Control: if the device learns the sign it can return one input and locally
# invert the other by Z. If a spare reference is supplied, local swaps also suffice.
assert np.allclose(np.kron(Z,I)@vector(5,-1),vector(5,1))
print('Control with a supplied spare reference: x=0, y=%.9f'%(1-abs(vector(5,-1)@vector(5,1))**2))
