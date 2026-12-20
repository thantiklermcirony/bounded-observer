"""Finite tests on one plane, exact fractions, c=1."""
from fractions import Fraction as F
from math import prod,comb
from JointLaw import reduce_rows

def det(p,q):
    return p[0]*q[1]-p[1]*q[0]
def times(t,p):
    return (t*p[0],t*p[1])
def plus(p,q):
    return p[0]+q[0],p[1]+q[1]
def flip(v,Y):
    a,b=Y
    return times(1/(1-v*v),((1+v*v)*a-2*v*b,2*v*a-(1+v*v)*b))
def norm(p):
    return p[0]*p[0]-p[1]*p[1]
def minor(p):
    return (p[0]**2-F(25,16)*p[1]**2)**3
def weights(A,Z):
    return [prod(det(Z,y)/det(x,y) for j,y in enumerate(A) if i!=j) for i,x in enumerate(A)]
def maxrank(p):
    k=(p[0],-p[1],F(0),F(0))
    v=(p[0],p[1],F(0),F(0))
    sg=(1,-1,-1,-1)
    return len(reduce_rows({j:(sg[i]*norm(p) if i==j else 0)-v[i]*v[j]
                             for j in range(4)} for i in range(4)))

Z=(F(1),F(0))
assert maxrank(Z)==3 and maxrank((F(1),F(1)))==1
V=[F(i,5) for i in range(-3,4)]
A=(F(3,5),F(-5,7))
C=[(-1)**j*comb(6,j) for j in range(7)]
assert sum(map(abs,C))==64
for s in (F(4,5),F(5,4),F(101,100),F(1001,1000)):
    Y=(s,F(1))
    K=[flip(v,Y) for v in V]
    assert all(norm(p)==norm(Y) for p in K)
    assert all(norm((s*(r-3),F(r+3)))<0 for r in range(1,8))
    W=weights(K,Z)
    for h in range(7):
        f=lambda y:y[0]**h*y[1]**(6-h)
        assert sum(w*f(k) for w,k in zip(W,K))==f(Z)
    for k in K:
        err=[minor(plus(times(i,k),A)) for i in range(1,8)]
        assert sum(c*x for c,x in zip(C,err))==720*minor(k)
    assert sum(w*minor(k) for w,k in zip(W,K))==minor(Z)==1
    print('Phase speed',s,'sum of absolute weights %.6g, minimum max residual %.6g'%
          (float(sum(map(abs,W))),float(F(45,4)/sum(map(abs,W)))))
for s in (1,-1):
    K=[flip(v,(F(1),F(s))) for v in V]
    assert all(det(K[0],k)==0 and maxrank(k)==1 for k in K)
def rotate(x):
    return -x[1],x[0],x[2]
for p in [(2,3,1),(1,0,-2),(0,5,7)]:
    z=tuple(x-y for x,y in zip(p,rotate(rotate(p))))
    assert z[2]==0 and det(z,rotate(z))>0
print('Two null orbits collapse. Three polarization planes checked. No physical measurements.')
