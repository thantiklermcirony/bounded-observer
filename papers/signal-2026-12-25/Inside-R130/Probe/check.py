"""Certified synthetic intervals, standard library only. See Example.md."""
from fractions import Fraction as Q
from math import factorial, floor, ceil

if not __debug__:
    raise RuntimeError('Enable assertions')

# Round every elementary interval operation outwards.
N = 10**28
class I:
    def __init__(self,a,b=None):
        b = a if b is None else b
        assert a <= b
        self.l, self.h = Q(floor(a*N),N), Q(ceil(b*N),N)
    def __neg__(a): return I(-a.h,-a.l)
    def __add__(a,b):
        b = box(b)
        return I(a.l+b.l,a.h+b.h)
    __radd__ = __add__
    def __sub__(a,b): return a+(-b)
    def __rsub__(a,b): return -a+b
    def __mul__(a,b):
        b = box(b)
        v = [x*y for x in (a.l,a.h) for y in (b.l,b.h)]
        return I(min(v),max(v))
    __rmul__ = __mul__
    def __truediv__(a,b):
        b = box(b)
        assert b.l*b.h > 0
        return a*I(1/b.h,1/b.l)
    def __repr__(a): return f'[{float(a.l):+.5e}, {float(a.h):+.5e}]'

def box(a): return a if isinstance(a,I) else I(a)
def pm(e): return I(-e,e)
def arctan(q):
    s = sum((-1)**i*q**(2*i+1)/(2*i+1) for i in range(30))
    return I(s,s+q**61/61)

pi = 16*arctan(Q(1,5))-4*arctan(Q(1,239))
rt = I(Q(14142135623730950488016887242,N),Q(14142135623730950488016887243,N))
assert rt.l**2 < 2 < rt.h**2
beta = I(1)/rt
W = 2**20
P = W**4
L = 9*W
b = Q(1,2)
D = Q(10**6,P)
assert Q(35,1)/(4*Q(99,100)) < 9
assert Q(9,P)/(1-Q(9,P)) < Q(10,P)
assert (1+Q(600,P))**2*(1+Q(10,P))-1 < Q(2000,P)
assert Q(1059**2,4) < 300000
assert (8*beta-2*D-pi).l > 0
assert (pi*rt + pm(2*D)*rt).h < Q(445,100)
assert (pi*rt + pm(2*D)*rt).l > Q(444,100)
assert (4*(pi+4*D+Q(2000,P))).h < 16
assert (beta-Q(40,P)).l > Q(1,4)
assert 40*16+2000+4*10**6 < 5*10**6

def trig(x,start):
    s = I(0)
    # Taylor through degree 44. |derivative| <= 1.
    for j in range(start,45,2):
        s += Q((-1)**(j//2),factorial(j))*x**j
    return s+pm(x**45/factorial(45))

def cot(x):
    assert 0 < x.l <= x.h < pi.l
    def at(y): return trig(y,0)/trig(y,1)
    return I(at(x.h).l,at(x.l).h)

def flat(r):
    # Use the flat interior solely to generate possible data.
    return (r*pi+pm(5*D))*rt/L

def measure(i,k,tol):
    r = Q(i,10)
    expected = flat(r)
    unit = Q(1,10**k)
    j = round((expected.l+expected.h)/2/unit)
    dx = j*unit+pm(unit/2)
    assert dx.l <= expected.l <= expected.h <= dx.h
    # Everything below here is independent of the chosen interior.
    phase = pi*(r+pm(tol))-dx*b*beta+pm(4*D)
    x = L*dx
    m = beta*cot(phase)
    return x,x*m

def radius(M):
    # Exact inverse of the midpoint matrix by elimination.
    n = len(M)
    a = [[(x.l+x.h)/2 for x in row]+[Q(i==j) for j in range(n)]
         for i,row in enumerate(M)]
    for j in range(n):
        i = max(range(j,n),key=lambda k:abs(a[k][j]))
        if a[i][j] == 0: return None
        a[i],a[j] = a[j],a[i]
        a[j] = [x/a[j][j] for x in a[j]]
        for i in range(n):
            if i != j:
                a[i] = [x-a[i][j]*y for x,y in zip(a[i],a[j])]
    R = [row[n:] for row in a]
    for i in range(n):
        for j in range(n):
            assert sum(R[i][k]*(M[k][j].l+M[k][j].h)/2 for k in range(n)) == (i==j)
    errors = [sum((x.h-x.l)/2 for x in row) for row in M]
    return max(sum(abs(x)*e for x,e in zip(row,errors)) for row in R)

def witness(rows,cols,values):
    u,v = values[5]
    def reduced(i):
        x,g = values[i]
        return x,(g-v)/(x-u)
    def entry(i,j):
        x,g = reduced(i)
        y,f = reduced(j)
        return (g-f)/(x-y)
    return radius([[entry(i,j) for j in cols] for i in rows])

def test(k,tol):
    values = {i:measure(i,k,tol) for i in range(1,10)}
    best = 1
    for a,b_ in [([2],[8]),([1,7],[3,9]),([1,4,8],[2,6,9]),
                 ([1,3,6,8],[2,4,7,9])]:
        d = witness(a,b_,values)
        if d is not None and d < 1: best = 1+len(a)
        print('  size',len(a),'norm bound',f'{float(d):.6g}' if d is not None else 'unresolved')
    print(' shift decimals',k,'ratio error',float(tol),'at least',best,'including baseline')
    return best

if __name__ == '__main__':
    print('First return 4.44 < t* < 4.45, angle tolerance 4D =',f'{float(4*D):.6g}')
    print('Synthetic shifts at 15 decimal places, i/10 of return')
    for i in range(1,10):
        x,g = measure(i,15,0)
        print(i,f'{float((x.l+x.h)/(2*L)):.15f}',g)
    bounds = [test(k,0) for k in (8,9,10,11,12,13,14,15,16,18,21)]
    knob = [test(18,Q(1,10**k)) for k in (2,3,4,5,6,7,8,9,10,12)]
    print('Exact ratio grid',bounds)
    print('18 decimal grid with ratio error',knob)
    assert bounds == [2,2,3,3,4,4,5,5,5,5,5]
    assert knob == [2,2,3,3,4,4,5,5,5,5]
