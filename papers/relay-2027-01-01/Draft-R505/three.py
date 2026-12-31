"""Synthetic three-carrier checks. No apparatus data."""
from itertools import product
import numpy as np
rng=np.random.default_rng(990505)
I=np.eye(2)
X=I[::-1].copy()
Z=np.diag([1.,-1.])
R=X@Z
A=[I,X,Z,R]
labels=np.array(list(product(range(4),repeat=3)))
words=np.array([np.kron(np.kron(A[i],A[j]),A[k]) for i,j,k in labels])
pairs=[(0,1),(0,2),(1,2)]
bits=((labels==1)|(labels==2)).astype(float)
flip=np.array([0.,.5,.5,1.])[labels]
def check(x,y):
    np.testing.assert_allclose(x,y,atol=1e-10,rtol=1e-10)
def op(i,v):
    return words[[16,4,1][i]*v]
def change(a,b):
    return (1-np.sum((a@b)*(b@a))/8)/2
def bounds(w):
    p=w@bits
    m=[w@abs(bits[:,i]-bits[:,j]) for i,j in pairs]
    f=np.array([w@(flip[:,i]*flip[:,j]) for i,j in pairs])
    r=[w@(bits[:,i]*bits[:,j]) for i,j in pairs]
    e=(m[0]+m[1]-m[2])/2
    check(p[0],e+r[0]+r[1]-r[2])
    assert e-4*f[2]-1e-12 <= p[0] <= e+4*(f[0]+f[1])+1e-12
    return p,m,f,e
flat=words.reshape(64,-1)
check(flat@flat.T,8*np.eye(64))
for n,u in enumerate(words):
    p,m,f,e=bounds(np.eye(64)[n])
    for h,(i,j) in enumerate(pairs):
        check(change(u,op(i,3)@op(j,3)),m[h])
        hits=[change(u,op(i,x))*change(u,op(j,y)) for x,y in product((1,2),repeat=2)]
        check(np.mean(hits),f[h])
print("All 64 error words and 768 double-flip settings checked.")
for _ in range(32):
    K=np.linalg.qr(rng.normal(size=(40,8)))[0].reshape(5,8,8)
    w=((K.reshape(5,-1)@flat.T/8)**2).sum(axis=0)
    check(w.sum(),1)
    p,m,f,e=bounds(w)
    def apply(x):
        return sum(k@x@k.T for k in K)
    for i in range(3):
        L=op(i,3)
        check(np.sum(L*apply(L))/8,1-2*p[i])
    raw=rng.normal(size=(8,8))
    st=raw@raw.T
    for h,(i,j) in enumerate(pairs):
        L=op(i,3)@op(j,3)
        for s in [-1,1]:
            P=(np.eye(8)+s*L)/2
            post=P@st@P
            post/=np.trace(post)
            twirl=sum(q.T@apply(q@post@q.T)@q for q in words)/64
            check(twirl,sum(a*q@post@q.T for a,q in zip(w,words)))
            check((1-s*np.trace(L@twirl))/2,m[h])
print("32 joint channels, 192 explicit masked comparisons from correlated inputs.")
def rival(s):
    w=np.where(bits[:,0]==s,1/32,0.)
    p,m,f,e=bounds(w)
    check(m,[.5]*3)
    check(f,[.25]*3)
    J=np.array([sum(a*q@v@q.T for a,q in zip(w,words)) for v in words])
    check(J[0],np.eye(8))
    check(J[48],(1-2*s)*op(0,3))
    check(np.delete(J,[0,48],axis=0),0.)
    return J
a,b=rival(0),rival(1)
sym=(labels==3).sum(axis=1)%2==0
assert sym.sum()==36
check(a[sym],b[sym])
print("Two distinct jump laws agree on all 36 symmetric basis elements.")
slopes=np.array([.25,.5,.75])
for t in 2.**(-np.arange(1,15)):
    w=np.zeros(64)
    for b in product((0,1),repeat=3):
        w[16*b[0]+4*b[1]+b[2]]=np.prod(np.where(b,t*slopes,1-t*slopes))
    p,m,f,e=bounds(w)
    check(4*f/t**2,[.125,.1875,.375])
    check((e-p[0])/t**2,.0625)
print("14 decreasing durations. The three comparisons isolate the linear rate.")
