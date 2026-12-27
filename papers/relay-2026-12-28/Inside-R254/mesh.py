"""Finite survey arithmetic and secant tests for R254."""
from fractions import Fraction as F
from random import Random
from routes import travel,ball,hidden,stretched,add,mul,X,Y,Z
from itertools import product

def bound(k,b,raw,m):
    n=3
    delta=F(n,k)
    rest=F(n-1,2)*raw+delta
    assert m>rest
    gap=raw+4*rest/(1-b)**2
    E=(n-1)*(1-b*b)/(2*b)*gap+(1/b+2)*delta
    C=2*(1+b)*E+(n-1)*b*b/(1-b)**2
    return rest,C,C/(m*m)
def grid(k):
    for i in range(-k,k+1):
        for j in range(abs(i)-k,k+1-abs(i)):
            l=k-abs(i)-abs(j)
            yield (i/k,j/k,l/k)
            if l:yield (i/k,j/k,-l/k)

def run():
    for k in range(1,41):
        assert sum(1 for x in grid(k))==4*k*k+2
    print('Hypothetical survey designs. No enumeration of the large grids.')
    print('Three axes, lower bound m=1/2. Raw rest and moving gaps at most 1e-6 in reference time units.')
    for k,b in [(3000,F(1,10)),(30000,F(1,20)),(300000,F(1,25))]:
        rest,C,eta=bound(k,b,F(1,10**6),F(1,2))
        print(f'k {k}, points {4*k*k+2}, rest {float(rest):.7f}, absolute {float(C):.7f}, relative {float(eta):.7f}')
    assert eta<F(1,20)
    r=Random(254)
    count=0
    for N,axis in product([ball,hidden,stretched,lambda x:max(map(abs,x))],[X,Y]):
        for b in (.04,.1,.29):
            v=mul(axis,b)
            for _ in range(50):
                z=tuple(r.uniform(-1,1) for i in range(3))
                a=N(z)
                y=add(z,v,a)
                t=travel(N,v,y)
                other=travel(N,v,mul(y,-1))
                h=b*(t+other)
                z2=add(z,axis,h)
                assert abs(other-a)<1.e-12 and abs(t-N(z2))<1.e-12
                assert h<=2*b*N(z)/(1-b)+1.e-12
                sec=(t*t-a*a)/(2*h)
                odd=(t-a)/2
                assert abs(sec-b*odd-(1-b*b)*odd/b)<1.e-11
                count+=1
    print(count,'secant identities checked, including a norm with corners.')
if __name__=='__main__':run()
