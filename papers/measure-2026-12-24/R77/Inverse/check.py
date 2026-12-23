"""Recover a scale law from boundary tables only. Exact rational inversion and independent graphs."""
import sympy as sy
import numpy as np
from scipy.linalg import block_diag
from fractions import Fraction as Q
R=sy.Rational
I=sy.I
def exact(m,depth,lam):
    # One additional invisible direction. A tridiagonal real test delays the first sign change.
    D=sy.zeros(m+1)
    for j in range(m):
        D[j,j]=4+j
        if j+1<m:D[j,j+1]=D[j+1,j]=1
    D[m,m]=17
    w=sy.eye(m+1)[:,0]
    z=1
    Z=sy.eye(m+1)
    if depth<m:Z[depth,depth]=-1
    Z[m,m]=-1
    A=R(3,7)
    H=sy.Matrix([[A]]).row_join(w.T).col_join(w.row_join(D))
    sign=sy.diag(1,Z)
    J=(sign*H+H*sign-I*lam*(sign*H-H*sign))/2
    xs=[R(i+1,2*(m+2)) for i in range(m+1)]
    K=sy.Matrix.hstack(*[-(D-x*sy.eye(m+1)).inv()*w for x in xs])
    L=sy.ones(1,m+1).col_join(K)
    f=w.T*K+A*sy.ones(1,m+1)
    df=[-(K[:,i].T*K[:,i])[0] for i in range(m+1)]
    n=sy.Matrix(m+1,m+1,lambda i,j:-df[i] if i==j else (f[i]-f[j])/(xs[j]-xs[i]))
    u=sy.Matrix(m+1,m+1,lambda i,j:f[j]+xs[j]*n[i,j])
    measured=L.T*J*L
    M=(u-z*measured).expand()
    assert n==K.T*K and n.rank()==m
    c=n.nullspace()[0]
    c=c/sum(c)
    assert all(c) and (f*c)[0]==A
    X=sy.diag(*xs)
    a=c
    for j in range(m):
        t=sy.expand(((X*a).T*M*a)[0])
        if sy.re(t)!=0:
            assert j==depth and -sy.im(t)/sy.re(t)==lam
            break
        assert t==0
        a=X*a
    else:
        assert depth==m and M==sy.zeros(m+1)
        return
    seen=sy.Matrix(m+1,m+1,lambda i,j:sy.cancel(M[i,j]/(xs[i]+xs[j]+I*lam*(xs[i]-xs[j]))))
    assert seen==K.T*(sy.eye(m+1)-z*Z)*K/2
    assert K.T*D*K==n*X-(f.T-A*sy.ones(m+1,1))*sy.ones(1,m+1)
count=0
for m in range(1,6):
    for d in range(m+1):
        for lam in (R(0),R(1),R(-3,5)):
            exact(m,d,lam)
            count+=1
print(count,"exact rational systems. All possible first signals up to depth five and all blind cases passed.")

rng=np.random.default_rng(7725)
def random(n):
    return rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
def complex_case(m,l):
    # One distinct pole per pair of hidden levels, arbitrary complex change of basis.
    n=2*m
    U=np.linalg.qr(random(n))[0]
    Qm=np.linalg.qr(random(n))[0]
    D=(U*np.repeat(np.arange(1,m+1),2))@U.conj().T
    w=random(n)[:,:1]/np.sqrt(n)
    Z=(Qm*np.tile((-1,1),m))@Qm.conj().T
    z=-1
    H=np.block([[np.array([[.35]]),w.conj().T],[w,D]])
    S=block_diag(z,Z)
    J=(S@H+H@S-1j*l*(S@H-H@S))/2
    xs=np.r_[np.arange(1,m+1)-.25,m+.25]
    K=np.column_stack([-np.linalg.solve(D-e*np.eye(n),w) for e in xs])
    L=np.vstack([np.ones(m+1),K])
    # Independently accessible unperturbed data
    f=(.35+w.conj().T@K).real.ravel()
    df=-np.sum(abs(K)**2,axis=0)
    N=np.array([[-df[i] if i==j else (f[i]-f[j])/(xs[j]-xs[i]) for j in range(m+1)] for i in range(m+1)])
    V=L.conj().T@J@L
    a=np.linalg.eigh(N)[1][:,0]
    a=a/sum(a)
    assert abs(a@f-.35)<1e-9
    T=f[None,:]+N*xs[None,:]-z*V
    val=(xs*a)@T@a
    assert val.real>1e-6 and abs(-val.imag/val.real-l)<1e-8
    G=T/(xs[:,None]+xs[None,:]+1j*l*(xs[:,None]-xs[None,:]))
    assert np.max(abs(G-K.conj().T@(np.eye(n)-z*Z)@K/2))<1e-9
    # Prepare the independent port protocol in the two frequency sectors
    def deformed(t):
        x,y=xs[0],xs[-1]
        A=np.block([[H-x*np.eye(n+1),t*J],[t*J,H-y*np.eye(n+1)]])
        ports=[0,n+1]
        hidden=[j for j in range(2*n+2) if j not in ports]
        W=A[np.ix_(hidden,ports)]
        return (A[np.ix_(ports,ports)]-W.conj().T@np.linalg.solve(A[np.ix_(hidden,hidden)],W))[0,1]
    eps=1e-7
    assert abs((deformed(eps)-deformed(-eps))/(2*eps)-V[0,-1])<1e-7
for m in range(1,9):
    for l in (-1.,0.,.75,1.):
        for case in range(6):complex_case(m,l)
print("192 complex systems with doubly degenerate poles. Gain and compressed sign recovered.")

# The two hidden states in the relay, one terminal open. Squared gap 5/4.
xs=[R(1,4),R(1,2),R(3,4)]
w=R(1,100)
D=sy.Matrix([[0,1+I/2],[1-I/2,0]])
W=sy.Matrix([w,0])
H=sy.Matrix([[0]]).row_join(W.T).col_join(W.row_join(D))
Z=sy.diag(-1,-1,1)
J=(Z*H+H*Z-I*(Z*H-H*Z))/2
K=sy.Matrix.hstack(*[-(D-x*sy.eye(2)).inv()*W for x in xs])
N=sy.simplify(K.H*K)
a=N.nullspace()[0]
a=a/sum(a)
X=sy.diag(*xs)
L=sy.ones(1,3).col_join(K)
M=sy.simplify(L.H*(H+J)*L)
u0=(a.T*X*M*a)[0].expand()
u1=(a.T*X*X*M*X*a)[0].expand()
assert u0==0 and u1==(1-I)/8000
print("Relay weights",tuple(a),"first two contractions",u0,u1)
stability=sum(abs(X*X*a))*sum(abs(X*a))
err=stability*R(1,10**9)
assert 2*err/(R(1,8000)-err)<R(1,500)
print("Given exact weights, absolute component error <=1e-9, gain error <",float(2*err/(R(1,8000)-err)))

# For two positive frequencies at the R76 relay, the two Gram disks touch.
p=K.H*sy.diag(0,1)*K
for i,j in [(0,1),(0,2),(1,2)]:
    s=sy.sqrt(sy.simplify(p[i,i]*p[j,j]))
    c=sy.sqrt(sy.simplify((N[i,i]-p[i,i])*(N[j,j]-p[j,j])))
    assert sy.simplify(s+c-N[i,j])==0
    assert sy.simplify(sy.im(M[i,j].expand())/((xs[i]-xs[j])*s))==1
print("All three positive relay pairs identify gain 1 by tangent Gram disks.")

# Fewer settings in the worst case. For r samples and r visible poles,
# two different gains give the same response. Check strict interior exactly.
for r in range(1,6):
    xs=list(map(sy.Integer,range(1,r+1)))
    K=sy.Matrix(r,r,lambda i,j:1/(xs[j]-r-1-i))
    N=K.T*K
    def kernel(g):
        return sy.Matrix(r,r,lambda i,j:xs[i]+xs[j]+I*g*(xs[i]-xs[j]))
    M=kernel(1).multiply_elementwise(N/2)
    trial=1+R(1,10**(3*r))
    P=M.multiply_elementwise(kernel(trial).applyfunc(lambda z:1/z)).applyfunc(sy.cancel)
    assert P==P.H and (kernel(trial).multiply_elementwise(P)-M).applyfunc(sy.cancel)==sy.zeros(r)
    for A in (P,N-P):
        for j in range(1,r+1):
            assert sy.cancel(A[:j,:j].det())>0
print("One through five visible poles. Equal sample counts admit distinct exact gains.")

# Noisy two-tone certificate. Exact interval endpoints are rational bounds.
x,y=R(3,4),R(1,4)
def weight(x):
    return R(1,8000)/(R(5,4)-x**2)**2
dx,dy=weight(x),weight(y)
D0=sy.sqrt(dx*dy)
cx,cy=dx*x**2*R(4,5),dy*y**2*R(4,5)
eps=R(1,10**9)
def excess(x):
    return eps/(2*x)
U2=(dx+excess(x))*(dy+excess(y))
L=D0+sy.sqrt(cx*cy)-eps-sy.sqrt((cx+eps+excess(x))*(cy+eps+excess(y)))
lo,hi=R(9999,10000),R(100034,100000)
assert L>0 and D0/2>eps
assert (D0*sy.sqrt(5)/2-eps)**2>U2*(1+lo**2/4)
def margin(u,sign):
    return L*(1+u**2/4)-D0-eps-u*(sign*D0/2+eps)/2
for sign,u in [(-1,lo),(1,hi)]:
    assert margin(u,sign)>0 and L*u>sign*D0/2+eps
print("All consistent gains strictly inside (0.99990, 1.00034) at 1e-9 nominal N and M errors.")
