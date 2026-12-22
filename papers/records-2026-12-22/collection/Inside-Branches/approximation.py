"""Approximation.md. Python 3.9+ standard library. No Monte Carlo."""
from fractions import Fraction as F
from math import comb, log2, prod, sqrt


def coeff(v):
    B = 2*v**3/(1+3*v*v)
    return v-B, B


v = F(24,25)
alpha, B = coeff(v)
A = 3*alpha


def scheduled(d, ticks):
    return min(F(1), B**d*sum(comb(d+i-1,i)*A**i for i in range(ticks-d+1)))


def random_bound(n, d, ticks):
    """Exact rational upper recurrence for uniform site choices, A+B>=1."""
    assert A+B >= 1 and n >= 2*d
    # Common denominator avoids repeated gcds of the whole array.
    den = n*A.denominator*B.denominator
    a, b = int((A-1)*den/n), int(B*den/n)
    u, unit = [0]*d+[1], 1
    for _ in range(ticks):
        unit *= den
        u = [min(unit,den*u[j]+(2*j+1)*(a*u[j]+b*u[j+1]))
             for j in range(d)]+[unit]
        assert all(0 <= x <= y for x,y in zip(u,u[1:]))
    return F(u[0],unit)


def root_interval(x, depth):
    # Rational enclosure. F is decreasing on [-1,1].
    scale = 10**32
    def update(m):
        return B*m*m-2*alpha*m-alpha
    lo = hi = x
    for _ in range(depth):
        lo,hi = (F((scale*update(hi))//1,scale),
                 F(-((-scale*update(lo))//1),scale))
        assert -1 <= lo <= hi <= 1
    return lo,hi


def witness(depth,nodes):
    # Grid supports suggested by a linear program. The exact weights are
    # determined by these integers. No optimizer is required for verification.
    r = len(nodes)-2
    x = [F(i-200,200) for i in nodes]
    raw = [1/prod(t-s for s in x if s!=t) for t in x]
    w = [p/sum(c for c in raw if c>0) for p in raw]
    assert sum(c for c in w if c>0) == 1 and sum(c for c in w if c<0) == -1
    for k in range(r+1):
        assert sum(c*t**k for c,t in zip(w,x)) == 0
    lo = hi = F(0)
    for c,t in zip(w,x):
        left,right = root_interval(t,depth)
        lo += min(c*left,c*right)
        hi += max(c*left,c*right)
    assert lo*hi>0 and hi-lo < F(1,10**18)
    gap = min(abs(lo),abs(hi))
    print(f"{depth:3d}  {2**(depth+1):12d}  {r:2d}   "
          f"{float(gap):.9f}   {float(gap/2):.9f}")


def threshold(fun):
    l,h = 0.,1.
    for _ in range(55):
        m = (l+h)/2
        if fun(m)<0:
            l = m
        else:
            h = m
    return (l+h)/2


if __name__ == "__main__":
    print("Order = maximum number of spins retained per moment.")
    print("All-time sufficient threshold %.10f" %
          threshold(lambda v: 3*coeff(v)[0]+coeff(v)[1]-1))
    print("v      B/(1-A)     first odd order certifying mean error <=0.01")
    for high in [F(1,5),F(1,4),F(3,10),F(7,20),F(3,8),F(19,50)]:
        a,b = coeff(high)
        z = b/(1-3*a)
        d = next(i for i in range(1,1000) if 100*z**i<=1)
        print(f"{float(high):.3f}  {float(z):.9f}    {2*d-1:2d}")
    print("v=24/25. Scheduled upper bounds, T=d, d+1, d+2")
    for d in [2,4,8,12,16]:
        print(f"d={d:2d}  " + "  ".join(f"{float(scheduled(d,t)):.9f}"
                                          for t in [d,d+1,d+2]))
    print("Uniform independent updates on 100 vertices, v=24/25")
    print("ticks  first odd order with certified bound <=0.01   bound")
    for ticks in [5,10,25,50,100]:
        for d in range(1,51):
            err = random_bound(100,d,ticks)
            if 100*err <= 1:
                print(f" {ticks:3d}                  {2*d-1:2d}                       {float(err):.9f}")
                break
    print("Tree instability threshold %.10f" %
          threshold(lambda v: 4*(1+v)*coeff(v)[0]-3))
    R = 1+4*alpha*(1+v)
    print(f"v=24/25. Slope magnitude {sqrt(R)-1:.10f}, exponent {log2(sqrt(R)-1):.10f}")
    print(f"Cycle separation {sqrt(R-4)/B:.10f}, minimax lower limit {sqrt(R-4)/(2*B):.10f}")
    print("Tree witnesses. Moments exact, root results rounded to 9 decimals.")
    print("  D         sites   r   separation    error floor")
    for depth,nodes in [
        (4,[0,97,258,400]),
        (6,[0,41,122,212,323,400]),
        (8,[0,47,126,200,308,400]),
        (10,[9,46,94,138,179,229,290,347,386,400]),
        (12,[8,46,98,140,174,222,286,345,386,400]),
        (16,[0,4,16,36,62,93,124,147,164,188,224,262,300,333,361,382,396,400]),
        (24,[3,45,106,150,158,205,277,341,385,400]),
        (32,[0,4,16,36,63,94,129,152,154,179,218,258,296,331,360,382,395,400]),
    ]:
        witness(depth,nodes)
