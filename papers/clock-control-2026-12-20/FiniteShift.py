"""Exact finite tests for FiniteShift.md. Run python -B FiniteShift.py."""
from collections import Counter
from fractions import Fraction
from itertools import product
from math import isqrt


def centred(n):
    return [j if 2*j < n else j-n for j in range(n)]


def extrema(n, p):
    # p measured in units of one reciprocal mesh step. The nonconstant
    # vector of sums in each block spans the commutator with the constant.
    ranks = 0
    worst = 0
    bad = 0
    for s in range(n):
        sums = [p[j]+p[(s-j) % n] for j in range(n)]
        assert sum(sums) == 2*sum(p)
        assert all((z-s) % n == 0 for z in sums)
        counts = Counter(sums)
        bad += n*n - sum(c*c for c in counts.values())
        ranks += 2*(len(counts) > 1)
        # n^2 times variance in mesh units, without square roots.
        v = n*sum(z*z for z in sums)-sum(sums)**2
        worst = max(worst, v)
    assert ranks >= 2*(n-1)
    assert worst >= (n*n//4)*n*n
    assert bad >= (n**3-n)//3
    return ranks, worst, bad


def test_lifts():
    total = 0
    for n in range(2, 9):
        for m in product((-1, 0, 1), repeat=n-1):
            p = [0]+[j+n*m[j-1] for j in range(1, n)]
            delta = [p[(j+1) % n]-p[j] for j in range(n)]
            assert max(map(abs, delta)) >= n-1
            # Arbitrary alternating phase errors, each 1/4 of a mesh step.
            pert = [4*z+(-1)**j for j,z in enumerate(p)]
            assert max(abs(pert[(j+1) % n]-pert[j]) for j in range(n)) >= 4*(n-1)-2
            if n % 2 == 0:
                assert abs(sum((-1)**j*z for j,z in enumerate(p))) >= n//2
            extrema(n, p)
            total += 1
        assert extrema(n, centred(n)) == (2*(n-1), (n*n//4)*n*n, (n**3-n)//3)
    print('Scalar lifts, N=2..8, m0=0, remaining offsets in {-1,0,1}:', total)
    print('N=8 centred: commutator norm squared / (2 pi)^2:',
          Fraction(extrema(8,centred(8))[1],8**4))
    print('N=8 centred: rank, forbidden ordered transitions:', extrema(8,centred(8))[::2])


def field(n):
    # Find a prime and an element of exact order n.
    m = n+1
    while any(m % k == 0 for k in range(2, isqrt(m)+1)):
        m += n
    for z in range(2, m):
        if pow(z,n,m) == 1 and all(pow(z,j,m) != 1 for j in range(1,n)):
            return m,z
    raise AssertionError('No primitive root')


def full_columns(n, radius, p):
    # Pin the first incoming position at 0. Unknown complex interaction
    # entries are indexed by the other three positions (b,c,d).
    def near(x):
        return min(x % n, (-x) % n) <= radius
    columns = [(b,c,d) for b,c,d in product(range(n),repeat=3)
               if all(near(u) for u in (b,c,d,b-c,c-d,d-b))]
    prime,z = field(n)
    phase = [pow(z,j,prime) for j in range(n)]
    basis = {}
    for k,l,q in product(range(n), repeat=3):
        if p[k]+p[l] == p[(k+q) % n]+p[(l-q) % n]:
            continue
        row = [phase[(-k*c+l*(b-d)+q*(d-c)) % n] for b,c,d in columns]
        for j in range(len(columns)):
            factor = row[j] % prime
            if not factor:
                continue
            if j not in basis:
                inv = pow(factor,-1,prime)
                basis[j] = [(x*inv) % prime for x in row]
                break
            row = [(x-factor*y) % prime for x,y in zip(row,basis[j])]
        if len(basis) == len(columns):
            return len(columns),prime
    raise AssertionError((n,radius,len(columns),len(basis)))


def endpoint(n):
    # One exact reduction of the extremal interaction in Section 4.
    r = (n+1)//3
    deg = n-1-2*r
    m,z = field(n)
    phase = [pow(z,j,m) for j in range(n)]

    def kernel(x, sign=1):
        # Combine all half-frequency phases before evaluating.
        eps = (1,1,-1,-1)
        twice = -sum(((n-1)*eps[i]+deg*(3-2*i))*x[i] for i in range(4))
        assert twice % 2 == 0
        v = phase[(sign*(twice//2)) % n]
        for i in range(4):
            for j in range(i+1,4):
                a = phase[(sign*(x[i]-x[j])) % n]
                for t in range(r+1,n-r):
                    v = v*(a-phase[(sign*t) % n]) % m
        return v

    data = []
    for b,c,d in product(range(n),repeat=3):
        x = (0,b,c,d)
        v = kernel(x)
        close = all(min((i-j) % n,(j-i) % n)<=r for i,j in product(x,repeat=2))
        assert bool(v) == close
        if v:
            assert v == kernel((c,d,0,b),-1)
            assert v == kernel(tuple((y+1) % n for y in x))
            data.append((b,c,d,v))

    def value(k,l,q):
        return sum(v*phase[(-k*c+l*(b-d)+q*(d-c)) % n]
                   for b,c,d,v in data) % m

    for k,l,q in product(range(n),repeat=3):
        if k+l != (k+q) % n+(l-q) % n:
            assert value(k,l,q) == 0
    a = (n-1+3*deg)//2
    b = n-1-a
    assert value(a,b,-deg) != 0
    return r,deg,len(data)


def test_support():
    for n in (4,5,6,7,8,9,10,11,13):
        radius = (n-2)//3
        a = full_columns(n,radius,centred(n))
        b = full_columns(n,radius,[j+n*(j % 2) for j in range(n)])
        assert a == b
        print('N=%d R=%d, full column rank %d over prime %d, both lifts' %
              (n,radius,*a))

    for n in range(3,14):
        print('N=%d, attaining kernel R=%d D=%d, occupied triples %d' %
              (n,*endpoint(n)))


def tick(state,n):
    # Signed permutation on all N^2 positions. No Fourier transform.
    return {((x+1) % n,(y-1) % n): (-a if x == y else a)
            for (x,y),a in state.items()}


def read(state,n):
    # Unnormalised Hadamard twice. Right lane displaced by one step.
    stationary, right = {}, {}
    for (x,y),a in state.items():
        b = state[(x-1) % n,y]
        stationary[x,y] = a+b
        right[x,y] = a-b
    return stationary,right


def test_meter():
    count = 0
    for n in range(3,33):
        initial = dict.fromkeys(product(range(n),repeat=2),1)
        state = initial
        assert all(v == 0 for v in read(state,n)[1].values())
        for t in range(1,(n if n % 2 else n//2)+1):
            state = tick(state,n)
            assert len(state) == n*n
            assert sum((state[xy]-1)**2 for xy in initial) == 4*t*n
            count += 1
        left,right = read(state,n)
        assert all(v == -(-1)**(x-y) if n % 2 == 0 else v == -1
                   for (x,y),v in state.items())
        signal,quiet = (right,left) if n % 2 == 0 else (left,right)
        assert all(abs(v) == 2 for v in signal.values())
        assert all(v == 0 for v in quiet.values())
    print('N=3..32, signed propagation and lane readout, time slices:',count)
    print('Even N at N/2 ticks: shifted lane. Odd N at N ticks: stationary lane.')


if __name__ == '__main__':
    test_lifts()
    test_support()
    test_meter()
