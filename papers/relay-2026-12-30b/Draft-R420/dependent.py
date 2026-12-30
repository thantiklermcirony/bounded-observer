"""Finite positive mixtures. Only the test harness uses a grid to factor polynomials."""
from fractions import Fraction as F
from itertools import product
from math import prod, sqrt


def solve(rows):
    a=[list(r) for r in rows]
    n=len(a)
    for i in range(n):
        if not a[i][i]:
            assert not any(a[i]) and i==n-1
            return [-r[i] for r in a[:i]]+[F(1)]
        assert a[i][i]>0
        a[i]=[x/a[i][i] for x in a[i]]
        for j in range(n):
            if j!=i:
                mult=a[j][i]
                a[j]=[x-mult*y for x,y in zip(a[j],a[i])]
    return None


def poly(nodes):
    row=[F(1)]
    for t in nodes:
        row=[a-t*b for a,b in zip([F(0)]+row,row+[F(0)])]
    return row


def scan(oracle,u,grid):
    # Return mass, D mean and rate mean in each radius class.
    data={}
    k=1
    while True:
        for t in range(1,2*k+2):
            if t not in data:
                data[t]=oracle(u,t)
        w={t:1/F(prod(v-t for v in data if v!=t)) for t in data}
        def integrate(P):
            return [sum(w[t]*sum(a*(-t)**i for i,a in enumerate(P))*b[j]
                        for t,b in data.items()) for j in range(3)]
        y=[sum(w[t]*(-t)**j*b[0] for t,b in data.items()) for j in range(2*k+1)]
        q=solve([y[i:i+k+1] for i in range(k+1)])
        if q:
            break
        k+=1
    roots={z for z in grid if sum(a*z**i for i,a in enumerate(q))==0}
    assert len(roots)==k
    records={}
    for r in roots:
        c,d,h=integrate(poly(roots-{r}))
        p=c*prod(r+t for t in data)/prod(r-y for y in roots-{r})
        assert p>0
        records[r]=(p,d/c,h/c)
    assert sum(t[0] for t in records.values())==1
    return records


def make_oracle(h):
    def obs(u,t):
        return [sum(p*(1,d,r)[j]/F(t+(d-u)**2+r*r) for (d,r),p in h.items())
                for j in range(3)]
    return obs


def joint(oracle,grid):
    def population(u,t):
        return (oracle(u,t)[0],F(0),F(0))
    first=scan(population,0,grid)
    second=scan(population,1,grid)
    # At detuning u, squared radius equals z0-2*u*d+u^2.
    cand={(a,(a+1-b)/2) for a,b in product(first,second) if 4*a>(a+1-b)**2}
    u=2
    while len({a-2*u*d for a,d in cand})<len(cand):
        u+=1
    by_radius={a-2*u*d+u*u:(a,d) for a,d in cand}
    third=scan(population,u,by_radius)
    found={}
    for t,(p,unused,other) in third.items():
        assert unused==other==0
        a,d=by_radius[t]
        r=F(round(sqrt(a-d*d)))
        assert t==(d-u)**2+r*r
        found[d,r]=p
    return found,u


def certify(oracle,grid):
    first=scan(oracle,0,grid)
    u=1+int(sqrt(max(first)))
    other=scan(oracle,u,range(1,1+(u+10)**2+100))
    return len({r for p,d,r in other.values()})==1 and all(
        (d-u)**2+r*r==t for t,(p,d,r) in other.items())


def main():
    grid=list(map(F,range(1,101)))
    count=0
    largest=0
    # Energy law is equal over 0 and 1. D masses are 1,2,2,2,1 eighths.
    for rates in product((1,2),repeat=5):
        h={(i-2,r):F(c,8) for i,(r,c) in enumerate(zip(rates,[1,2,2,2,1]))}
        obs=make_oracle(h)
        got,u=joint(obs,grid)
        assert got==h and certify(obs,grid)==(len(set(rates))==1)
        largest=max(largest,u)
        count+=1
    print(count,'deterministic dependencies. Recovered all joint laws. Two constant rates accepted.')
    print('Largest third detuning selected in these cases',largest)
    h={(i-2,r):F(c,16) for i,c in enumerate([1,2,2,2,1]) for r in (1,2)}
    assert joint(make_oracle(h),grid)[0]==h
    assert not certify(make_oracle(h),grid)
    print('Independent rate mixture is distinct from one constant rate.')
    h={(d,sqrt(9-d*d)):p for d,p in zip(range(-2,3),[1,2,2,2,1])}
    def apparent(u,t):
        terms=[(r,p/(t+(d-u)**2+r*r)) for (d,r),p in h.items()]
        return sum(r*v for r,v in terms)/sum(v for r,v in terms)
    assert abs(apparent(0,1)-apparent(0,30))<1.e-14
    assert abs(apparent(1,1)-apparent(1,30))>.001
    print('False rate consistency at zero detuning. Second setting exposes it.')


if __name__=='__main__':
    main()
