"""Check endpoint, commutants, first-order probe and two distinct quadratic forms."""
import numpy as np
from math import pi, sqrt
from numpy.linalg import eigh, norm, matrix_rank, eigvalsh
def dag(a):return a.conj().T
def test(x,y):
    assert norm(x-y)<1e-9
def expSkew(a,t):
    e,v=eigh(1j*a)
    return (v*np.exp(-1j*e*t))@dag(v)
def path(d):
    w=np.arange(1,d)
    A=np.diag(np.sqrt(w*(d-w)),1)*pi/2
    return A-A.T
def arrival(d):
    F=np.fliplr(np.diag((-1.)**np.arange(d)))
    test(expSkew(path(d),1),F)
    test(F@F,(-1)**(d-1)*np.eye(d))
    return F
def comm(k):return k*(k-1)//2
def soZ(k):return int(k==2)
def gram(M):
    return np.stack([x.ravel() for x in M])
def kernel(M):
    z=gram(M)
    a=np.hstack((z.real,z.imag))
    u,s,_=np.linalg.svd(a,full_matrices=False)
    return u[:,np.count_nonzero(s>1e-7):]
def sizes(F,cplx):
    d=len(F)
    B=[]
    for i in range(d):
        for j in range(i):
            L=np.zeros((d,d))
            L[i,j]=1
            B.append(L-L.T)
            if cplx:B.append(1j*(L+L.T))
        if cplx and i:
            P=np.zeros((d,d))
            P[0,0],P[i,i]=1,-1
            B.append(1j*P)
    ker=kernel([x@F-F@x for x in B])
    C=(ker.T@gram(B)).reshape(-1,d,d)
    Z=kernel([x@C-C@x for x in C])
    rank=matrix_rank((Z.T@gram(C)).reshape(d,d),tol=1e-8) if Z.shape[1]==1 else 0
    return len(C),Z.shape[1],int(rank)

print('Arrival commutant dimension / center dimension / central rank')
for d in range(2,13):
    F=arrival(d)
    m=d//2
    r,c=sizes(F,False),sizes(F,True)
    if d%2==0:
        assert r==(m*m,1,d)
    else:
        assert r==(comm(m)+comm(m+1),soZ(m)+soZ(m+1),2*int(m<=2))
    assert c==(m*m+(d-m)**2-1,1,d)
    print('d=%2d  real %s   complex %s'%(d,r,c))
def real(M):
    return np.block([[M.real,-M.imag],[M.imag,M.real]])
def central(x):return x-np.eye(len(x))*x.trace()/len(x)
def cost(x):return norm(x,'fro')**2/len(x)
rng=np.random.default_rng(913)
J=arrival(4)
V=np.eye(4)[:,:2]
S=np.column_stack((V,J@V))
test(S.T@S,np.eye(4))
test(S.T@J@S,real(1j*np.eye(2)))
f=arrival(3)
la,q=eigh(f)
test(la,np.array([-1.,-1.,1.]))
def loss(R,x):
    return norm(R@x)**2-abs(np.vdot(x,R@x))**2
def response(C,X,x):
    return (loss(C+X,x)-loss(C-X,x))/4
C3=q@central(np.diag([1j,1j,0]))@q.T
for _ in range(128):
    t,x,y,z=rng.normal(size=4)
    u=np.array([x,y,z])
    H=np.array([[t+z,x-1j*y],[x+1j*y,t-z]])
    X=S@real(1j*H)@S.T
    test(J@X,X@J)
    test(eigvalsh(J.T@X),np.repeat(t+np.array([-1,1])*norm(u),2))
    test(cost(X),t*t+u@u)
    v=rng.normal(size=4)
    v/=norm(v)
    a=(v+J@v)/sqrt(2)
    deriv=2*(a@v)*(a@X@v)
    test(deriv,(J@v)@X@v)
    test(response(J,X,v),(J@v)@X@v)
    Y=q@central(np.pad(1j*H,((0,1),(0,1))))@q.T
    test(Y@f,f@Y)
    test(cost(Y),2*t*t/9+2*(u@u)/3)
    p=rng.normal(size=2)+1j*rng.normal(size=2)
    p/=norm(p)
    arm=q@np.r_[p,0]
    ref=q[:,2]
    probe=(arm+ref)/sqrt(2)
    meas=(arm-1j*ref)/sqrt(2)
    slope=2*np.real(np.conj(np.vdot(meas,probe))*np.vdot(meas,Y@probe))
    val=np.vdot(p,H@p).real
    test(2*slope,val)
    wt=rng.random()
    vv=np.sqrt(wt)*arm+np.sqrt(1-wt)*ref
    test(response(C3,Y,vv),wt*(1-wt)*val)
    test(loss(C3,vv),wt*(1-wt))
    C5=np.zeros((5,5))
    C5[0,1],C5[1,0]=1,-1
    Z5=np.zeros((5,5))
    K=rng.normal(size=(3,3))
    Z5[2:,2:]=K-K.T
    vv=rng.normal(size=5)
    vv/=norm(vv)
    test(response(C5,Z5,vv),0)
print('128 joint checks of probe rates, ordered spectra and costs passed')
print('d=4 real costs (time, space) = (1,1)')
print('d=3 projective complex costs (time, space) = (2/9,2/3)')
print('d=5 real center fixes a three-dimensional subspace')
