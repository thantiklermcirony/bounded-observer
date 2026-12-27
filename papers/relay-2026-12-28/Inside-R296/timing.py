"""Finite examples for Time.md. Traces are unnormalized."""
from itertools import product
from math import acos, pi, cos, sin, sqrt
from ready import schedule


def mul(x, y):
    a, b, z = x
    p, q, s = y
    return a+p, b+q, z+s+a*q


def power(x, n):
    a, b, z = x
    return n*a, n*b, n*z+n*(n-1)//2*a*b


def bracket(x):
    a, b, z = x
    j = a if (b,z) >= (0,0) else a-1
    assert (j,0,0) <= x < (j+1,0,0)
    return j


def adjusted(p, n, c=1.):
    shift = 2*sin(acos(1-c)/(2*n))
    return max(0.,sqrt(p)-shift)**2


def main():
    words = list(product(range(-2,3), repeat=3))
    checks = 0
    for x,y in product(words, repeat=2):
        xy, yx = mul(x,y), mul(y,x)
        assert xy[0] == yx[0] == x[0]+y[0]
        if xy != yx:
            checks += 1
        for n in (1,2,5,23):
            u,v,z = power(x,n), power(y,n), power(xy,n)
            lo, hi = sorted((mul(u,v),mul(v,u)))
            assert lo <= z <= hi
            i,j = bracket(u),bracket(v)
            assert (i+j,0,0) <= z < (i+j+2,0,0)
            assert i <= n*x[0] <= i+1
    print(len(words)**2,'integer Heisenberg pairs,',checks,'noncommuting. Four brackets each.')
    # A quiet representation depends on the first coordinate only.
    assert all(2-2*cos(x[0]*pi/3) <= 1+1e-14 for x in words if (0,0,0)<=x<=(1,0,0))
    for d in range(2,31):
        for j in (1,2):
            w = d-1+complex(cos(2*pi*j/3),sin(2*pi*j/3))
            assert abs(d-w.real-1.5)<1e-12
            assert abs(d*d-abs(w)**2-3*(d-1))<1e-11
    print('Three-cycle saturates both caps in dimensions 2 through 30.')
    # m+n sqrt(2)=(sqrt(2)-1)^k lies above zero. Exact coefficient checks.
    m,n=1,0
    for k in range(1,51):
        m,n=2*n-m,m-n
        assert m*m-2*n*n == (-1)**k
        if n%3: last=k
    print('Dense example, nontrivial phase at k =',last, 'time %.3g'%((sqrt(2)-1)**last))
    for c in (.001,.5,1.,1.49):
        beta = acos(1-c)
        for n in (2,8,32,128,512):
            assert max(1-cos(beta*j/n) for j in range(n+1)) <= c+1e-14
            for k in range(4097):
                angle = k*pi/4096
                if angle > beta/n+1.e-12:
                    # Check the first step that must fail the cap.
                    j = int(beta/angle)+1
                    if j*angle<=beta+1e-13: j+=1
                    assert j<=n and 1-cos(j*angle)>c-1.e-13
    print('Finite residual check, c = 1, with private choices')
    for eps in (0.,.001,.01,.03,.04):
        p,_ = schedule(eps)
        print('failure %.4f'%eps, 'ideal %.11f'%p, 'N=100 %.11f'%adjusted(p,100), 'N=500 %.11f'%adjusted(p,500))


if __name__ == '__main__':
    main()
