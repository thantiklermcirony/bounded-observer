"""Conservative rigorous constants for the launch-energy test.
All arithmetic used in the bounds is rational, with 3 < pi < 22/7.
"""
from math import prod, factorial, comb
from fractions import Fraction as F


def add(a,b):
    return [(a[i] if i<len(a) else 0)+(b[i] if i<len(b) else 0)
            for i in range(max(len(a),len(b)))]


def times(a,r,b):
    return add([x*r for x in a],[0]+[x*b for x in a])


def deriv(p):
    return [i*x for i,x in enumerate(p) if i]


def at(p,j):
    return sum(x*j**i for i,x in enumerate(p))


def bound(p,j):
    # l1 bound after translating from x to j+y with |y|<=1/2
    val = F(0)
    for i in range(len(p)):
        val += abs(at(p,j))/factorial(i)/2**i
        p = deriv(p)
    return val


def interpolate(values):
    p = []
    for j,val in values.items():
        row = [val]
        for k in values:
            if k!=j:
                row = times(row,F(-k,j-k),F(1,j-k))
        p = add(p,row)
    assert all(at(p,j)==val for j,val in values.items())
    return p


def constant(d):
    grid = range(d+1)
    inner = range(1,d)
    target = {j:(-1)**j*(j-F(d,2)) for j in grid}
    A = interpolate(target)
    assert A[-1]==0
    D = deriv(A)
    C = interpolate({j:(-1)**j-at(D,j) for j in inner})   # pi B
    assert sum(comb(d,j)*(j-F(d,2)) for j in grid)==0
    pi = F(22,7)
    k,m = F(0),F(0)
    for j in grid:
        a,b,c = [bound(f,j) for f in (A,D,deriv(D))]
        u,v,w = [bound(f,j) for f in (C,deriv(C),deriv(deriv(C)))]
        m = max(m,a+u/3)
        lower = 2*prod((abs(j-r)-F(1,2))/r for r in inner if r!=j)
        if j in (0,d):
            ratio = (1+b+pi*a+v/3+u)/lower
        else:
            # Exclude the factor |x-j|/j in A_d.
            ratio = (c+2*pi*b+pi**2*a+w/3+2*v+pi*u)*j/(2*lower)
        k = max(k,ratio)
    return k+m


if __name__=='__main__':
    print('d   ceiling of a sufficient C_d     upper bound on spread/W per delta')
    for d in range(1,13):
        raw = constant(d)
        upper = -(-raw.numerator//raw.denominator)
        assert upper>=raw
        print(f'{d:2}  {upper:12}                        {2*upper}/{d}')
    print('Exact interpolation, derivative matching and rational estimates passed.')
