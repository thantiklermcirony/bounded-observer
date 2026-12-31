"""Real matrix checks of source, parity readout and local dynamics. Synthetic."""
import numpy as np
from scipy.linalg import expm
from itertools import product

rng=np.random.default_rng(504)
I=np.eye(2)
X=np.array([[0.,1.],[1.,0.]])
Z=np.diag([1.,-1.])
R=X@Z
kron=np.kron
W=kron(R,R)


def check(a,b):
    np.testing.assert_allclose(a,b,atol=2e-10,rtol=0,equal_nan=False)


def state(t):
    return (np.eye(4)+t*W)/4


def sandwich(x,z,rho):
    i=np.eye(len(z))
    corr=0
    for a,b,c in product((1,-1),repeat=3):
        op=(i+c*z)@(i+b*x)@(i+a*z)/8
        corr+=a*c*np.trace(op@rho@op.T)
    h=x@z+z@x
    check(4*corr,np.trace(rho@h.T@h))
    return corr


def parity(sign):
    # Unknown orthogonal extension on the nonblank input.
    U=np.zeros((4,4))
    U[0,0],U[3,2]=1,sign
    U[np.ix_([1,2],[1,3])]=np.linalg.qr(rng.normal(size=(2,2)))[0]
    check(U.T@U,np.eye(4))
    even=U@kron(I,(I+Z)/2)@U.T
    odd=np.eye(4)-even
    H=sign*U@kron(X,I)@U.T
    flip=kron(X,I)
    check(even@H@even-odd@flip@H@flip@odd,W)
    plus=U@np.array([1,0,1,0])/np.sqrt(2)
    check(plus@W@plus,sign)


def test(ks,t):
    d=len(ks[0])
    j=kron(R,np.eye(d//2))
    w=kron(j,R)
    m=np.eye(d)
    check(sum(k.T@k for k in ks),m)
    even=[(k-j@k@j)/2 for k in ks]
    odd=[(k+j@k@j)/2 for k in ks]
    q=sum(k.T@k for k in odd)
    check(q+sum(k.T@k for k in even),m)
    C=sum(np.trace(j.T@k.T@j@k) for k in ks)/d
    check(1-C,2*np.trace(q)/d)
    check(2*(1-C),sum(np.linalg.norm(k@j-j@k)**2 for k in ks)/d)
    check(j@q,q@j)
    lam=np.linalg.eigvalsh(q)
    check(lam[::2],lam[1::2])
    assert lam[-1]<=min(1,d*(1-C)/4)+1e-10
    # Compare the joint value with the pair of local readings after regrouping.
    big=[kron(k,I) for k in ks]
    for a in (-1,1):
        inp=(np.eye(2*d)+a*t*w)/(2*d)
        out=sum(k@inp@k.T for k in big)
        check(np.trace(out),1)
        pair=kron(out,state(t))
        check(np.trace(kron(w,W)@pair),a*t*t*C)
        perm=pair.reshape(d,2,2,2,d,2,2,2).transpose(0,2,1,3,4,6,5,7).reshape(8*d,8*d)
        check(np.trace(perm@kron(kron(j,R),W)),a*t*t*C)
    return C


def lie(n):
    j=kron(R,np.eye(n))
    g=rng.normal(size=j.shape)
    g=(g-g.T)/2
    ks=[rng.normal(size=j.shape) for _ in range(3)]
    def rate(a,klist):
        return a@g-g@a+sum(2*k.T@a@k-k.T@k@a-a@k.T@k for k in klist)
    for jumps in (ks,[(k-j@k@j)/2 for k in ks]):
        l=rate(j,jumps)
        a=sum(np.linalg.norm(j@k-k@j)**2 for k in jumps)
        check(np.trace(j.T@l),-a)
        if a<1e-11:
            check(np.trace(j.T@rate(l,jumps)),-np.linalg.norm(j@g-g@j)**2)
            good=(g-j@g@j)/2
            H=j@good
            check(H,H.T)
            check(good,-j@H)
            check(expm(.27*good)@j,j@expm(.27*good))


for n in (1,2,3,5):
    for _ in range(12):
        z=kron(Z,np.eye(n))
        o=np.linalg.qr(rng.normal(size=z.shape))[0]
        a=rng.normal(size=z.shape)
        r=a@a.T+.1*np.eye(2*n)
        r/=np.trace(r)
        sandwich(o@z@o.T,z,r)
        check(sandwich(kron(X,np.eye(n)),z,r),0)
        for s in [-1,1]:
            parity(s)
        col=np.linalg.qr(rng.normal(size=(8*n,2*n)))[0]
        test(list(col.reshape(4,2*n,2*n)),rng.uniform(-1,1))
        lie(n)
print('96 sequential checks, 96 arbitrary copier extensions, 48 channel families.')
print('48 dissipative slope and protected-noise curvature checks passed.')
print('Local real dimension   reversed fraction   worst reversed fraction')
for n in [1,2,4,8,16]:
    k=np.eye(2*n)
    k[-1,-1]=-1
    C=test([k],.75)
    check((1-C)/2,1/n)
    print(f'{2*n:20d}   {(1-C)/2:17.5f}   {1.:23.5f}')
U=kron(Z,Z)
check(U@W@U.T,W)
check(test([Z],.6),-1)
print('Simultaneous reversals can pass while either side alone fails completely.')
drift=(kron(state(1),state(1))+kron(state(-1),state(-1)))/2
check(np.trace(drift@kron(W,W)),1)
check(np.trace(drift@kron(W,np.eye(4))),0)
print('Shared drift with zero marginal orientation can mimic unit visibility.')
