"""R478. Hidden integer clocks and exact finite bounds on a three-sign test.

The proof uses only outward integer intervals. An independent NumPy check
propagates the two spin components on all five routes and both vertices.
"""
from itertools import product
from math import isqrt

U = 1 << 192


class I:
    """Closed interval in units of 1/U."""

    def __init__(self, lo, hi):
        assert type(lo) is int and type(hi) is int and lo <= hi
        self.lo, self.hi = lo, hi

    def __neg__(self):
        return I(-self.hi, -self.lo)

    def __add__(self, other):
        other = as_i(other)
        return I(self.lo + other.lo, self.hi + other.hi)

    __radd__ = __add__

    def __sub__(self, other):
        return self + (-as_i(other))

    def __rsub__(self, other):
        return as_i(other) - self

    def __mul__(self, other):
        other = as_i(other)
        p = [x*y for x in (self.lo, self.hi) for y in (other.lo, other.hi)]
        return I(min(p)//U, -(-max(p)//U))

    __rmul__ = __mul__

    def __truediv__(self, other):
        other = as_i(other)
        assert other.lo > 0
        return self * I(U*U//other.hi, -(-U*U//other.lo))

    def root(self):
        assert self.lo > 0
        return I(isqrt(self.lo*U), isqrt(self.hi*U)+1)

    def size(self):
        return I(0, max(abs(self.lo),abs(self.hi)))

    def digits(self, n=12):
        return (self.lo*10**n//U, -(-self.hi*10**n//U))

    def middle(self):  # diagnostics only
        return (self.lo+self.hi)/(2*U)


def as_i(x):
    return x if isinstance(x,I) else I(x*U,x*U)


def times(z,w):
    a,b=z
    c,d=w
    return a*c-b*d, a*d+b*c


def real_power(z,n):
    q=(as_i(1),as_i(0))
    for b in bin(n)[2:]:
        q=times(q,q)
        if b=='1':
            q=times(q,z)
    return q[0]


def modes():
    # Return a dictionary of harmonics k, coefficients and complex phases.
    h=as_i(6).root()/8
    x=(1+h)/2
    u=(1-x*x).root()
    b=(as_i(5)/54).root()
    co={}
    for j,(delta,d) in enumerate(product((1,-1),repeat=2)):
        mag=(as_i(2 if delta==1 else 58)/3).root()
        g=d*mag/8
        y=(1+g)/2
        v=(1-y*y).root()
        off=(-delta*d*b)/(2*mag)
        ratio=(as_i(5)/2-h-g-h*g)/(16*u*v)
        for s,r in product((1,-1),repeat=2):
            k=tuple(-s if a==0 else r if a==1+j else 0 for a in range(5))
            assert k not in co
            co[k]=off*(as_i(1)/4+s*r*ratio), times((x,-s*u),(y,r*v))
    return co


def verify():
    co=modes()
    assert len(co)==16
    # All modes have nonzero real coefficients. Verify a sufficient
    # separation for positive power sums at every odd order >= 3.
    large=medium=small=0
    for k,(a,z) in co.items():
        assert a.hi < 0 or a.lo > 0
        if a.lo*10000 > 866*U:
            large+=1
        elif a.lo*10000 > -846*U and a.hi*10000 < -800*U:
            medium+=1
        else:
            assert a.size().hi*10000 < 172*U
            small+=1
        c,w=co[tuple(-x for x in k)]
        assert (a.lo,a.hi)==(c.lo,c.hi)
        assert (z[0]-w[0]).lo<=0<=(z[0]-w[0]).hi
        assert (z[1]+w[1]).lo<=0<=(z[1]+w[1]).hi
    assert (large,medium,small)==(2,2,12)
    assert 866**3 > 846**3+6*172**3
    print("16 nonzero coefficients, two above .0866, two between -.0846 and -.08")
    print("12 below .0172 in magnitude; cubic inequality passed.")
    fourth=sum(a*a*a*a for a,z in co.values())
    print("fourth power sum / 10^12",fourth.digits())
    n=65536
    err=as_i(0)
    for k,(a,z) in co.items():
        e=as_i(0)
        for l,(b,w) in co.items():
            if all(i==-j for i,j in zip(k,l)):
                continue
            distance=(2-2*times(z,w)[0]).root()
            e+=2*b.size()/(n*distance)
        err+=a.size()*(2*a.size()+e)*e
    assert err.hi*10**6 < 4*U
    print("two independent hidden windows, width",n,"error <= %d / 10^12"%err.digits()[1])
    print("third delay   limiting triple moment / 10^12   finite moment / 10^12")
    for t in (0,1,2,25):
        m=sum(a*a*a*real_power(z,t) for a,z in co.values())
        q=m+I(-err.hi,err.hi)
        print(t,m.digits(),q.digits())
        if t==2:
            assert q.hi < 0
        else:
            assert q.lo > 0
    return co


def physical(co):
    import numpy as np
    x=np.array([[0.,1.],[1.,0.]])
    eye=np.eye(2)
    z=np.diag([1.,-1.])
    v=np.array([2.,1.,1.,1.,1.])/np.sqrt(8)
    R=np.kron(2*np.outer(v,v)-np.eye(5),np.eye(4))
    chi=np.kron(x,eye)
    move=np.kron(x,x)
    b=np.sqrt(5/54)
    u=np.sqrt(np.array([(1+b)/2,(1-b)/2]))
    w=np.array([-u[1],u[0]])
    plus=np.kron(v,np.kron(u,eye[0]))
    minus=np.kron(v,np.kron(w,eye[0]))

    def step(a,sigma):
        d=np.diag([1.,float(sigma)])
        S=np.zeros((20,20))
        for i,m in enumerate([chi,-a*move,-move,-chi,(-2*chi+np.sqrt(5)*np.kron(z,d))/3]):
            S[4*i:4*i+4,4*i:4*i+4]=m
        W=(np.eye(20)-1j*R)@(np.eye(20)+1j*S)/2
        assert np.linalg.norm(W.conj().T@W-np.eye(20))<1.e-13
        return W

    terms=[(a.middle(), complex(x.middle(),y.middle())) for a,(x,y) in co.values()]
    for sigma in (1,-1):
        L,H=step(-1,sigma),step(1,sigma)
        p,q=plus.copy(),minus.copy()
        for t in range(257):
            expected=sum(a*(z**t).real for a,z in terms) if sigma==1 else 0.
            actual=np.vdot(p,q).real
            assert abs(actual-expected)<1.e-11, (sigma,t,actual,expected)
            if t in (0,3,25,137):
                # An independent random choice of four product launches
                # within each device reproduces half the coherent response.
                product_mean=0.
                for phase in (1.,-1.,1j,-1j):
                    start=(plus+phase*minus)/np.sqrt(2)
                    aa=np.linalg.matrix_power(L,t)@start
                    bb=np.linalg.matrix_power(H,t)@start
                    product_mean+=(phase.conjugate()*np.vdot(aa,bb)).real/4
                assert abs(product_mean-expected/2)<1.e-11
            p,q=L@p,H@q
    print("514 route and spin propagations and 8 product-launch mixtures passed.")


def combinatorics():
    # Independent checks on the signed-sum criterion.
    def relations(rows):
        return [s for s in product((-1,0,1),repeat=len(rows))
                if any(s) and all(sum(x*y for x,y in zip(s,col))==0 for col in zip(*rows))]
    for rows in (((1,0),(0,1),(1,1)),((1,),(4,),(6,),(9,))):
        r=relations(rows)
        assert len(r)==2 and all(all(s) for s in r)
    assert not relations(((1,),(2,),(4,),(8,)))
    print("minimal rate relations: T,U,T+U and 1,4,6,9; none for 1,2,4,8.")


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions.")
    physical(verify())
    combinatorics()
