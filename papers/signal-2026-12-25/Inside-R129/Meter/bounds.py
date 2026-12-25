"""Rational upper bounds, including a certificate on the full connecting ramp."""
from fractions import Fraction as F
from math import comb
W=2**20
P=W**4
m=F(99,100)
pi=F(22,7)
hi=F(1415,1000)
d=F(1,10**8)+F(10**6,P)
assert hi**2>2 and F(1414,1000)**2<2
assert 35*pi/16/F('1.414')<5 and 1-F(517,P)>m and 2*m**3>1
assert 2*m>1
B=20*pi
tail=((hi*B+B*B/(4*P))/1024)**10
assert 1-tail**2>m
assert pi*512/(2*m**2)<2000 and F(512,2)/m**2<600
# S5' <= 15/8 and |S5''| <= 6. |t'|<=8/(7W), |t''|<=16/(7 W^2).
assert 3*F(15,8)*F(8,7)<7
assert 3*(6*F(8,7)**2+F(15,8)*F(16,7))<40
assert 7/(4*m)<2 and 40/(4*m)+49/(4*m*m)<24
assert (4+7*32)/4<60 and 60*F(14,6)<150
assert (4+F(512,P))/m<1+F(8,5)+F(8,5)**2/2+F(8,5)**3/6
g=90/(4*m)
assert (g/(1-g/P))*(1+F(150,P*W))+F(150,W)<200
assert 200+9*2025<10**6
assert (4+2*d)**2<25*m and 5+16*hi/m+F(600,10**6)<32
assert 2*(1+F(200,P))**2/m<F('2.1')
assert F(31,10)*12+F(3,P)<40
assert F(9,2)-9*32*d-F(40,W)>=4
assert 16*8**2/m<1100 and 144+1100*d<150
# For ordinary gates bound |dot g|, |ddot g|, using a <= 9W.
u=F(9*W*12*5,P)
v=u+F((9*W)**2*120*5,P)
assert 5*u+v<4*m and u<m

# m = 1 + D (1-S5(t)) + q/2P is affine in D, so check D=0 and 3.
# dot t = 8/7-t. dot m=-D S5' dot t, ddot m=-dot m-D S5''(dot t)^2.
def add(p,q):return [a+b for a,b in zip(p,q)]
def scale(c,p):return [c*a for a in p]
def dot(p):return add([i*F(8,7)*a for i,a in enumerate(p)][1:]+[0],[-i*a for i,a in enumerate(p)])
def bern(p):
    # Degree elevation to 120. Coefficients bound polynomial over [0,1].
    return min(sum(a*F(comb(k,i),comb(120,i)) for i,a in enumerate(p)) for k in range(121))
for D in [0,3]:
    p=[m+D,0,0,-10*D,15*D,-6*D]
    d1=dot(p)
    d2=dot(d1)
    bounds=[bern(add(scale(2,p),d1)),bern(add(scale(4,p),add(scale(-5,d1),d2))),
            bern(add(scale(8,p),add(scale(2,d1),scale(-1,d2))))]
    print('Ramp D',D,'lower bounds',*[format(float(k),'.8f') for k in bounds])
    assert min(bounds)>0
for j,mis in [(20,F(1,10**8)),(30,F(1,10**10)),(35,F(0))]:
    err=150*(mis+F(10**6,2**(4*j)))+F(21,2**j)
    print('W=2^%d'%j,'mismatch',float(mis),'event budget',format(float(err),'.12g'))
print('PASS')
