"""R190: rational checks for Source.md. Only the Python standard library."""
from fractions import Fraction as F
from math import factorial

if not __debug__:
    raise RuntimeError("Use Python with assertions enabled.")


def moment(j):
    return F(4**(3*j) * factorial(3*j)**2, factorial(6*j+1))


B1, B2 = moment(1), moment(2)
D = F(1,40)
assert F(5,4)+D < F(7,6)**2
assert (33-32*F(6,7))*81*D*B1/2 < 3
assert 4-(4*2*4+2**2*24)*D > 0
assert 8-(2*4+2**2*24)*D > 0
w0 = F(1,4)*F(6,7)**3
gap = F(6,13)*F(6,7)**3*B2/B1
mass = 32*w0*F(3,4)*D*B1
error = 2*F(22,7)/mass
gain = 2*error/((gap-F(1,8))*D)
bound = F(0)
for j in range(4):
    term=F(1)
    for i in range(4):
        if i<j:
            term *= F(2,3**(j-i)-2)
        if i>j:
            term *= F(3**(i-j),3**(i-j)-2)
    bound += term
radius = bound*(error+gain*D/2)+gain*F(5,4)
assert gap > F(216,1000)
assert mass > F(43,1000)
assert error < 146
assert 2*146/((F(216,1000)-F(1,8))*D) < 129000
assert bound < 14
assert 14*(146+129000*D/2)+129000*F(5,4) < 186000
assert gain < 129000 and radius < 186000
print("Stress, phase unwrapping and alternating pulse bounds passed.")
print("High coefficient >= %.5f. Low <= 0.12500." % float(gap))
print("Minimum phase weight >= %.5f. Extrapolation sum <= %.2f." %
      (float(mass), float(bound)))
print("Conservative multipliers for gain ratio and radiation: 129000, 186000.")

# Recover constants of all four basis monomials at distinct positive nodes.
for start in range(64):
    xs = [3**j*(1+F(1+(start*(2*j+3) % 64),65)) for j in range(4)]
    weights = []
    for x in xs:
        w = 1-x/sum(xs)
        for y in xs:
            if x != y:
                w *= -y/(x-y)
        weights.append(w)
    assert sum(map(abs,weights)) <= bound
    for power in (0,1,2,4):
        assert sum(w*x**power for w,x in zip(weights,xs)) == int(power == 0)
print("64 interior node examples verified on all four basis functions.")


def phase(root, degree):
    """Last window, constant R=root^2, common gain 32."""
    result, coef = F(), F(1)
    for h in range(1,degree+1):
        coef *= F(3-2*h,2*h)
        result += coef * (D/root**2)**h * moment(h)
    return 32*81*root*result


a, b = F(1), F(33,32)
assert b*b-a*a == F(65,1024)
lo, hi = phase(a,6)-phase(b,7), phase(a,7)-phase(b,6)
assert F(44284,100000) < lo <= hi < F(44285,100000)
assert lo/(2*F(22,7)) > F(7,100)
print("Reference contrast 65/1024. Last phase gap (0.44284, 0.44285) radians.")
print("Last marginal total variation > 0.07.")
