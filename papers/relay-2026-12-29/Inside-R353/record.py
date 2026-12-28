"""R353. Exact one-pass threshold memory. Standard library only."""
from fractions import Fraction
from itertools import product
from math import ceil, comb, gcd, lcm

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")


def up(x, y):
    return (x+y-1)//y


def live(N, h, a, b, s=0, rank=1):
    """Peak support. Entries in order of increasing clipped hit count."""
    assert min(h, a, b, rank) > 0 and h <= N and s >= 0
    D = a+b+s
    layer = [rank]
    width = rank
    for t in range(1, N+1):
        raw = [b*layer[0]] + [a*u+b*v for u,v in zip(layer, layer[1:])] + [a*layer[-1]]
        if t > h:                     # both high tails already accept
            top = raw.pop()
            raw[-1] += top
        if t > N-h+1:                 # both low tails already reject
            raw[1] += raw[0]
            raw = raw[1:]
        layer = [(z+D-1)//D for z in raw]
        width = max(width, sum(layer))
    return width


def pure(N, h, a, b, s):
    if not s:
        return N+1
    return min(N+1, h+up(a,s), N-h+1+up(b,s))


def circuit(N, h, a, b, s):
    """One repeated permutation, including the previously unoccupied modes."""
    W = pure(N,h,a,b,s)
    D = a+b
    gate = {(m,j):(m,j) for m in range(W) for j in range(D+s)}
    if W == N+1:
        for m in range(W):
            for j in range(a):
                gate[m,j] = ((m+1) % W, j)
        accepts = lambda m: m >= h
    else:
        high = W == h+up(a,s)
        indices = range(a) if high else range(a,D)
        T = h if high else N-h+1
        for i,j in enumerate(indices):
            cycle = [(m,j) for m in range(T)] + [(T+i//s,D+i%s)]
            for x,y in zip(cycle,cycle[1:]+cycle[:1]):
                gate[x] = y
        accepts = lambda m: (m >= T) == high
    assert set(gate.values()) == set(gate)
    # Check all strings through exact reachable (work level, hit count) pairs.
    reach = {(0,0)}
    for _ in range(N):
        reach = {(gate[m,j][0],k+(j<a)) for m,k in reach for j in range(D)}
    assert all(accepts(m) == (k >= h) for m,k in reach)


def classes(N,h,t,k):
    return max(0,min(N-t+1,h-k))


def dirty_schedule(N,h,a,b):
    """Exact width for prescribed layer gates with full initial memory support."""
    g = gcd(a,b)
    a,b = a//g,b//g
    W = 1
    for t in range(N+1):
        group = {}
        for k in range(t+1):
            j = classes(N,h,t,k)
            group[j] = group.get(j,0)+comb(t,k)*a**k*b**(t-k)
        den = (a+b)**t
        for x in group.values():
            W = lcm(W,den//gcd(den,x))
    assert live(N,h,a,b,rank=W) == W
    return W


def rolling_witness(N,h):
    """A single word that can be separated from every other by later shifts."""
    word = (0,)+(1,)*(h-1)+(0,)*(N-h)
    for x in product((0,1), repeat=N):
        if x == word:
            continue
        j = max(i for i in range(N) if x[i] != word[i])
        needed = h-1-sum(word[j+1:])
        assert 0 <= needed <= j
        assert (sum(x[j:])+needed >= h) != (sum(word[j:])+needed >= h)


def main():
    count = sched = 0
    for N in range(1,10):
        for h in range(1,N+1):
            rolling_witness(N,h)
            for a,b in product(range(1,5), repeat=2):
                for s in range(6):
                    assert live(N,h,a,b,s) == pure(N,h,a,b,s)
                    circuit(N,h,a,b,s)
                    count += 1
                W = dirty_schedule(N,h,a,b)
                q = (a+b)//gcd(a,b)
                assert q**N % W == 0
                if W <= 256:
                    assert all(live(N,h,a,b,rank=w)>w for w in range(1,W))
                    sched += 1
    print(count,"fixed permutations matched the exact rank recurrence.")
    print(sched,"full-support scheduled minima checked against all smaller widths.")
    print("45 rolling witnesses separated from every rival binary word.")
    N,h = 2400,530
    print("N=2400, h=530, hit rank 8, miss rank 56")
    for s in [0,1,2,4,8]:
        W = pure(N,h,8,56,s)
        assert live(N,h,8,56,s) == W
        print("spare levels",s,"| pure-start memory",W)
    print("No spare levels. Scheduled unitaries.")
    for r in (1,2,4,8,2**19,2**20):
        w = live(N,h,1,7,rank=r)
        print("initial rank",r,"| memory",w)
    # Earlier layers have denominators at most 8**2399, all powers of two.
    tail = sum(comb(N,k)*7**(N-k) for k in range(h,N+1))
    v2 = (tail & -tail).bit_length()-1
    assert v2 == 2
    print("Full rank, no spare levels. Scheduled 2^7198, stationary 2^7200.")
    eps = Fraction(1,10**6)
    bound = ceil((N+1)/(1+4*N*eps*(1-eps)))
    print("Pure read-only stream with uniform per-word error 1e-6 | width >=",bound)
    print("N=h=23, two choices, hit rank 2, miss rank 14")
    for s in [0, 1, 2, 14]:
        W = live(23,23,2,14,s)
        assert W == pure(23,23,2,14,s)
        circuit(23,23,2,14,s)
        print("spare levels",s,"| pure-start memory",W)
    assert dirty_schedule(23,23,2,14) == 8**23
    print("Full rank, no spare levels. Scheduled and stationary 2^69.")


if __name__ == "__main__":
    main()
