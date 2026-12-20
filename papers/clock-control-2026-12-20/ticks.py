"""Independent exact simulation with real and imaginary fractions, standard library."""
from fractions import Fraction as F
from math import exp, log
import sys

N=26
start=17
zero=[F(0)]*N
ones=[F(1)]*N


def proj(x,offset):
    y=zero.copy()
    for j in range(offset,N-1,2):
        y[j]=(x[j]-x[j+1])/2
        y[j+1]=-y[j]
    return y


def delta(x):
    return [a-b for a,b in zip(proj(x,0),proj(x,1))]


def step(a,b):
    for j in (0,1):
        p,q=proj(a,j),proj(b,j)
        a=[x-y-z for x,y,z in zip(a,p,q)]
        b=[x+y-z for x,y,z in zip(b,p,q)]
    return a,b


def power(a,b):
    return [(x*x+y*y)/N for x,y in zip(a,b)]


def regions(m):
    return (sum(m[:12]),sum(m[12:14]),sum(m[14:]))


def read(k,sgn):
    a,b=ones.copy(),zero.copy()
    a[start]=F(3,5)
    b[start]=-sgn*F(4,5)
    for _ in range(k):
        a,b=step(a,b)
    m=power(a,b)
    assert sum(m)==1
    assert all((a[j],b[j])==(1,0) for j in range(N) if abs(j-start)>2*k)
    return regions(m),power(delta(a),delta(b))


def h(x):
    return -float(x)*log(float(x))-float(1-x)*log(float(1-x))


def run():
    if not __debug__:
        sys.exit("Enable assertions.")
    assert step(ones,zero)==(ones,zero) and delta(ones)==zero
    # Compare columns of DU and UD for D=(P-Q)^2.
    for j in range(N):
        e=zero.copy()
        e[j]=F(1)
        a,b=step(e,zero)
        assert (delta(delta(a)),delta(delta(b)))==step(delta(delta(e)),zero)
    print('26 sites | 12 + 2 + 12 | phase on site 17 (zero based)')
    print('Exact counts are probabilities multiplied by 2080.')
    print('tick    phase (3-4i)/5          phase (3+4i)/5           total energy')
    for k in range(4):
        p,ep=read(k,1)
        q,eq=read(k,-1)
        if k==0:
            energy=sum(ep)
        assert ep==eq and sum(ep)==energy
        def show(m):
            w=[x*2080 for x in m]
            assert all(x.denominator==1 for x in w)
            return str(tuple(int(x) for x in w))
        print(f'{k:4}    {show(p):24}{show(q):25}{energy}')
    assert tuple(2080*x for x in p)==(977,114,989)
    assert tuple(2080*x for x in q)==(945,274,861)
    lo,ref,hi=min(q[0],q[2]),F(12,26),min(p[0],p[2])
    assert 0<lo<ref<hi<F(1,2)
    a=zero.copy()
    a[start]=F(1)
    b=zero.copy()
    for _ in range(3):
        a,b=step(a,b)
    assert regions(a)==(0,F(-1,8),F(9,8))
    assert regions(b)==(F(1,8),F(-5,8),F(1,2))
    assert regions(power(a,b))==(F(1,64*N),F(26,64*N),F(37,64*N))
    print('All 26 local energies agree at every tested tick.')
    print('Sharp probability slopes at zero phase, left and right:',
          2*sum(b[:12])/N,2*sum(b[14:])/N)
    print('Approximate nats, (3-4i)/5, reference, (3+4i)/5:',
          *(f'{h(x):.12f}' for x in [hi,ref,lo]))
    print('Approximate worst-case error floor in nats:',
          f'{(h(hi)-h(lo))/2:.12f}')
    # A prospective readout check under independent ideal preparations.
    n,eps=25000,F(1,80)
    assert hi-lo==F(29,520) and hi-lo>4*eps
    risk=8*exp(-2*n*float(eps)**2)
    assert risk<0.0033
    print('Predicted minimum probability separation:',hi-lo)
    print('Trials per phase:',n,'contrast tolerance:',2*eps,
          'sampling risk bound:',f'{risk:.7f}')


if __name__=='__main__':
    run()
