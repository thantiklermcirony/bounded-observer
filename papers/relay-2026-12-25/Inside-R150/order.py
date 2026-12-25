"""Order-only test, rational trajectories including deliberate failures."""
from fractions import Fraction as F
from itertools import product
from random import Random

def iterate(A,b,t,n):
    for _ in range(n):
        t=A*t+b
    return t

def interval(A,b,s,h,n):
    return (iterate(A,b,s,n),iterate(A,b,s+h,n))

def inside(p,q):
    return q[0]<p[0]<p[1]<q[1]

def example():
    f=interval(F(2),9,0,1,1)
    t=F(19,2)
    assert inside((t,t+1),f)
    print('launch 0,1 | first fast returns 9,11 | next launch 9.5,10.5')
    for m,n in ((3,2),(5,3)):
        p=interval(F(2),9,t,1,m)
        q=interval(F(4),27,0,1,n)
        assert inside(p,q)
        print('rounds',m,n,'| intermediate',q[0],'< fast',*p,'< intermediate',q[1])
        for k in range(1,24):
            phi=lambda x: x**k+3*x+1
            assert inside(tuple(map(phi,p)),tuple(map(phi,q)))
    print('46 nonlinear and linear order checks')
    # Same ratio at rest under a different frame. The relay-side fast
    # stretch is two, intermediate stretch 5/2. Unequal launch gaps
    # can fake both nesting tests, including the check of recession.
    t=F(19,2)
    p=interval(F(2),9,t,F(1,4),3)
    q=interval(F(5,2),F(13),0,1,2)
    # Align first endpoints with a fixed additional route offset.
    shift=p[0]-q[0]-1
    q=interval(F(5,2),F(13)+shift/F(7,2),0,1,2)
    assert inside(p,q) and inside((t,t+F(1,4)),f)
    print('Control: unequal launch gaps can fake the order at equal rest ratios')

def general():
    count=0
    for m,n in ((3,2),(5,3),(4,3),(7,4),(9,7)):
        r=F(m,n)
        a=r/(r-1)
        for i in range(1,401):
            x=1+F(i,401)*(a-1)
            B=x*(a-1)/(a-x)
            B2=1+r*(x-1)
            assert B2**n < x**m < B**n
            count+=1
    print(count,'strict sender and relay comparisons')
    rng=Random(150)
    for i in range(500):
        L,c,R=sorted(F(x,10) for x in rng.sample(range(1,51),3))
        L=-L
        D=F(rng.randint(1,50))
        m,n=rng.choice([(3,2),(5,3),(7,4)])
        C,Rt=1/c-1/L,1/R-1/L
        d0=F(rng.randint(1,10))
        z,t=F(rng.randint(0,3)),F(rng.randint(0,3))
        first=n*((d0+D)*C+z)+m*(d0*Rt+t)
        second=n*(d0*C+z)+m*((d0+D)*Rt+t)
        assert first-second==D*(n*C-m*Rt)
        assert (first<second)==(C/Rt<F(m,n))
    print('500 stationary route comparisons with independent constant delays')
    print('PASS')

if __name__=='__main__':
    example()
    general()
