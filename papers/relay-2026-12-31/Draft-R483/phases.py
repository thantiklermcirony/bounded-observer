"""A single transcendental pair score and rational unit-circle substitutes."""
from fractions import Fraction
from math import acos, ceil, cos, pi, sin, sqrt

def test():
    a=acos(pi/2-1)
    q=sqrt(4/pi-1)
    print('One reversible generator. Observed unnormalized squared pair trace at depth 1 = pi.')
    print('q | depth-1 error | depth-100 error bound | witness depth | pair-score difference')
    for d in (10,100,1000,10000,100000,1000000):
        r=Fraction(round(q*d),d)
        c=(1-r*r)/(1+r*r)
        s=2*r/(1+r*r)
        assert c*c+s*s==1
        assert abs(float(2+2*c)-4/(1+float(r)**2))<2e-15
        b=acos(float(c))
        gap=abs(a-b)
        def loss(n):
            return abs(2*cos(n*a)-2*cos(n*b))
        assert all(loss(n)<=2*n*gap+1e-12 for n in range(1,101))
        coeff=2/abs(sin(a))+2/abs(sin(b))+4/abs(sin((a+b)/2))+4/abs(sin((a-b)/2))
        N=ceil(coeff/2)
        assert 4-coeff/N>1
        # Near a half-turn disagreement, choose the best of five actual powers.
        h=round(pi/gap)
        n=max(range(h-2,h+3),key=loss)
        assert 1<=n<=N and loss(n)>3
        print(f'{r} | {loss(1):.7g} | {200*gap:.7g} | {n} | {loss(n):.5f}')
    for i,j in [(1,2),(4,9),(8,33),(17,91)]:
        b=2*pi*i/j
        for N in [1,4,25,200,1000]:
            v=sum((2*cos(n*a)-2*cos(n*b))**2 for n in range(1,N+1))/N
            coeff=2/abs(sin(a))+4/abs(sin((a+b)/2))+4/abs(sin((a-b)/2))
            if 2*i!=j:coeff+=2/abs(sin(b))
            assert v>=4-coeff/N-1e-10
    print('Finite-depth inequalities and 20 checks of the squared-error bound passed.')
if __name__=='__main__':test()
