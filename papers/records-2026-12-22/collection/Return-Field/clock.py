"""Rational inequalities for the derivative clock, plus numerical duration."""
from math import asinh, sqrt, factorial, pi,log
from fractions import Fraction as F
from repair import A,C,Y,delta,mass
eps=F('3e-7')
s=F('1e-6')
def main():
    assert F('1.5')*eps+F(15,4)*eps**2<s
    assert F('.028')**2<A<F('.029')**2
    assert F('.0338')**2<A+C
    assert F('1.53')**2<A/(C*(1+delta))<A/(C*(1-delta))<F('1.54')**2
    def low(x):return sum(x**j/factorial(j) for j in range(1,16,2))
    def up(x):return low(x)+2*x**17/factorial(17)
    assert up(F('1.2'))<F('1.53')<F('1.54')<low(F('1.3'))
    assert F('1.54')**2/Y**3<F('.001')**2
    lower=F(2,3)/F('.029')*F('1.199')
    upper=F(2,3)/F('.028')*F('1.3')
    assert lower*(1-s)*mass/(F(44,7))-2>2**38
    assert upper*(1+s)*mass/F('6.28')+2<2**39
    assert (3-8*eps)*F('.0338')*F('6.28')/((1+s)*mass)>F('6.35e-12')
    assert F('27.9')/2**42<F('6.35e-12')
    assert sum(F('9.29')**j/factorial(j) for j in range(32))>Y
    assert (3+8*eps)*F('9.29')<F('27.9')
    for v in [C*(1+delta),C*(1-delta)]:
        duration=2/(3*sqrt(A))*(asinh(sqrt(A/v))-asinh(sqrt(A/(v*Y**3))))
        print('Duration %.8f, central rate times duration / (2 pi) %.0f'%(duration,mass*duration/(2*pi)))
    print('39 index bits. 42 uniform log-reading bits suffice. Rational checks passed.')
if __name__=='__main__':main()
