"""R480. Exact tomography calculations. Python integers and rational numbers.
NumPy object arrays are used only as containers for exact arithmetic.
No numerical eigensolver is used here.
"""
from fractions import Fraction as F
from math import gcd,lcm
from functools import reduce
import numpy as np

def k(*a):
    return reduce(np.kron,a)
def eye(n):
    return np.array([[int(i==j) for j in range(n)] for i in range(n)],object)
def zeros(m,n):
    x=np.empty((m,n),object);x.fill(0)
    return x
def simplify(A,q):
    g=reduce(gcd,A.flat,q)
    return A//g,q//g
def solve(M,b):
    # Fraction-free elimination followed by rational back substitution.
    n=len(M)
    aug=np.hstack((M,b)).tolist()
    old=1
    for j in range(n):
        r=next(i for i in range(j,n) if aug[i][j])
        aug[r],aug[j]=aug[j],aug[r]
        v=aug[j]
        pivot=v[j]
        for l in range(j+1,n):
            a=aug[l]
            for u in range(j+1,len(a)):
                a[u],rem=divmod(pivot*a[u]-a[j]*v[u],old)
                assert not rem
            a[j]=0
        old=pivot
    y=zeros(n,b.shape[1])
    for i in reversed(range(n)):
        for j in range(y.shape[1]):
            y[i,j]=F(aug[i][n+j]-sum(aug[i][l]*y[l,j] for l in range(i+1,n)),aug[i][i])
    assert (M@y==b).all()
    den=lcm(*(x.denominator for x in y.flat))
    return np.array([[int(x*den) for x in row] for row in y],object),den

def pairmul(a,b):
    (x,y),(s,t)=a,b
    return x@s-y@t,x@t+y@s
def block(a):
    x,y=a
    return np.block([[x,-y],[y,x]])
def channel(m,n):
    # Hadamard spin basis with second spin vector scaled by sqrt(5).
    # Spin metric diag(1,5). Ordering route, spin, vertex, source.
    I=eye(2);X=I[::-1];Z=np.diag(np.array([1,-1],object))
    Y5=np.array([[0,5],[1,0]],object)
    G=k(eye(5),np.diag(np.array([1,5],object)),eye(4))
    v=np.array([[2],[1],[1],[1],[1]],object)
    V=k(v,eye(8))
    R4=V@V.T-4*eye(40)
    U=k(Z,eye(4));H=k(Z,X,I)
    D=np.diag(np.array([1,1,1,-1],object))
    S3=zeros(40,40)
    for j,u in enumerate([3*U,-3*H,-3*H,-3*U,-2*U+k(Y5,D)]):
        S3[8*j:8*j+8,8*j:8*j+8]=u
    assert (S3@S3==9*eye(40)).all()
    # Columns V, 3SV, and the four standard coordinates on last route at vertex 1.
    E=eye(40)[:,[34,35,38,39]]
    B=np.hstack((V,S3@V,E))
    left,g=solve(B.T@G@B,B.T@G)
    assert (left@B==g*eye(20)).all()
    # R4=4R and S3=3S. W numerator has denominator 24.
    r,s=12*eye(40)+R4@S3,4*S3-3*R4
    M=np.array([[m,-n],[n,m]],object)
    den=24
    r=k(eye(20),M)@r; s=k(eye(20),M)@s
    assert (r.T@G@r+s.T@G@s==den**2*(m*m+n*n)*G).all()
    assert (r.T@G@s==s.T@G@r).all()
    ar=left@r@B;ai=left@s@B
    assert (B@ar==g*r@B).all() and (B@ai==g*s@B).all()
    # Compressed Z, and launch columns in B with spin/source order.
    O,od=simplify(left@k(eye(10),Z,I)@B,g)
    J=eye(20)[:,[0,1,4,5]]
    assert (B@J==V[:,[0,1,4,5]]).all()
    pull=J.T@B.T@G@B
    assert (pull@J==8*k(np.diag(np.array([1,5],object)),I)).all()
    mat,qd=simplify(np.vstack((ar,ai)),g*den)
    return (mat[:20],mat[20:]),qd,O,od,J,pull

def classifier(m,n,window=0):
    # Use powers of an unnormalized scalar multiple U of the physical step.
    W,d,Z,z,J,P=channel(m,n)
    scale=(m*m+n*n)*d*d
    A=eye(20),zeros(20,20)
    tr=[];rhs=[];states=[]
    for i in range(max(39,window)):
        tr.append(tuple(np.trace(a) for a in A))
        if i<20:
            rhs.append(tuple(np.trace(a@Z) for a in A))
            states.append(tuple(P@a@J for a in A))
        A=pairmul(A,W)
    # Distinct eigenvalues from invertible complex trace Hankel matrix.
    L=[np.array([[tr[i+j][u] for j in range(20)] for i in range(20)],object) for u in [0,1]]
    y=np.array(rhs,object).T.reshape(40,1)
    co,dc=solve(block(L),y)
    # Average Z_z on the 4 launch columns, accounting for the v normalization.
    x=sum(co[i,0]*a-co[i+20,0]*b for i,(a,b) in enumerate(states))
    y=sum(co[i,0]*b+co[i+20,0]*a for i,(a,b) in enumerate(states))
    assert (x==x.T).all() and (y==-y.T).all()
    rho=zeros(3,4)
    # Launch e0, sqrt(5)e1 (normalized), (e0 - i sqrt(5)e1)/sqrt(6)
    for i,(s,t,norm) in enumerate([(1,0,1),(0,1,5),(1,1,6)]):
        L=k(np.array([[s],[0]],object),eye(2))
        Q=k(np.array([[0],[-t]],object),eye(2))
        a,b=pairmul((L.T,-Q.T),pairmul((x,y),(L,Q)))
        assert (a==a.T).all() and (b==-b.T).all()
        rho[i]=[F(j,16*z*dc*norm) for j in [a[0,0]+a[1,1],2*a[0,1],-2*b[0,1],a[0,0]-a[1,1]]]
    if window:
        # Total off-diagonal squared mass of a window of unit phases.
        N=window
        leak=F(N*400-20*N*N)
        for i in range(1,N):
            a,b=tr[i]
            leak+=F(2*(N-i)*(a*a+b*b),scale**i)
        leak/=N**2
        print("Gram leakage at",N,int(leak*10**9),"/10^9 rounded down")
        if (m,n)==(3,4) and N==171:
            assert 0<=leak<F(145,1000)
            assert 2*(1-(N*N-1)*F(19,1000)**2/12)>leak
            assert F(471*19,1000)**2>4*20
    return rho

def det(a):
    return sum(a[0,i]*(a[1,(i+1)%3]*a[2,(i+2)%3]-a[1,(i+2)%3]*a[2,(i+1)%3]) for i in range(3))

def inverse(A):
    q=lcm(*(x.denominator for x in A.flat))
    p=np.array([[int(x*q) for x in row] for row in A],object)
    x,d=solve(p,q*eye(3))
    return np.array([[F(v,d) for v in row] for row in x],object)

def check():
    from math import factorial
    a=classifier(3,4,window=171)
    for row in a:
        print("M(3,4) offset and xyz coefficients x10^9 rounded down",*(int(x*10**9//1) for x in row))
    det_a=det(a[:,1:])
    assert F(38726,10**10)<det_a<F(38727,10**10)
    assert a[0,2]>F(268,10000)
    inv=inverse(a[:,1:])
    assert (a[:,1:]@inv==eye(3)).all()
    norm=max(sum(map(abs,row)) for row in inv)
    assert 267<norm<268
    print("determinant in (0.0000038726,0.0000038727), inverse row-sum norm < 268")
    b=classifier(0,1)
    assert (b[:,1:3]==0).all() and b[2,3]<-F(15,100000)
    print("half turn, x and y vanish, third z coefficient x10^9 rounded down",int(b[2,3]*10**9//1))
    def enough(n,t,events):
        w=n*t*t/2
        assert sum(w**i/factorial(i) for i in range(40))>50000*events
    # Fixed Y-axis alternatives and full component recovery, respectively.
    assert F(268,10000)-F(471,100000)>F(22,1000)
    enough(45000,F(22,1000),1)
    assert (F(471,10**7)+F(32,100000))*268<F(1,10)
    enough(300000000,F(32,100000),6)
    print("Window 100000, trials 45000, Y sign error < 1/50000")
    print("Window 10000000, 3 x 300000000 trials, xyz max error < 0.1 except with probability < 1/50000")
    return a

if __name__=='__main__':
    if not __debug__:
        raise RuntimeError("Enable Python assertions")
    check()
