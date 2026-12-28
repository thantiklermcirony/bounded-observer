"""Certified early cost at q=1/sqrt(2). Standard library, exact rational bounds."""
from fractions import Fraction as F
from math import atan, isqrt, pi, sqrt


def down(x):
    D = 10**15
    y = F(isqrt(x.numerator*D**2//x.denominator), D)
    assert y*y <= x < (y+F(1,D))**2
    return y


def trig(t):
    return (1-t*t)/(1+t*t), 2*t/(1+t*t)


lo = F(21522385, 10**8)
hi = F(21522386, 10**8)
c, s = trig(lo)
assert c*c+s*s == 1 and 0 < c < 1
# Each tangent majorizes sqrt(1-z*z) throughout [-1,1].
# After substitution the upper polynomial is affine in either a or b alone.
stack = [(F(0), c, F(0), c, 0)]
leaves = deepest = 0
while stack:
    x, X, y, Y, depth = stack.pop()
    a, b = (x+X)/2, (y+Y)/2
    u, v, w = [s/down(1-t*t) for t in (a,b,a*b)]
    A, B, C, D = 1+u+v+w, c-u*a, c-v*b, -c-w*a*b
    cap = max(A+B*i+C*j+D*i*j for i in (x,X) for j in (y,Y))
    if cap > 0 and cap*cap < 8:
        leaves += 1
        deepest = max(depth, deepest)
        continue
    assert depth < 35, (x,X,y,Y)
    for i, I in [(x,a),(a,X)]:
        for j, J in [(y,b),(b,Y)]:
            stack.append((i,I,j,J,depth+1))
assert (leaves-1)%3 == 0
print("Rational upper cover", leaves, "rectangles, deepest subdivision", deepest)
c, s = trig(hi)
a, b = F(145107, 10**6), F(882387, 10**6)
assert 0 < a < b < c
witness = 1+c*(a+b-a*b)+s*sum(down(1-z*z) for z in (a,b,a*b))
assert witness > 0 and witness*witness > 8
print("tan(theta) strictly between", lo, "and", hi)
print("Early angles %.11f to %.11f. Late %.11f. Factor %.7f to %.7f" %
      (atan(lo), atan(hi), pi/4, pi/(4*atan(hi)), pi/(4*atan(lo))))

# Twirl all CHSH questions. Raw products transform with the signs indicated.
G = [[F(1),F(2,5)],[F(3,5),-F(1,7)]]
target = (G[0][0]+G[0][1]+G[1][0]-G[1][1])/4
for i in [0,1]:
    for j in [0,1]:
        value = sum((-1)**(v*i+u*j+u*v)*G[i^u][j^v]
                    for u in [0,1] for v in [0,1])/4
        assert value == (-1)**(i*j)*target
print("All four relabelled products checked")
