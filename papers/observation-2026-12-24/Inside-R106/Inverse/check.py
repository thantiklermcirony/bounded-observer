"""R106 Inverse. Standard Python integers and rational interval endpoints only."""
from fractions import Fraction as F
from math import factorial, isqrt

UNIT = 10**32


class I:
    """Closed interval, integers denoting multiples of 1/UNIT."""
    def __init__(self, lo, hi=None):
        self.lo, self.hi = lo, lo if hi is None else hi
        assert self.lo <= self.hi

    @staticmethod
    def box(x):
        if isinstance(x,I):
            return x
        assert isinstance(x,(int,F))
        scaled = F(x)*UNIT
        return I(scaled//1, -((-scaled)//1))

    def __neg__(self):
        return I(-self.hi,-self.lo)

    def __add__(self,x):
        x = I.box(x)
        return I(self.lo+x.lo,self.hi+x.hi)

    __radd__ = __add__

    def __sub__(self,x):
        return self + (-x)

    def __rsub__(self,x):
        return -self + x

    def __mul__(self,x):
        x = I.box(x)
        c = (self.lo*x.lo,self.lo*x.hi,self.hi*x.lo,self.hi*x.hi)
        return I(min(c)//UNIT,-((-max(c))//UNIT))

    __rmul__ = __mul__

    def div(self,n):
        assert isinstance(n,int) and n>0
        return I(self.lo//n,-((-self.hi)//n))

    def mag(self):
        return F(max(abs(self.lo),abs(self.hi)),UNIT)

    def mid(self):
        return F(self.lo+self.hi,2*UNIT)

    def inside(self,a,b):
        return F(a)*UNIT < self.lo and self.hi < F(b)*UNIT


def atan_inv(n):
    # Terms 0..39 give a lower bound, term 40 gives the remainder bound.
    lo = sum(F((-1)**j,(2*j+1)*n**(2*j+1)) for j in range(40))
    return I(I.box(lo).lo, I.box(lo+F(1,81*n**81)).hi)


PI = 16*atan_inv(5)-4*atan_inv(239)


def freq(shell):
    r = isqrt(shell*UNIT**2)
    return 2*PI*I(r,r+1)


def trig(x):
    # Degree 55. Interval recurrence + Lagrange remainder for either function.
    assert x.mag() < 2 and 2**56*UNIT < factorial(56)
    term, c, s = ONE, ONE, ZERO
    for j in range(1,56):
        term = (term*x).div(j)
        z = -term if (j//2)%2 else term
        if j%2:
            s += z
        else:
            c += z
    return c+I(-1,1), s+I(-1,1)


ZERO, ONE = I.box(0), I.box(1)
ID = (ONE,ZERO,ZERO,ONE)


def mul(x,y):
    a,b,c,d=x
    e,f,g,h=y
    return a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h


def stack(cuts,k,arm,grad=False):
    edges = [ZERO,*cuts,I.box(F(1,2))]
    lengths = [y-x for x,y in zip(edges,edges[1:])]
    assert all(x.lo>0 for x in lengths)
    S = ID
    jac = [(ZERO,)*4 for _ in cuts]
    for i in [*range(len(lengths)),*range(len(lengths)-1,-1,-1)]:
        b = 2 if i%2==arm else 1
        c,s = trig(k*lengths[i])
        Q = c,b*s,-s.div(b),c
        if grad:
            dQ = -k*s,k*b*c,(-k*c).div(b),-k*s
            step = mul(dQ,S)
            for j in range(len(cuts)):
                sign = int(j==i)-int(j+1==i)
                jac[j] = tuple(a+sign*t for a,t in zip(mul(Q,jac[j]),step))
        S = mul(Q,S)
    return S, jac


def residual(cuts):
    edges = [ZERO,*cuts,I.box(F(1,2))]
    values = [sum((-1)**j*(b-a) for j,(a,b) in enumerate(zip(edges,edges[1:])))]
    jac = [[I.box(2*(-1)**j) for j in range(len(cuts))]]
    for shell in range(1,7):
        S, derivs = stack(cuts,freq(shell),0,True)
        values.append(S[1]+2*S[2])
        jac.append([d[1]+2*d[2] for d in derivs])
    return values,jac


def inverse_midpoint(mat):
    n = len(mat)
    aug = [[x.mid() for x in row]+[F(int(i==j)) for j in range(n)]
           for i,row in enumerate(mat)]
    for j in range(n):
        pivot=aug[j][j]
        assert pivot
        aug[j]=[x/pivot for x in aug[j]]
        for i in range(n):
            if i!=j:
                aug[i]=[x-aug[i][j]*y for x,y in zip(aug[i],aug[j])]
    assert all(row[j]==int(i==j) for i,row in enumerate(aug) for j in range(n))
    return [[I.box(x) for x in row[n:]] for row in aug]


def dot(row,col):
    return sum(x*y for x,y in zip(row,col))


def occupation(S):
    a,b,c,d=S
    return ((a-d)*(a-d)+(b+c)*(b+c)).div(4)


def measured(cuts,shell):
    s,_=stack(cuts,freq(shell),0)
    t,_=stack(cuts,freq(shell),1)
    a,b,c,d=t
    return occupation(s),occupation(t),occupation(mul((d,-b,-c,a),s))


CUTS = ("0.04370365793947711","0.08996373186696965",
        "0.17516595785897415","0.23584428664133195",
        "0.30670804598882423","0.39571314496636972",
        "0.44594350168739583")


def certify():
    center=[I.box(F(s)) for s in CUTS]
    r=F(1,10**10)
    box=[x+I(-UNIT//10**10,UNIT//10**10) for x in center]
    f,j=residual(center)
    _,deriv=residual(box)
    A=inverse_midpoint(j)
    shift=max(dot(row,f).mag() for row in A)
    lip=max(sum((int(i==j)-dot(row,col)).mag()
                for j,col in enumerate(zip(*deriv))) for i,row in enumerate(A))
    assert lip<F(1,1000) and shift<F(1,10**15) and shift+lip*r<r
    assert all(measured(center,j)[2].mag()<F(1,10**28) for j in range(1,7))
    a,b,_=measured(box,6)
    assert a.inside("0.1239","0.1241") and b.inside("0.1239","0.1241")
    a,b,rel=measured(box,8)
    assert a.inside("17.62","17.63") and b.inside("68.93","68.94")
    assert rel.inside("4997.39","4997.43") and 4998>70**2
    print("Seven-cut box, radius 1e-10, infinity norm")
    print("Center shift < 1e-15 and Lipschitz bound < 0.001. Unique root in box.")
    print("At decimal center: n01 < 1e-28 for each shell 1..6")
    print("Whole box: shell 6 N0,N1 in (0.1239, 0.1241)")
    print("Whole box: shell 8 N0 in (17.62, 17.63), N1 in (68.93, 68.94)")
    print("Whole box: shell 8 n01 in (4997.39, 4997.43), pair overlap < 1/70")


def counts():
    rng=range(-3,4)
    shells=[sum(i*i+j*j+l*l==s for i in rng for j in rng for l in rng)
            for s in range(1,9)]
    assert shells==[6,12,8,6,24,24,0,12] and sum(shells[:6])==80
    print("Directed lattice vectors by squared length 1..8:", *shells)
    for N in (16,64,256,1024):
        values={m*m+j*j for m in range(1,N+1) for j in range(1,isqrt(m)+1)}
        assert len(values)==sum(isqrt(m) for m in range(1,N+1))
        assert max(values)<(N+1)**2
        print("Distinct samples for N =",N,"->",len(values))


def band():
    a,KT=F(2),F(12)
    lam=(a+1/a)/2
    for n in (64,256,1024):
        h=KT/(2*n)
        assert lam*h<1
        upper=(a-1/a)**2*KT**2/(16*n**2*(1-(lam*h)**2))
        ceil=-((-upper*10**8)//1)
        assert upper<=F(ceil,10**8) and ceil<10**8
        print(f"a=2, KT=12, n={n}: band occupation <= 0.{ceil:08d}")


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    counts()
    certify()
    band()
