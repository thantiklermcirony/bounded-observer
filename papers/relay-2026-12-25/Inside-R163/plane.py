"""R163. Exact rational matrices on symmetric powers in the monomial basis.
The basis is not normalized. Trace, products and eigenvalues are basis invariant.
"""
from fractions import Fraction as F
from itertools import product
from math import comb

def mat(n,f):return [[f(i,j) for j in range(n)] for i in range(n)]
def identity(d):return mat(d,lambda i,j:int(i==j))
def linear(*terms):return mat(len(terms[0][1]),lambda i,j:sum(s*T[i][j] for s,T in terms))
def mul(A,B):
    cols=tuple(zip(*B))
    return [[sum(u*v for u,v in zip(row,col)) for col in cols] for row in A]
def trace(A):return sum(a[i] for i,a in enumerate(A))
def comm(A,B):return linear((1,mul(A,B)),(-1,mul(B,A)))
def diag(values):return mat(len(values),lambda i,j:values[i] if i==j else 0)

def sym(M,n):
    # degree n of substitutions u -> au+cv, v -> bu+dv
    (a,b),(c,d)=M
    def entry(i,j):
        return sum(comb(n-j,k)*a**(n-j-k)*c**k*comb(j,i-k)*b**(j-i+k)*d**(i-k)
                   for k in range(max(0,i-j),min(i,n-j)+1))
    return mat(n+1,entry)

def response(n):
    H=diag([n-2*j for j in range(n+1)])
    X=mat(n+1,lambda i,j:j if i==j-1 else n-j if i==j+1 else 0)
    count=0
    for a,b,c,d in product(range(-1,3),range(-1,3),range(-1,2),range(-1,2)):
        A=linear((a,H),(b,X))
        B=linear((c,H),(d,X))
        assert comm(A,comm(A,B))==linear((4*(a*a+b*b),B),(-4*(a*c+b*d),A))
        count+=1
    return count

def sandwich(n,x,y,u,v):
    # x=exp(r/2), y=exp(s/2), u,v=cos(theta/2),sin(theta/2)
    g=u*u-v*v
    O=[[u,-v],[v,u]]
    T=[[u,v],[-v,u]]
    D=diag([1/x,x])
    R=mul(mul(O,diag([y*y,1/(y*y)])),T)
    S=mul(mul(sym(D,n),sym(R,n)),sym(D,n))
    assert S==sym(mul(mul(D,R),D),n)
    # Angular law via actual projector products
    P=sym(diag([1,0]),n)
    for j,sign in enumerate([1,-1]):
        proj=sym(mul(mul(O,diag([1-j,j])),T),n)
        assert mul(mul(P,proj),P)==linear((((1+sign*g)/2)**n,P))
    ch=lambda z:(z*z+1/(z*z))/2
    sh=lambda z:(z*z-1/(z*z))/2
    tau=2*(ch(x)*ch(y)-g*sh(x)*sh(y))
    # Traces of powers through dimension fix characteristic polynomial.
    t=[2,tau]
    for _ in range(n*(n+1)):t.append(tau*t[-1]-t[-2])
    power=identity(n+1)
    for k in range(1,n+2):
        power=mul(power,S)
        predicted=int(n%2==0)+sum(t[k*j] for j in range(n,0,-2))
        assert trace(power)==predicted

def tensor(A,B):
    n=len(B)
    return mat(n*len(A),lambda i,j:A[i//n][j//n]*B[i%n][j%n])

def check_joint():
    Z=diag([1,-1]);X=[[0,1],[1,0]];I=identity(2)
    joint=lambda A,k:linear((1,tensor(A,I)),(k,tensor(I,A)))
    P=mat(4,lambda i,j:int(i==2*(j%2)+j//2))
    for A in (X,Z):assert mul(P,joint(A,1))==mul(joint(A,1),P)
    for k in [1,2]:
        A,B=joint(Z,k),joint(X,k)
        C=comm(A,comm(A,B))
        assert C==linear((4,tensor(X,I)),(4*k**3,tensor(I,X)))
        assert (C[0][1]*B[0][2]==C[0][2]*B[0][1])==(k==1)
    # Three probes after scaling each by sqrt(2). Subtract first column.
    a,b,c=[-1,-2,-1],[1,0,-1],[-2,0,-2]
    det=sum(a[i]*(b[(i+1)%3]*c[(i+2)%3]-b[(i+2)%3]*c[(i+1)%3]) for i in range(3))
    assert det==-8
    print("Collective controls pass at matched rates, fail at 2:1. Scaled determinant",det)

if __name__=="__main__":
    if not __debug__:raise RuntimeError('Enable assertions')
    c=sum(response(n) for n in range(1,9))
    print("Plane identity:",c,"exact responses in degrees 1 to 8.")
    k=0
    for n in range(1,8):
        for x,y in [(2,3),(F(3,2),2),(1,3)]:
            for u,v in [(1,0),(0,1),(F(3,5),F(4,5)),(F(12,13),F(5,13))]:
                sandwich(n,F(x),F(y),F(u),F(v));k+=1
    print("Angular projector pairs and full sandwich spectra:",k)
    check_joint()
    for (c,p,q),norm,target in [
        ((F(-5,22),F(8,11),2),F(665,968),[1,0,-1,0]),
        ((F(5,22),F(-8,11),-2),F(665,968),[0,1,0,-1]),
        ((F(0),F(4,5),F(-16,5)),F(54,55),[1,-1,1,-1])]:
        assert F(5,2)*(p*p/4+q*q*F(1,44)+c*c)==norm<=1
        x,y=1,0
        for z in target:
            assert abs(c+p*x+q*y-z)<=F(1,2)
            x,y=(-5*x-11*y)*F(1,6),(x-5*y)*F(1,6)
    print('Three Pauli preparations attain the sharp raw-mean radius.')
    print("PASS. Synthetic matrices only.")
