"""Algebra and finite band checks. The geometric existence proof is in Band.md."""
from fractions import Fraction as F
from math import sqrt,pi
from itertools import product

def rational():
    count=0
    for a,u,P,d,s,T in product([F(1),F(3,2)],[F(2,3),F(1),F(3,2),F(2)],
            [F(1,2),F(1),F(2),F(4)],[F(0),F(1),F(3)],[F(-1),F(1,3),F(2)],[F(1,4),F(1),F(4),F(16)]):
        t=s**2/(P*u)**2
        budget=u*u+2*a**3/u-3*a*a+t
        if budget>T:continue
        p=(P+d)/2
        q=(P-d)/2
        H2=(1+u*u+2*a**3/u+t)/6+u*u*(p*p+p*q+q*q)/3
        X2=3*s*s/2
        for m in [T,t]:
            # proof of the factorization for any positive reference m
            rhs=(1+3*a*a)/6+(m+X2/m)/6+(u-a)**2*(u+2*a)/(6*u)
            rhs+=((t-m)**2*X2/(t*m*m)+(m-t)*(X2/(m*m)-1))/6+u*u*d*d/12
            assert H2==rhs
        count+=1
    print('Exact rational admissible cases',count)
    assert count>200

def finite(T,g,L,V):
    # w=a=|s|=1. Choose the optimal dual parameter at this gamma.
    beta=max(1.,sqrt(g/2)/T)
    D=(3-g)/(4-g)
    penalty=8*pi*sqrt(T)/V+2*pi*pi/(D*L*L)
    return (4+beta*sqrt(2*g)-(beta*beta-1)*T-penalty)/6

def main():
    rational()
    print('a=w=|s|=1. Optimum and sample finite lower bounds in squared rates.')
    for T in [.25,1.,sqrt(1.5),2.,8.]:
        t=min(T,sqrt(1.5))
        k=1/(2*sqrt(t))
        H2=2/3+t/6+1/(4*t)
        dual=max(1.,sqrt(1.5)/T)
        assert abs(H2-(4+dual*sqrt(6)-(dual**2-1)*T)/6)<1.e-13
        assert abs(k*k-dual/(2*sqrt(6)))<1e-14
        assert 2+t/2<=2+T/2
        print('T=%7.5f k=%9.6f H^2=%9.6f recurrence curvature=%9.6f'%(T,k,H2,-k*k))
        last=-float('inf')
        for L in (2,10,100,1000,10000):
            # This is a test of the inequality for hypothetical certified band sizes.
            v=L**3
            best,g=max((finite(T,3-j/L,L,v),3-j/L)
                       for j in [i/20 for i in range(1,401)] if j<3*L)
            assert last<best<H2
            last=best
            print('  L=%5d  V=L^3  gamma=%.5f  lower=% .6f  gap=% .6f'%(L,g,best,H2-best))
        assert H2-last<.001
if __name__=='__main__':main()
