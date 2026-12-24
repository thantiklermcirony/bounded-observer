"""Exact integer threshold for 90 percent, equal momentum bins, scale 25."""
from fractions import Fraction as R
from math import comb,factorial,isqrt
import sympy as sy
t=sy.Symbol('t')
h=10*t**3-15*t**4+6*t**5
def moment(n):
    return 21+2*sum(R(int(c),i+1) for i,c in enumerate(reversed(sy.Poly(h**n,t).all_coeffs())))
delta=2**20
d=10**26
v=isqrt(2*d*d)
# Factor out sqrt(2) in the odd part of the inverse square root.
a=delta*sum(R(comb(2*n,n),4**n)*R(1,512)**n*moment(n) for n in (1,3,5))
lo=R(v,d)*a
hi=R(v+1,d)*(a+delta*23*R(1,512)**7*R(512,511))
L=R('31859.47796')
H=R('31859.47799')
assert L<lo<hi<H
# |G'| <= alpha G, Gmax <= H + alpha Gmax, since |x|<=1.
alpha=R(3,2)*R(1,2**20)/R('1.99')
assert 2-R(1,256)-R(1,2**20)>R('1.99')
assert alpha*H/(1-alpha)<R('.025')
def sinc(x,n):
    return sum((-1)**j*x**(2*j)/factorial(2*j+1) for j in range(n+1))
assert H/20000<R(8,5) and sinc(R(8,5),3)>R(1,2)
assert R(20000,1)/L+R(5,5733)<R('0.79999')
assert (3+2*5732)/(delta*R(1,256)*21/6)<R('0.79999')
error=R('0.025')/20000+R(9,20000**2)+R(72,10**14)
upper=(1+sinc(L/28166,8)+error)/2
lower=(1+sinc(H/28167,9)-error)/2
assert upper<R('0.899996')<R(9,10)<R('0.900001')<lower
print('Central absolute slope in (31859.47796,31859.47799), variation from center < 0.025')
print('For K >= 20000, error in contrast < %.10f'%float(error))
print('For all K <= 28166, success < 0.899996')
print('At K = 28167, success > 0.900001')
print('First equal-width bin count to reach 90 percent: 28167')
