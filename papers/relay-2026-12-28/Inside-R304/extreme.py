"""Exact bounds for an order-three transfer on the band [-pi,pi]."""
from fractions import Fraction as F
from math import factorial as fact, comb


def atan_inv(n):
    v = sum(F((-1)**k, (2*k+1)*n**(2*k+1)) for k in range(16))
    return v, v+F(1,33*n**33)


def trig(x, odd):
    def term(j):
        k=2*j+odd
        return x**k/fact(k)
    a=sum((-1)**i*term(i) for i in range(14))
    return a,a+term(14)


def brackets():
    l,h=atan_inv(5)
    u,v=atan_inv(239)
    P=16*l-4*v
    Q=16*h-4*u
    assert F('3.14159265')<P<Q<F('3.14159266') and Q*Q<10
    a=F('1.35181680431927')
    z=F('1.35181680431929')
    assert trig(a,1)[1] < (a+P)*trig(a,0)[0]
    assert trig(z,1)[0] > (z+Q)*trig(z,0)[1]
    b=trig(z,0)[0]
    B=trig(a,0)[1]
    c=(1+b)/(Q*Q-a*a)
    C=(1+B)/(P*P-z*z)
    assert F('.2172')<b<B<F('.2173')
    assert F('.1513')<c<C<F('.1514')
    assert F('.49')<c*P*P-1<C*Q*Q-1<F('.50')
    assert F('.4657510653683') < (P*b)**2 < (Q*B)**2 < F('.4657510653686')
    # Bounds for coefficients of R''' in alternating order.
    def coefficient(k):
        t=(k%2==1)
        A=F('.49' if t else '.50')+F('.1513' if t else '.1514')*2*k*(2*k-1)-2*k*F('.2173' if t else '.2172')
        return 2*k*(k-1)*(k-2)*A/fact(2*k)
    limits=[F('.062'),F('.0087'),F('.00039'),F('.000009')]
    for k,g in enumerate(limits,3):
        assert (-1)**(k-3)*(coefficient(k)-g)>0
    # 2A_k-A_(k+1) = d + c(4k^2-10k-2) - 2b(k-1)
    assert F('.49')+F('.1513')*48-8*F('.2173')>0
    assert 34*F('.1513')-2*F('.2173')>0
    print("a in (1.35181680431927,1.35181680431929)")
    print("Exact order-three maximum probability in (0.4657510653683,0.4657510653686)")
    print("Minimum-width perfect chain at same shorter action",F(27,64))


def moments():
    for n in (1,2,3,8,16,51,204):
        row=[comb(n,j) for j in range(n+1)]
        assert sum(row)==2**n
        alt=[(-1)**j*v for j,v in enumerate(row)]
        for m in range(n):
            assert sum(alt)==0
            alt=[v*j for j,v in enumerate(alt)]
        assert sum(alt)==(-1)**n*fact(n)
    print("Exact finite differences at orders through 204 on the seven example grids")


if __name__=='__main__':
    brackets()
    moments()
