"""Exact two-logical-qubit examples. Run python -B sharp.py."""
from fractions import Fraction as F
from functools import total_ordering

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")


@total_ordering
class Q:
    """a + b sqrt(5), ordered by rational arithmetic."""
    def __init__(self,a=0,b=0):
        self.a,self.b=F(a),F(b)

    @staticmethod
    def cast(t):
        return t if isinstance(t,Q) else Q(t)

    def __eq__(self,t):
        t=Q.cast(t)
        return (self.a,self.b)==(t.a,t.b)

    def __lt__(self,t):
        z=self-t
        a,b=z.a,z.b
        if b==0:
            return a<0
        if b>0:
            return a<0 and a*a>5*b*b
        return a<=0 or a*a<5*b*b

    def __neg__(self):
        return Q(-self.a,-self.b)

    def __add__(self,t):
        t=Q.cast(t)
        return Q(self.a+t.a,self.b+t.b)

    __radd__=__add__

    def __sub__(self,t):
        return self+(-t)

    def __rsub__(self,t):
        return -self+t

    def __mul__(self,t):
        t=Q.cast(t)
        return Q(self.a*t.a+5*self.b*t.b,self.b*t.a+self.a*t.b)

    __rmul__=__mul__

    def __truediv__(self,t):
        t=Q.cast(t)
        d=t.a*t.a-5*t.b*t.b
        return self*Q(t.a/d,-t.b/d)

    def __rtruediv__(self,t):
        return Q.cast(t)/self


def matrix(p,q,t):
    return [[p,0,0,0],[0,q,t,0],[0,t,q,0],[0,0,0,p]]


def transpose_reference(A):
    # Index = signal + 2 * reference.
    return [[A[(i&1)+(j&2)][(j&1)+(i&2)] for j in range(4)] for i in range(4)]


def positive(A):
    # Real symmetric, two disjoint 2 by 2 blocks before and after PT.
    for i in range(4):
        for j in range(4):
            assert A[i][j]==A[j][i]
            if i!=j and i+j!=3:
                assert A[i][j]==0
    return (all(A[i][i]>=0 for i in range(4)) and
            all(A[i][i]*A[j][j]>=A[i][j]*A[j][i] for i,j in [(0,3),(1,2)]))


def check(x,m):
    c=m*x
    assert 0<x and x*x+x<=1 and 4*c<=1-x and 0<m<half/2
    a=max(2*c,x/(2*(1+x)))
    b=half-a
    y,z=c/a,c/b
    h,k=(m-b*y)/a,(m-a*z)/b
    assert 0<a<b and 0<=h<y<=half and 0<z<=k<1-z
    if x==gold:
        assert a==x*b and h==0 and k==z==2*m
    states=[matrix(a,b,a),matrix(a,b,b)]
    effects=[matrix(h,y,y),matrix(z,k,z)]
    for n,(rho,E) in enumerate(zip(states,effects)):
        no=[[int(i==j)-E[i][j] for j in range(4)] for i in range(4)]
        assert sum(rho[i][i] for i in range(4))==1
        assert all(positive(A) for A in (rho,E,no))
        assert [positive(transpose_reference(A)) for A in (rho,E,no)]==[n==0,n==1,True]
        coeff=[0,0,0]
        for i in range(4):
            for j in range(4):
                if i.bit_count()!=j.bit_count():
                    assert E[i][j]==0
                if i^j!=3:
                    assert states[0][i][j]==states[1][i][j]
                coeff[1+(i&1)-(j&1)]+=rho[i][j]*E[j][i]
        assert coeff==[c,2*m,c]


half=F(1,2)
gold=Q(-half,half)
assert gold*gold+gold==1
assert F(61803398,10**8)<gold<F(61803399,10**8)
assert 2*F("0.06541990")/F("0.20191930")>gold
# Independent exact checks of the two different upper boundaries.
assert (gold+F(1,10**15))*(gold+F(1,10**15))+gold+F(1,10**15)>1
x,m=F(3,5),F(9,50)
assert x*x+x<1 and 4*m*x>1-x
count=0
for x in [F(i,100) for i in range(1,62)]+[F(61803398,10**8),gold]:
    for m in [F(1,1000),F(1,10),F(1,8),F(24999,100000),(1-x)/(4*x)]:
        if 4*m<1 and 4*m*x<=1-x:
            check(x,m)
            count+=1
print("Exact rational and quadratic-field examples checked:",count)
print("Golden boundary and its maximal scale attained. An independent scale exclusion passed.")
print("Input diagonals, proper reductions, scan coefficients, partial transposes and both effects passed.")
