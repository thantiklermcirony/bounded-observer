"""Tests of Curvature.md in the trace-orthonormal symmetric basis. No data fit."""
import numpy as np
I=np.eye(3)
rng=np.random.default_rng(213701)
tr=np.trace
def sym():
    a=rng.normal(size=(3,3))
    return (a+a.T)/2
def cross(a,b):
    return (a@b+b@a-tr(a)*b-tr(b)*a+(tr(a)*tr(b)-tr(a@b))*I)/2
def Qd(u):
    return 2*u-tr(u)*I
def coords(u):
    return np.array([(u*b).sum() for b in basis])
def C(u):
    return np.column_stack([coords(cross(u,b)) for b in basis])
def rank(m):
    return int(np.linalg.matrix_rank(m,tol=1e-9))
basis=[np.outer(v,v) for v in I]
basis.extend([(np.outer(u,v)+np.outer(v,u))/np.sqrt(2) for i,u in enumerate(I) for v in I[i+1:]])
assert np.allclose(np.array([coords(b) for b in basis]),np.eye(6))
for r,k in [(1,3),(2,2),(3,0)]:
    for _ in range(50):
        R=np.linalg.qr(rng.normal(size=(3,3)))[0]
        z=R@np.diag([2.,-1.5,.25][:r]+[0.]*(3-r))@R.T
        assert 6-rank(C(z))==k
    print('rank of Z',r,'nullity of C(Z)',k,'(50 rotated cases)')
def equations(L):
    return np.concatenate([C(v)@L[:,i]-C(u)@L[:,j]
        for i,u in enumerate(basis) for j,v in enumerate(basis) if i<j])
eq=np.column_stack([equations(t.reshape(6,6)) for t in np.eye(36)])
assert rank(eq)==35 and np.linalg.norm(equations(np.eye(6)))<1e-12
print('equations on L in section 5: rank 35 of 36. Identity spans solution space.')
def Ysym(n,K):
    a=K@n
    r=(np.outer(n,a)+np.outer(a,n)-(n@n)*K-tr(K)*np.outer(n,n))/2
    return r-tr(r)*I/2
def diff(f,x,d,e=1e-5):
    return (f(x+e*d)-f(x-e*d))/(2*e)
bad=[]
for _ in range(100):
    n=rng.normal(size=3)
    n/=np.linalg.norm(n)
    x,y,k,u,d=[sym() for j in range(5)]
    w=Ysym(n,k)
    assert np.linalg.norm(w@n)<1e-12
    assert abs((d*w).sum()-n@cross(d,k)@n)<1e-12
    beta=rng.uniform(.3,2)
    c=rng.choice([-1,1])*rng.uniform(.8,3)
    s,l=rng.uniform(-1,1,size=2)
    def gradients(pair,eta):
        X,Y=pair
        a=(2*beta/c)*Qd(X+s*Y)+l*I
        return np.stack([a,s*a+c*I+2*eta*Y])
    def flux(U,W,eta=0):
        pair,tan=np.stack([x,y]),np.stack([U,W])
        A,D=gradients(pair,eta)
        dA,dD=diff(lambda p:gradients(p,eta),pair,tan)
        return cross(D,dA)-cross(A,dD)
    assert np.max(abs(flux(u,w)+2*beta*(u+s*w)))<1e-7
    assert abs(n@flux(0*u,w)@n)<1e-7
    bad.append(np.linalg.norm(flux(u,0*w,.13)+2*beta*u))
assert min(bad)>1e-6
print('100 general cases: Ricci symbol, transversality and both flux tests pass.')
print('Adding 0.13 tr(Y^2) fails the momentum identity in all 100 samples.')
# A(Y)=2 sqrt(det Y) Y^-1. For X-linear F=A(Y):X this passes the momentum test.
def lin(pair):
    X,Y=pair
    R=np.linalg.inv(Y)
    s=np.sqrt(np.linalg.det(Y))
    return np.stack([2*s*R,s*(tr(R@X)*R-2*R@X@R)])
def linearflux(X,Y,U,W):
    xy=np.stack([X,Y])
    A,D=lin(xy)
    a,d=diff(lin,xy,np.stack([U,W]))
    return cross(D,a)-cross(A,d)
for _ in range(50):
    z=sym()
    X,U=sym(),sym()
    assert np.linalg.norm(linearflux(X,I+z@z,U,0*U)+2*U)<1e-7
W=np.array([[0.,1,0],[1,0,0],[0,0,0]])
value=linearflux(W,I,0*W,W)[2,2]
assert abs(value+8)<1e-7
print('Linear competitor: 50 momentum tests pass. Transverse scalar %.6f (required 0).'%value)
