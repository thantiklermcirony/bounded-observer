"""Exact rational tests of the two wedges and their counterexamples. No data."""
from fractions import Fraction as F
from itertools import permutations
import random
import numpy as np

rng = random.Random(203)
def mat(a): return np.array(a, dtype=object)
def draw(pos=False): return F(rng.randint(1 if pos else -9,9),rng.randint(1,8))
def diag(q): return np.diag(mat(q))
def shear(t): return mat([[1,t*t,2*t,0],[0,1,0,0],[0,t,1,0],[0,0,0,1]])
def dil(t): return diag([t,1/t,1,1])
def det(x):
    if len(x)==1: return x[0,0]
    return sum((-1)**j*x[0,j]*det(np.delete(x[1:],j,axis=1)) for j in range(len(x)))
def boost(i,j,t,ray,ell):
    return (np.eye(4,dtype=object)+(t-1)*np.outer(ray[i],ell[j])/(ell[j]@ray[i])
            +(1/t-1)*np.outer(ray[j],ell[i])/(ell[i]@ray[j]))
def ok(a,b): assert np.array_equal(a,b)
def test(r,s,t): return (t-1)*r+(1/t-1)*s

flip=diag([1,1,-1,-1])
other=mat([[1,4,-4,0],[0,1,0,0],[0,2,-1,0],[0,0,0,-1]])
ok(other@flip,shear(F(2)))
for _ in range(80):
    k,h,t,w=draw(True),draw(True),draw(),draw(True)
    Q=mat([[0,F(1,2),0,0],[F(1,2),0,0,0],[0,0,-1,0],[0,0,0,-k]])
    M=np.eye(4,dtype=object)
    inv=M.copy()
    for step in range(16):
        i,j=rng.sample(range(4),2)
        d=F(rng.randint(-2,2))
        M[i]+=d*M[j]
        inv[:,j]-=d*inv[:,i]
    assert det(M)==1
    ok(M@inv,np.eye(4,dtype=object))
    ray=mat([[1,0,0,0],[0,1,0,0],[1,1,1,0],[t*t+k*w*w,1,t,w]])
    ob=diag([draw(True) for i in range(4)])@ray@M.T
    ell=diag([draw(True) for i in range(4)])@ray@Q@inv
    L=ell@ob.T
    A=diag([F(1)]+[L[0,i]/L[i,0] for i in range(1,4)])@L
    ok(A,A.T)
    assert all(A[i,i]==0 for i in range(4))
    u,v,w=A[0,1]*A[2,3],A[0,2]*A[1,3],A[0,3]*A[1,2]
    assert det(A)==(u-v-w)**2-4*v*w<0
    for i,j in permutations(range(4),2):
        B=boost(i,j,h,ob,ell)
        Q1=inv.T@Q@inv
        ok(B.T@Q1@B,Q1)
        assert L[i,j]>0
        for m in set(range(4))-{i,j}:
            r=L[m,i]*L[j,m]/L[j,i]
            s=L[m,j]*L[i,m]/L[i,j]
            assert r==s
            assert ell[m]@B@ob[m]==test(r,s,h)>=0
    for S in (flip,other,dil(h),shear(t)):
        ok(S.T@Q@S,Q)
    ok(dil(h)@other@flip@dil(1/h),shear(2*h))
    x,y,z,w=draw(),draw(True),draw(),draw()
    ok(dil(y)@shear(-z/y)@mat([x,y,z,w]),mat([x*y-z*z,1,0,w]))
    x,w=draw(True),draw(True)
    assert x*(k*w*w/(x+1))<k*w*w
print('80 oblique bases, 960 dilation identities, 1920 ordered triangle tests, all exact.')
for _ in range(1000):
    r,s,t=draw(True),draw(True),1+draw(True)
    eps=max(0,-test(r,s,t),-test(s,r,t))
    assert (t*t-1)*abs(r-s)<=(t-1)**2*(r+s)+2*t*eps
    if r!=s:
        a,b=sorted([r,s])
        assert test(a,b,(a+b)/(2*a))<0
print('1000 exact reciprocal error bounds. Unequal pairs have a negative witness.')
for a in [F(1),F(2),F(3)]:
    G=mat([[0,a,1,1],[a,0,1,1],[1,1,0,a],[1,1,a,0]])
    for vec0,eig in [([1,1,1,1],a+2),([1,1,-1,-1],a-2),([1,-1,0,0],-a),([0,0,1,-1],-a)]:
        ok(G@mat(vec0),eig*mat(vec0))
    assert det(G)==a*a*(a*a-4)
    print(f'Four directions with entries {a},1,1,1,1,{a}, determinant {det(G)}.')
for n in range(2,1002):
    u=F(n-1,n)
    v=1+u
    assert 1+n*n < (v*n)**2
    assert 1+4*n*n > (v*n)**2
    assert u*u/4+1 > u*u+F(1,4)
    assert (1/u)**2/4+1 < (1/u)**2+F(1,4)
print('1000 speed comparisons with a fast propagation cone and a negative slow reading.')
print('Crossed sections switch active constraints on the two sides of the diagonal.')

# Step section 3, model mass = 1 and momentum = 3/4.
p0,pz=F(5,4),F(3,4)
assert p0*p0-pz*pz == 1
pstep=(p0-2*pz)/20
assert pstep==-F(1,80)
n=next(n for n in range(102) if p0+n*pstep<0)
assert n==101
# Step section 4. Both forward tests pass on both generating pairs of rays.
g=mat([[F(21,20),0],[F(1,10),F(1,2)]])
gi=mat([[F(20,21),0],[-F(4,21),2]])
ok(g@gi,np.eye(2,dtype=object))
for speed in [1,2]:
    for side in [-1,1]:
        t,z=g@mat([1,speed*side])
        assert abs(z)<=speed*t
t,z=gi@mat([1,2])
assert abs(z)>2*t
print('Finite witness: first strictly negative step',n)
print('Both forward tests passed. Inverse causal test failed on (1,2).')
