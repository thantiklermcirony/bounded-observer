"""R536. Finite periodic relay, exact interval inverse and selection tests.

Run with Python 3.11 or later and assertions enabled. No input files or imports
beyond the standard library. These are mathematical examples, not measurements.
"""
from collections import Counter
from fractions import Fraction as F
from itertools import product, combinations
from math import comb, gcd, lcm


def lag(a, j, d):
    return sum(a[(j+r) % len(a)] for r in range(d))


def interval(a, j, d):
    return F(a[(j+d) % len(a)], a[j % len(a)])


def record(a, lengths):
    return tuple(tuple(lag(a,j,d) for j in range(len(a))) for d in lengths)


def size(a, lengths):
    g = gcd(len(a), *lengths)
    return comb(sum(min(a[r::g]) for r in range(g))-1, g-1)


def inverse(two, three):
    assert len(two) == len(three)
    a = tuple(x-two[(j+1) % len(two)] for j,x in enumerate(three))
    if min(a) < 1 or record(a,(2,3)) != (two,three):
        raise ValueError("No common positive clock.")
    return a


def compositions(total, n):
    if n == 1:
        yield (total,)
    else:
        for k in range(1,total-n+2):
            for s in compositions(total-k,n-1):
                yield (k,)+s


def reversible_example(a):
    """Last L readouts in a bank. The front d slots of a queue are on the path."""
    L = len(a)
    assert L > 3
    P = sum(a)
    lengths = (2,3)
    M = 1 + max(lag(a,j,d) for d in lengths for j in range(L))
    # Initial partial ages for packets arriving before a full transit.
    x0 = tuple(tuple(lag(a,-r,r) for r in range(d))+(0,)*L for d in lengths)
    start = (0,0,x0)

    def step(state):
        j,s,x = state
        moved = []
        end = s+1 == a[j]
        for d,y in zip(lengths,x,strict=True):
            y = tuple((q+1) % M for q in y[:d])+y[d:]
            if end:
                y = y[-1:]+y[:-1]
            moved.append(y)
        t,u = ((j+1) % L,0) if end else (j,s+1)
        return t,u,tuple(moved)

    def undo(state):
        j,s,x = state
        t = (j-1) % L if s == 0 else j
        u = a[t]-1 if s == 0 else s-1
        old = []
        for d,y in zip(lengths,x,strict=True):
            if s == 0:
                y = y[1:]+y[:1]
            old.append(tuple((q-1) % M for q in y[:d])+y[d:])
        return t,u,tuple(old)

    # Every clock and slot position recurs after this many pulses.
    K = lcm(L,L+2,L+3)
    bound = K//L * M * P
    state = start
    first = None
    for tick in range(1,bound+1):
        nxt = step(state)
        assert undo(nxt) == state
        state = nxt
        if tick == P:
            measured = []
            for d,y in zip(lengths,state[-1],strict=True):
                # newest arrival at cycle L, earliest at 1. Group by launch epoch.
                m = [None]*L
                for i,value in enumerate(y[d:]):
                    m[(L-i-d) % L] = value
                measured.append(tuple(m))
            assert tuple(measured) == record(a,lengths)
            assert inverse(*measured) == tuple(a)
        if state == start and first is None:
            first = tick
    assert state == start and bound % first == 0
    print("Relay cycle",a,"ticks",P,"timer modulus",M,
          "whole-state first return",first,"guaranteed return",bound)



def infer(a, j, table):
    # Data on a complete named vertex set. The shortest round trip uses twice
    # as many edges as the shortest one-way route. Positivity gives uniqueness.
    n = len(table)
    inverse_time = {lag(a,j,2*d): d for d in range(n)}
    if not all(x in inverse_time for row in table for x in row):
        return None
    D = [[inverse_time[x] for x in row] for row in table]
    for u,v in product(range(n),repeat=2):
        if (D[u][v]==0)!=(u==v) or D[u][v]!=D[v][u]:
            return None
        if any(D[u][v]>D[u][w]+D[w][v] for w in range(n)):
            return None
        if u!=v and not any(D[u][w]==1 and D[w][v]==D[u][v]-1 for w in range(n)):
            return None
    return D


def graphs():
    n = 5
    a = (2,1,6,4,3,2)
    j = 2
    edges = list(combinations(range(n),2))
    total = 0
    for mask in range(1<<len(edges)):
        D = [[0 if i==k else n for k in range(n)] for i in range(n)]
        for e,(u,v) in enumerate(edges):
            if mask & (1<<e):
                D[u][v] = D[v][u] = 1
        for k,u,v in product(range(n),repeat=3):
            D[u][v] = min(D[u][v], D[u][k]+D[k][v])
        if max(map(max,D)) == n:
            continue
        total += 1
        table = [[lag(a,j,2*x) for x in row] for row in D]
        assert infer(a,j,table) == D
    assert total == 728
    table = [[0 if i==k else lag(a,j,4) for k in range(n)] for i in range(n)]
    assert infer(a,j,table) is None
    print("Recovered all",total,"connected labelled graphs on five sites.")
    print("Equal two-hop distances rejected on a complete roster.")


def main():
    graphs()
    # Test all words at a fixed total. Truncating each letter could bias the count.
    words = 0
    for L in range(3,9):
        for total in range(L,L+7):
            seq = list(compositions(total,L))
            words += len(seq)
            for ds in [(2,),(2,3),(2,4),(3,6),(4,6),(2,3,5)]:
                counts = Counter(record(a,ds) for a in seq)
                for a in seq:
                    assert counts[record(a,ds)] == size(a,ds)
            for a in seq:
                assert inverse(*record(a,(2,3))) == a
                for d in (1,2,3):
                    shifts = [interval(a,j,d) for j in range(L)]
                    assert sum(a[j]*h for j,h in enumerate(shifts)) == total
                    assert sum(a[j] for j,h in enumerate(shifts) if h >= F(3,2))*3 < 2*total
                    for j,h in enumerate(shifts):
                        assert h*interval(a,j+d,1) == interval(a,j,d+1)
                        assert lag(a,j+1,d)-lag(a,j,d) == a[j]*(h-1)
    print("Complete bounded-total enumeration:",words,"positive words, six path families.")
    print("Inverse counts, closure, stretch and launch-weight bounds passed.")
    a = (1,3,1,3,1,3)
    flat = (2,)*6
    assert record(a,(2,4,6)) == record(flat,(2,4,6))
    assert size(flat,(2,4,6)) == 3 and inverse(*record(a,(2,3))) == a
    assert interval(a,0,1) == 3 and interval(flat,0,1) == 1
    print("Three distinct words in the even-route fibre. An odd route separates them.")
    two,three = record(a,(2,3))
    try:
        inverse(two,(three[0]+1,)+three[1:])
    except ValueError:
        print("One corrupted triangle entry rejected.")
    else:
        raise AssertionError("Undetected corruption")

    for p,q in [(2,1),(3,2),(11,10)]:
        n = 6
        word = tuple(p**j*q**(n-j) for j in range(n+1))
        assert sum(word) == (p**(n+1)-q**(n+1))//(p-q)
        assert all(interval(word,j,1) == F(p,q) for j in range(n))
        assert gcd(*word)==1
        print("Six consecutive exact ratios",F(p,q),"need",sum(word),"ticks.")

    L = 12
    a = tuple(2**j for j in range(L))
    b = tuple(2*j+1 for j in range(L))
    for j in range(L):
        for d in range(1,L-j):
            assert interval(a,j,d) == 2**d and lag(a,j,d) == 2**j*(2**d-1)
            assert interval(b,j,d) == F(2*(j+d)+1,2*j+1)
            assert lag(b,j,d) == (j+d)**2-j**2
            if j+d+1 < L:
                assert interval(a,j+1,d)-interval(a,j,d)==0
                assert interval(b,j+1,d)-interval(b,j,d)==-F(4*d,(2*j+1)*(2*j+3))
    print("Two autonomous timing laws: constant stretch and changing stretch checked.")
    red = [j for j in range(L) if interval(a,j,1)>1]
    print("L=12 red fraction by event, emission ticks, reception ticks:",
          F(len(red),L),F(sum(a[j] for j in red),sum(a)),
          F(sum(a[j+1] for j in red),sum(a)))
    print("L=12 unselected return factor on last edge:",interval(a,L-1,1))
    reversible_example(tuple(2**j for j in range(6)))
    reversible_example(tuple(2*j+1 for j in range(6)))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    main()
