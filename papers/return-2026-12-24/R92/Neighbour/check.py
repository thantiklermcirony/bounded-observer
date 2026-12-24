"""Exact two-variable Taylor checks. Standard Python, no external packages."""
from fractions import Fraction as F

if not __debug__:
    raise RuntimeError("Run without -O")

class Jet:
    # R[s,h] /(s^3,h^3). Encode exponent (i,j) by 5*i+j.
    def __init__(self,x):
        self.a=x if isinstance(x,dict) else ({0:x} if x else {})

    def __add__(self,b):
        if not isinstance(b,Jet):
            b=Jet(b)
        a=self.a.copy()
        for k,v in b.a.items():
            a[k]=a.get(k,0)+v
            if not a[k]:
                del a[k]
        return Jet(a)

    __radd__=__add__

    def __neg__(self):
        return Jet({k:-v for k,v in self.a.items()})

    def __sub__(self,b):
        return self+(-b)

    def __rsub__(self,b):
        return -self+b

    def __mul__(self,b):
        if not isinstance(b,Jet):
            return Jet({i:v*b for i,v in self.a.items()}) if b else Jet(0)
        a={}
        for i,v in self.a.items():
            for k,w in b.a.items():
                j=i+k
                if j<13 and j%5<3:
                    a[j]=a.get(j,0)+v*w
        return Jet({k:v for k,v in a.items() if v})

    __rmul__=__mul__

    def __truediv__(self,n):
        return self*F(1,n)

    def __pow__(self,n):
        if n==0:
            return Jet(1)
        if n==1:
            return self
        assert isinstance(n,int) and n>=2
        return self*(self**(n-1))

s=Jet({5:1})
h=Jet({1:1})
def dot(a,b):
    return sum(x*y for x,y in zip(a,b))

def null(z,f,repair=1,quartic=0,axis=None):
    # e=(1,0,0), A^t A/b^2=C, u=e+h*(0,u2,u3), gamma=1/3+h*g
    d,q,w2,w3,v,r12,r13,u22,r23,g,u2,u3=z
    a=1+h*d
    w=[h*q,h*w2,h*w3]
    u=[1,h*u2,h*u3]
    gamma=F(1,3)+h*g
    X=[[v,r12,r13],[r12,u22,r23],[r13,r23,-v-u22]]
    m=1+h*h*F(sum(dot(row,row) for row in X),6)
    C=[[m*(i==j)+h*X[i][j] for j in range(3)] for i in range(3)]
    # beta=b(s)/b=J^(1/6), J=det(I+s*(u e^t+e u^t)).
    dj=2*s+(1-dot(u,u))*s*s
    def beta(n):
        p=F(n,6)
        return 1+p*dj+p*(p-1)*dj**2/2
    D=((1+s)*a+s*(dot(u,w)-gamma))*beta(-4)-1
    P=(dot(w,w)-a*a+2*s*gamma*(a+w[0]))*beta(-2)+(1+D)**2
    Cu=[dot(row,u) for row in C]
    tr=sum(C[j][j] for j in range(3))+2*s*Cu[0]
    tr2=(sum(dot(row,row) for row in C)+4*s*dot(Cu,C[0])
         +2*s*s*(Cu[0]**2+C[0][0]*dot(u,Cu)))
    R=(tr2-tr*tr/3)*beta(-4)
    dust=(1-f)*beta(3)
    rad=f*beta(4)
    W=dust+rad
    T=(5*dust+2*rad)/12
    L=-dust-3*rad/4+W*(D*D/2-P/4)-T*R/4
    if repair:
        L+=((5*dust+8*rad)*D**3/16-(dust+2*rad)*D*P/8
            -(15*dust+8*rad)*D*R/96)
    if quartic:
        L+=W*quartic*(D*D+P+R)**2
    if axis:
        p,l,dp,dl=axis
        assert not any((w2,w3,r12,r13,r23,u2,u3)) and v==-2*u22
        V=(C[0][0]*(1+2*s)-tr/3)*beta(-2)
        # Two residual cubic freedoms. Terms in s^2 times a cubic in
        # background defects are invisible to bidegree (2,2).
        L+=(p+dp*s)*(-4*D**3+2*D*P+2*D*R/3+V*P)
        L+=(l+dl*s)*(-3*D**3+3*D*R/2+3*V**3/4)
    return tuple(2*L.a.get(10+j,0) for j in range(3))

def matrix(n,evaluate):
    unit=[[int(i==j) for i in range(n)] for j in range(n)]
    diag=[evaluate(v) for v in unit]
    A=[[F(0)]*n for _ in unit]
    for i in range(n):
        A[i][i]=diag[i]
        for j in range(i):
            t=evaluate([a+b for a,b in zip(unit[i],unit[j])])
            A[i][j]=A[j][i]=F(t-diag[i]-diag[j],2)
    return A

def pivots(A):
    M=[list(row) for row in A]
    p=[]
    while M:
        t=M[0][0]
        p.append(t)
        M=[[F(a)-F(r[0]*x,t) for a,x in zip(r[1:],M[0][1:])] for r in M[1:]]
    return p

def det(M):
    x,y,z=M
    return (x[0]*(y[1]*z[2]-y[2]*z[1])
           -x[1]*(y[0]*z[2]-y[2]*z[0])+x[2]*(y[0]*z[1]-y[1]*z[0]))

def axial(f,p,ell=0,dp=0,de=0):
    def evaluate(z):
        d,r,g=z
        a,b,c=null([d,-2*d+r,0,0,-2*d,0,0,d,0,g,0,0],f,
                    axis=(p,ell,dp,de))
        assert a==b==0
        expected=((11*f-7)*d*d/F(8)+F(d*g,3)+F(g*g,2)
                  +(-27*f+512*p-11)*r*r/F(36)
                  +(11*f-416*p+14)*d*r/F(9)+(2*f-32*p-1)*g*r/F(3))
        assert c==expected,(z,f,p,c,expected)
        return c
    return matrix(3,evaluate)

def check():
    for f in (0,1):
        for j in range(12):
            z=[int(i==j) for i in range(12)]
            d,w,_,_,v=z[:5]
            a,b,c=null(z,f,repair=0)
            assert a==0
            assert b==F(8*(1-f)*d-8*(1+f)*w+(7*f-15)*v,18)
        for d,g in [(1,0),(1,1),(0,1)]:
            z=[d]+[0]*8+[g,0,0]
            a,b,c=null(z,f,repair=0)
            assert c==F(g*g,2)+F((1-2*f)*d*g,3)+F((4-3*f)*d*d,18)
    print("PASS raw null slope in all 12 coordinates and pure rate-shift quadratic")
    # The Taylor matrix is affine in f, p, ell, dp, de. Its determinant
    # has degree <=3 in p. The discriminant has degree <=6 in f.
    for args in [(0,0,1,0,0),(0,0,0,1,0),(0,0,0,0,1)]:
        axial(*args)
    for f in [F(i,6) for i in range(7)]:
        M=axial(f,0)
        minor=M[0][0]*M[2][2]-M[0][2]**2
        assert minor==(99*f-67)/144
        c=det(M)
        pos=det(axial(f,1))
        neg=det(axial(f,-1))
        a=(pos+neg)/2-c
        b=(pos-neg)/2
        assert det(axial(f,2))==4*a+2*b+c
        assert a==-32*(99*f+509)/81
        assert b*b-4*a*c==-2*(99*f-67)*(1305*f*f+2000*f+983)/6561
    print("PASS restricted cubic obstruction, minor and exact discriminant by interpolation")
    for f in (0,1):
        def repaired(z):
            a,b,c=null(z,f,quartic=1)
            assert a==b==0
            return c
        P=pivots(matrix(12,repaired))
        assert min(P)>0
        print(f"PASS quartic correction, f={f}, 12 positive pivots, smallest pivot {min(P)}")
    # The determinant has degree two in squared frequency.
    for t in map(F,(0,1,2)):
        assert (t/2-F(4,9))*(t-F(1,2))-t/36==(t-1)*(t-F(4,9))/2
    print("PASS longitudinal determinant identity in squared speed")

if __name__=="__main__":
    check()
