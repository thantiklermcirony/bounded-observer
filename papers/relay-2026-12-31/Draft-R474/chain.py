"""One mass angle, one incident wave number, an arbitrary number of cells.
Synthetic dimensionless transfer checks. Exact amplitudes at k=pi/2 in
Q(sqrt(2),sqrt(5)), followed by independent floating point detuning tests.
"""
from fractions import Fraction as F
from math import pi, sqrt, sin, cos
import numpy as np


class Quad(tuple):
    def __new__(cls, a=0, b=0, c=0, d=0):
        return tuple.__new__(cls,map(F,(a,b,c,d)))

    def __add__(x,y):
        return Quad(*(a+b for a,b in zip(x,y)))

    def __neg__(x):
        return Quad(*(-a for a in x))

    def __sub__(x,y):
        return x+(-y)

    def __mul__(x,y):
        v = [F(0)]*4
        for i,a in enumerate(x):
            for j,b in enumerate(y):
                v[i^j] += a*b*(1,2,5,10)[i&j]
        return Quad(*v)

    def number(x):
        return sum(a*sqrt(j) for a,j in zip(x,(1,2,5,10)))


I = Quad(1),Quad(),Quad(),Quad(1)
A = Quad(1),Quad(b=1),Quad(b=-1),Quad(-1)
P = Quad(3),Quad(b=3,c=1),Quad(b=-3,c=1),Quad(1)
P = tuple(Quad(F(1,4))*z for z in P)
M = tuple(Quad(a,b,-c,-d) for a,b,c,d in P)


def mul(x,y):
    a,b,c,d = x
    e,f,g,h = y
    return a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h


def tr(x):
    return x[0]+x[3]


def neg(x):
    return tuple(-t for t in x)


def exact(depth, gaps=1):
    # First listed layer acts first. Every gap contributes a scalar sign.
    wp = mul(A,P)
    wi = mul(mul(P,P),A)
    assert mul(wi,wp)==I and tr(wp)==Quad(F(-5,2))
    assert mul(A,A)==mul(P,mul(P,P))==neg(I)
    e = mul(neg(mul(P,P)),M)
    for _ in range(depth):
        e = mul(wi,mul(e,wp))
    assert tr(e)==Quad(F(13,4))
    y = tr(mul(A,e))*Quad(F(-1,2))
    c = F(4)**depth
    assert y==Quad(F(25,36)-F(5,9)*c-F(5,36)/c,d=-c/3+F(1,12)/c)
    assert tr(mul(A,e))==tr(mul(e,A))
    # Verify the physical word, including equal even zero gaps.
    for s in (1,-1):
        w = I
        for cell in cells(depth,s,gaps):
            w = mul({1:P,0:A,-1:M}[cell],w)
        assert w==(neg(I) if s==1 else neg(e))
    return 1/(F(169,64)+y.number()**2)


def cells(n, sign, gaps=1):
    return [1,0]*n + [0]*(2*gaps) + [sign] + [0]*(2*gaps) + [1,1] + [0,1,1]*n


def transfer(k, profile, sector=1):
    E=2*sin(k/2)
    b=1j*np.exp(1j*k/2)
    q=np.array([[1,1],[b,b.conjugate()]])
    total=np.eye(2)
    for s in profile:
        a=1+abs(s)/3
        d=s*sector*sqrt(5)/3
        t=np.array([[1,E+d],[d-E,4*a-3-E*E]])/a
        total=t@total
    u=np.linalg.solve(q,total@q)
    return 1/abs(u[0,0])**2


if __name__=="__main__":
    print("rational extensions, zero-cell gap count on either side = 2")
    print("pairs  length     match           changed         16^(-pairs)")
    for n in range(1,9):
        p=exact(n)
        a,b=[transfer(pi/2,cells(n,s)) for s in (1,-1)]
        assert abs(a-1)<1e-8 and abs(b/p-1)<1e-10 and p<16**(-n)
        print("%5d %6d   %.9f      %.8g    %.8g"%(n,5*n+7,a,p,16**(-n)))
    for n,g in ((1,0),(1,5),(3,3),(6,2)):
        exact(n,g)
    print("single positive and negative cells agree in transmission")
    for k in np.linspace(.15,3.,23):
        assert abs(transfer(k,[1])-transfer(k,[-1]))<1e-13
    print("n=3 detuning       match T         changed T")
    for delta in (0,.0001,.001,.01,.05):
        a,b=[transfer(pi/2+delta,cells(3,s)) for s in (1,-1)]
        print("%12.4f    %.9f   %.9f"%(delta,a,b))
    # Absence of a reference cell and wrong internal spin are different tests.
    print("n=3 other spin, changed T %.9f"%transfer(pi/2,cells(3,-1),-1))
