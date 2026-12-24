"""Small exact countermodels and grid capacity."""
import sympy as sp
from itertools import product
import numpy as np
x,y,z,k,w,t=sp.symbols("x y z k w t", real=True)
def b(a,m):return a**4-m**4-4*m**3*(a-m)
m=(x+y)/2
assert sp.expand((b(x,z)+b(y,z))/2-b(m,z)-(b(x,w)+b(y,w))/2+b(m,w))==0
q=sp.Rational
assert b(0,q(1,2))==q(3,16) and b(1,q(1,2))==q(11,16)
f=lambda t:t-t**4
print("Quartic actual",f(q(1,4)),"quadratic prediction",4*f(q(1,2))*q(3,16))
# k stands for a fixed indicator of the output being zero
def edge(a,z):return (a-z)**2+k*a
assert sp.expand((edge(x,z)+edge(y,z))/2-edge(m,z)-(x-y)**2/4)==0
print("Affine boundary overhead cancels at fixed target.")
u=sp.symbols('u0:9')
r=[u[i+4]-u[i]-2*(u[i+3]-u[i+1]) for i in range(5)]
assert sp.expand(sum(a*b for a,b in zip([3,6,4,2,1],r))-8*u[2]+3*u[0]+6*u[4]-u[8])==0
print("Nine-point interpolation identity passed.")
for n in [2,3,5,8,16,33]:
    # Costs in units of 1/(n-1)^2. Optimize over all output records for each pair.
    C=(np.arange(n)[:,None]-np.arange(n)[None,:])**2
    gap=(2*C[None,None,:,:]-C[:,None,None,:]-C[None,:,None,:])
    e=np.ptp(gap,axis=3)
    assert e.min(axis=2).max()==2*(n-1)
    assert np.diag(C).sum()==0
    print('N=%2d  optimal maximal comparison error %.8f'%(n,1/(n-1)))
for d,n in [(2,5),(3,3),(5,2)]:
    X=np.array(list(product(range(n),repeat=d)))
    C=((X[:,None]-X[None,:])**2).sum(axis=-1)
    S=C-C[:,:1]
    assert np.linalg.matrix_rank(S-S[:1])==d
    # Verify the comparison error for all rounded midpoints.
    e=0
    for i,p in enumerate(X):
        mid=(p+X)//2
        test=2*((mid[:,None]-X[None,:])**2).sum(axis=-1)-C-C[i]
        e=max(e,np.ptp(test,axis=1).max())
    assert e==2*d*(n-1)
    print('independent differences',d,' number of labels',len(X),' error',e/(2*(n-1)**2))
# Smallest-gap bound using exactly four equally weighted paths incl repetitions.
for U in (np.arange(3),np.arange(4),np.arange(7)):
    C=(U[:,None]-U[None,:])**2
    D=2*np.min(C[:,None,:]+C[None,:,:],axis=2)
    worst=0
    for i,j,k in product(U,repeat=3):
        labels=np.array([i,j,k,k])
        V4=int(C[labels].sum(axis=0).min())
        F32=int(D[np.ix_(labels,labels)].sum())
        worst=max(worst,abs(8*V4-F32))
    assert worst>=2*min(D[D>0])
    print('N',len(U),'worst quarter test residual',worst/32)
