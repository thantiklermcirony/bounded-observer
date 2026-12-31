"""Two independent checks for the stream proof. Python 3.11.9, stdlib only."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import product
from math import comb, log2


def round_law(b):
    scale = 2**b
    # Bernoulli(3/4) counts for each individual output word.
    ideal = [F(3**y.bit_count(), 4**b) for y in range(scale)]
    n = [int(scale*p) for p in ideal]
    for y in sorted(range(scale), key=lambda j: n[j]-scale*ideal[j])[:scale-sum(n)]:
        n[y] += 1
    pairs = [(y, z) for y, count in enumerate(n) for z in range(count)]
    assert len(set(pairs)) == len(pairs) == scale
    return n, ideal, pairs


def energy(state):
    x, z, v = state
    return x.bit_count()+v


def extend(b):
    counts, ideal, pairs = round_law(b)
    # One blank can be the first state of the rank register.
    space = list(product(range(2**b), range(max(counts)), range(4*b+1)))
    U = {}
    for x, z, v in space:
        y, r = pairs[x]
        w = v+x.bit_count()-y.bit_count()
        if z == 0 and 0 <= w <= 4*b:
            U[x,z,v] = y, r, w
    image = set(U.values())
    assert len(image) == len(U)
    fill = defaultdict(list)
    for state in space:
        if state not in image:
            fill[energy(state)].append(state)
    for state in space:
        if state not in U:
            U[state] = fill[energy(state)].pop()
    assert set(U) == set(U.values()) == set(space)
    assert all(energy(x) == energy(y) for x, y in U.items())
    return U, counts, ideal, pairs


def small(b):
    U, n, ideal, pairs = extend(b)
    size, start = 2**b, 2*b

    def step(key):
        clock, buf, r1, r2, v, bit = key
        mask = 1 << (clock % b)
        out = int(bool(buf & mask))
        buf ^= mask*(out ^ bit)
        if clock == b-1:
            buf, r1, v = U[buf, r1, v]
        if clock == 2*b-1:
            buf, r2, v = U[buf, r2, v]
        return (clock+1) % (3*b), buf, r1, r2, v, out

    def total(key):
        return key[1].bit_count()+key[-2]+key[-1]

    # Every state of the repeated gate, including the unreachable ones.
    domain = product(range(3*b), range(size), range(max(n)), range(max(n)),
                     range(4*b+1), range(2))
    seen = set()
    for key in domain:
        dest = step(key)
        assert total(key) == total(dest) and dest not in seen
        seen.add(dest)
    assert len(seen) == 3*b*size*max(n)**2*(4*b+1)*2

    # Exact enumeration with an independent initial buffer, first block omitted.
    # The last b inputs do not affect released outputs, set them to zero.
    joint = Counter()
    for x1, x2 in product(range(size), repeat=2):
        key = (0, 0, 0, 0, start)
        out = [0,0,0]
        for i in range(3*b):
            x = (x1, x2, 0)[i//b]
            val = step(key+((x >> (i%b)) & 1,))
            key = val[:-1]
            out[i//b] += val[-1] << (i%b)
        _, _, r1, r2, v = key
        assert (out[1],r1) == pairs[x1] and (out[2],r2) == pairs[x2]
        assert v == start+x1.bit_count()+x2.bit_count()-out[1].bit_count()-out[2].bit_count()
        joint[out[1],out[2]] += 1
    tv1 = sum(abs(F(n[i],size)-p) for i,p in enumerate(ideal))/2
    tv2 = F()
    for x, y in product(range(size), repeat=2):
        assert joint[x,y] == n[x]*n[y]
        tv2 += abs(F(joint[x,y],size**2)-ideal[x]*ideal[y])/2
    assert tv2 <= 2*tv1
    print(b, len(U), len(seen), max(n), tv1, tv2)


def large(b):
    # Exact grouped integer rounding. Unit gap, N=b*b, b-1 conversions.
    power = 1 << b
    w = int(b**.75 / 2)
    center = 3*b//4
    lo, hi = center-w, center+w
    mult = [1]
    for k in range(1,b+1):
        mult.append(mult[-1]*(b+1-k)//k)
    assert sum(mult) == power
    typical = range(lo,hi+1)
    weights = [3**k for k in range(b+1)]
    normal = sum(mult[k]*weights[k] for k in typical)
    base, tail = {}, {}
    for k in typical:
        base[k], tail[k] = divmod(power*weights[k],normal)
    left = power-sum(mult[k]*base[k] for k in typical)
    errors = power**2-normal
    cap, total = 0, 0
    for k in sorted(typical, key=lambda i: -tail[i]):
        inc = min(left,mult[k])
        left -= inc
        for count, n in [(inc,base[k]+1),(mult[k]-inc,base[k])]:
            if count:
                errors += count*abs(n*power-weights[k])
                cap = max(cap,n)
                total += count*n
    assert left == 0 and total == power
    tv = F(errors,2*power**2)
    miss = F(sum(n for k,n in enumerate(mult) if abs(k-b//2)>w),power)
    bound = min(1,(b-1)*(miss+tv))
    assert tv <= F(power**2-normal,power**2)+F(sum(mult[k] for k in typical),2*power)
    N = b*b
    high = (b-1)*(b//4+2*w)
    levels = high+(b-1)*max(0,2*w-b//4)+1
    log_m = (b-1)*log2(cap)+2*b+log2(levels)+log2(N)
    assert F(high+b,N) >= F(1,4)
    print(f"{b:5} {N:10} {float(tv):11.4g} {float(bound):11.4g} "
          f"{log_m/N:9.6f} {(high+b)/N:9.6f}")


if __name__ == "__main__":
    print("Complete permutations. b, block states, step states, rank slots, TV1, TV2")
    for b in [1,2,3,4]:
        small(b)
    print("Grouped counts only. Bernoulli(3/4). Costs per output, base two, unit gap.")
    print("    b          N    block TV    joint <=      bits energy <=")
    for b in [64,256,1024,4096,16384]:
        large(b)
    print(f"Limits {1+.75*log2(.75)+.25*log2(.25):.7f} bits, 0.25 energy.")
