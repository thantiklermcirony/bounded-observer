"""Finite differences and Newton extrapolation with exact rational complex arithmetic."""
from fractions import Fraction as F
from math import comb

# A pair represents real and imaginary components.
Z, I = (F(0),F(0)), (F(1),F(0))
def add(a,b):
    return a[0]+b[0], a[1]+b[1]

def mul(a,b):
    return a[0]*b[0]-a[1]*b[1], a[0]*b[1]+a[1]*b[0]

def sub(a,b):
    return a[0]-b[0], a[1]-b[1]

def div(a,b):
    w = norm2(b)
    return mul(a,(b[0]/w,-b[1]/w))

def norm2(a):
    return a[0]**2+a[1]**2

def power(z,m):
    r = I
    for _ in range(m):
        r = mul(r,z)
    return r

def evaluate(p,z):
    r = Z
    for x in reversed(p):
        r = add(mul(r,z),x)
    return r

def circle(t):
    return (1-t**2)/(1+t**2), 2*t/(1+t**2)

def check(nodes,m):
    d = [power(z,m) for z in nodes]
    base,p = [I],[Z]*len(nodes)
    bound = 0
    for j,z in enumerate(nodes):
        assert norm2(d[0]) <= comb(m,j)**2
        bound += 2**j * comb(m,j)
        for i,coef in enumerate(base):
            p[i] = add(p[i],mul(d[0],coef))
        base = [sub(a,mul(z,b)) for a,b in zip([Z]+base,base+[Z])]
        d = [div(sub(d[i+1],d[i]),sub(nodes[i+j+1],nodes[i]))
             for i in range(len(d)-1)]
    assert bound <= (1+2*m)**(len(nodes)-1)
    for z in nodes:
        assert evaluate(p,z) == power(z,m)

    # Also test the finite-difference argument with cancellations on the
    # initial segment. The row is a weighted sum of unit-circle powers.
    weights = [((-1)**j*comb(len(nodes)-1,j),0) for j in range(len(nodes))]
    def sample(t):
        v = Z
        for z,w in zip(nodes,weights):
            v = add(v,mul(w,power(z,t)))
        return v
    row = [sample(j) for j in range(m+1)]
    E2 = max(norm2(x) for x in row[:len(nodes)])
    assert E2 > 0
    for i in reversed(range(len(nodes))):
        for j,x in enumerate(row):
            assert norm2(x) <= (1+2*j)**(2*i)*E2
        if i:
            row = [div(sub(b,mul(nodes[i],a)),(F(2),F(0)))
                   for a,b in zip(row,row[1:])]
    assert all(norm2(x)==norm2(row[0]) for x in row)

tests = 0
for denominator in (1,10**3,10**12):
    for k in range(1,7):
        for m in (k,k+1,2*k+1,4*k+3):
            check([circle(F(i,denominator)) for i in range(k)],m)
            tests += 1
print(tests,"exact complex interpolation checks.")
print("1 to 6 nodes. Rational circle parameters spaced as closely as 1/10^12.")
print("All normalized differences, Newton coefficients, coefficient budgets and extrapolations passed.")
