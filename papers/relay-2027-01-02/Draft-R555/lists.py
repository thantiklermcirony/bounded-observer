"""Exact count examples, no external packages. Each list is a tuple of integers."""
from fractions import Fraction as R
from itertools import product


def add(x, y):
    return tuple(i+j for i,j in zip(x,y,strict=True))


def sub(x, y):
    return tuple(i-j for i,j in zip(x,y,strict=True))


def increment(r, x, y, t):
    return r(add(x,t), add(y,t)) - r(x,y)


def third(f, x, y, t):
    return (f(add(add(x,y),t)) - f(add(x,y)) - f(add(x,t)) - f(add(y,t))
            + f(x) + f(y) + f(t) - f((0,)*len(x)))


def nuisance_example():
    zero = 0,0
    pts = list(product(range(4), repeat=2))

    def q(x):
        u,v = x
        return (u-2*v)**2 + (2*u+v)**2 + (u-v)**2

    def linear(x):
        return 3*x[0]+7*x[1]

    def f(x):
        return 9 + linear(x) + q(x)

    def a(x):
        return 13 + linear(x) - sum(x) + R(q(x),2)

    def r(x,y):
        return 5 + sum(x)+sum(y) + R(q(sub(x,y)),2)

    for x,y,t in product(pts, repeat=3):
        assert min(f(x),a(add(x,y)),r(x,y)) >= 0
        assert f(x)+f(y) == a(add(x,y))+r(x,y)
        assert increment(r,x,y,t) == 2*sum(t)
        assert third(f,x,y,t) == 0
        assert r(add(x,x),add(y,y)) == 2*q(sub(x,y)) + r(add(x,y),add(x,y))
        assert (f(add(x,x))-2*f(x)+f(zero)) == 2*q(x)
        assert f(x)-f(zero)-q(x) == linear(x)
    print(len(pts)**3,"triples passed with a baseline, linear counts and drift")


def parity():
    for x,y,t in product(range(8),repeat=3):
        for phi in (R(0), R(1,2)):
            def a(s):
                return R(s*s,2) + phi*(s%2)

            def r(i,j):
                return R((i-j)**2,2) - phi*((i+j)%2)

            assert min(a(x+y),r(x,y))>=0
            assert a(x+y)+r(x,y) == x*x+y*y
            assert r(x+t,y+t)==r(x,y)
            assert r(2*x,2*y) == 2*(x-y)**2
            assert r(1,0)==R(1,2)-phi
    print("Same n^2 input, different single-token rejection: 1/2 or 0")


def cubic():
    # The rejected score is nonnegative for all nonnegative counts.
    f = lambda x:x[0]**3
    a = lambda x:R(f(x),4)
    r = lambda x,y:f(x)+f(y)-a(add(x,y))
    one = (1,)
    for x,y,t in product([(i,) for i in range(8)],repeat=3):
        assert r(x,y)==R(3,4)*(x[0]+y[0])*(x[0]-y[0])**2
        assert r(x,x)==0
        assert third(f,x,y,t)==increment(r,add(x,y),(0,),t)-increment(r,x,y,t)
    assert third(f,one,one,one)==6
    print("Cubic rival conserves totals and vanishes on the diagonal, third difference",6)


def finite():
    # Only 0..N combined input tokens can be inspected in the finite test.
    for N in (2,4,8,16,32):
        def q(x):
            i,j=x
            return (i+j)**2+R(2*i*j,N)

        def a(x):
            return R(q(x),2)-R(sum(x),4)

        def r(x,y):
            return R(q(sub(x,y)),2)+R(sum(x)+sum(y),4)

        count=0
        for i in range(N+1):
            for j in range(N-i+1):
                for k in range(N-i-j+1):
                    for l in range(N-i-j-k+1):
                        x,y=(i,j),(k,l)
                        assert q(x)+q(y)==a(add(x,y))+r(x,y)
                        assert min(q(x),a(add(x,y)),r(x,y))>=0
                        assert q(add(x,x))==4*q(x)
                        count+=1
        n=N//2
        assert r((n,0),(0,n))==0
        bad=r((n+1,0),(0,n+1))
        assert bad<0
        print("cap",N,"nonnegative pairs",count,"Q(1,-1)",q((1,-1)),
              "R at",N+2,"tokens",bad)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    nuisance_example()
    parity()
    cubic()
    finite()
