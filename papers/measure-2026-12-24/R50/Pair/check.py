"""R50. Two initial quadratures coupled to the same expanding metric.

Run with Python 3, standard library only. Exact margins precede an RK4
diagnostic. Each calibration uses the coarse run, then a finer replay.
"""

from fractions import Fraction as Q
from itertools import product
from math import atan, cos, hypot, log, pi, sin, sqrt

if not __debug__:
    raise RuntimeError("Enable assertions")


def margins():
    rate = Q(32 * 16384**2, 4 * 20_000_000_000)
    assert rate < Q("0.108")
    drift = Q("0.108") * Q("0.14")
    assert Q("1.26") / (1 - drift) < Q("1.28")
    assert 1 - drift > Q(".98") and 1 - drift/10 > Q(".9984")
    assert Q(".9984") * (Q("3.14159") - Q("2.6")) > Q(".5407")
    # sin(2.6) = sin(pi - 2.6) > sin(.54) >= .54 - .54^3/6.
    assert Q(".54") - Q(".54")**3/6 > Q(".51")
    lower = Q(".98")**2 * (Q("1.51") / Q("1.28") - 1)
    norm = Q(680,4096) / lower
    ball = (340 - Q(4096,1000)) * (1-Q(1,88))
    assert lower > Q(".172") and norm < Q(".964") and ball > 330
    print("Exact inequalities verified. Decimal diagnostics:")
    print(f"determinant lower bound {float(lower):.9f}, coefficient norm upper bound "
          f"{float(norm):.9f}, ball margin after 0.001 error {float(ball)-330:.6f}")


def primitive(x):
    return (log(1+x)/3 - log(x*x-x+1)/6 + atan((2*x-1)/sqrt(3))/sqrt(3))


w = pi/(primitive(1)-primitive(2**(-1/3)))


def rk4(rhs,u,y,dt):
    def advance(k,a):
        return tuple(p+a*q for p,q in zip(y,k))
    a = rhs(u,y)
    b = rhs(u+dt/2,advance(a,dt/2))
    c = rhs(u+dt/2,advance(b,dt/2))
    d = rhs(u+dt,advance(c,dt))
    return tuple(p+dt*(q+2*r+2*s+t)/6 for p,q,r,s,t in zip(y,a,b,c,d))


def evolve(R, N, steps):
    T, I, M = .6*R, .32*R, 4096/R**2
    # B,b,s, the rows of F, and the two accumulated rows of the gate matrix.
    state = (1.,1.,0., 1.,0.,0.,1., 0.,0.,0.,0.)
    edges = (0.,T,2.6-T,2.6,pi)
    worst = 0.
    freeze = {}
    for block,(start,stop) in enumerate(zip(edges,edges[1:])):
        def rhs(u,y):
            B,b,_,f,g,r,t = y[:7]
            h = sqrt((1+b**-3)**2 + w*M*M*(f*f+g*g+r*r+t*t)/(4*N*b*b))
            bd = B*b*h/w
            a = B/b
            x = (u-start)/T
            W = 16*x*x*(1-x)**2*a/I if block in (0,2) else 0.
            L,H = (W,0.) if block == 0 else (0.,W)
            return (B**2*(1+B**-3)/w,bd,a,a*r,a*t,-a*f-2*bd*r/b,
                    -a*g-2*bd*t/b,L*r,L*t,H*r,H*t)

        count = steps*(6 if block==1 else 1)
        dt = (stop-start)/count
        for i in range(count):
            state = rk4(rhs,start+i*dt,state,dt)
            B,b,s,f,g,r,t = state[:7]
            worst = max(worst,abs(b*b*(f*t-g*r)-1))
            assert .98 < B/b < 1+1e-12 and 1 < b < 1.28
            assert hypot(f,r) < 1+1e-12 and hypot(g,t) < 1+1e-12
            for k,value in freeze.items():
                assert state[k] == value
        if block in (0,2):
            for k in (7+block,8+block):
                freeze[k] = state[k]
    assert abs(B-2**(1/3)) < 1e-10 and s >= .98*pi and worst < 1e-9
    return state,worst


def rotation(x,y):
    z = sqrt(1-x*x-y*y)
    matrix = ((1-x*x/(1+z),-x*y/(1+z),-x),
              (-x*y/(1+z),1-y*y/(1+z),-y),(x,y,z))
    for i,j in product(range(3),repeat=2):
        assert abs(sum(row[i]*row[j] for row in matrix)-(i==j)) < 1e-14
    return matrix


def run(R, scale):
    N = scale*(.5/R)**4
    coarse,_ = evolve(R,N,128)
    fine,wr = evolve(R,N,256)
    a,b,c,d = coarse[7:]
    det = a*d-b*c
    assert det > .172
    diff = max(abs(i-j) for i,j in zip(coarse,fine))
    print(f"R={R:.3f}, N={N:.3e}, b(pi)={fine[1]:.9f}, s(pi)={fine[2]:.9f}, "
          f"det={det:.9f}, Wronskian defect={wr:.2e}, step difference={diff:.2e}")
    print(f"  gate rows [{a:+.8f}, {b:+.8f}] [{c:+.8f}, {d:+.8f}]")
    for D,E in product((1,-1),repeat=2):
        x = (d*D-b*E)*340/(4096*det)
        y = (a*E-c*D)*340/(4096*det)
        assert hypot(x,y) < .964
        row = rotation(x,y)[2]
        one,two = (4096*(row[0]*fine[i]+row[1]*fine[i+1]) for i in (7,9))
        assert max(abs(one-340*D),abs(two-340*E)) < 1e-5
        print(f"  {D:+d},{E:+d}  c=({x:+.7f},{y:+.7f})  scaled replay "
              f"{one:+.7f}, {two:+.7f}")
    assert diff < 1e-8


if __name__ == "__main__":
    margins()
    print("Numerical diagnostics. Endpoint argument is reference u. RK4 128/256.")
    for radius,scale in ((.5,2e10),(.125,2e10),(.5,1e24)):
        run(radius,scale)
