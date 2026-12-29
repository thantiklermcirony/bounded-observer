"""Autonomous five-vote machines. No nonstandard imports, outside data or simulation."""
from collections import defaultdict
from fractions import Fraction as F
from math import factorial, log

GAPS = (3, 3, 3, 4)
STEPS = []
for block in range(5):
    STEPS.extend(range(1, 27))
    if block < 4:
        STEPS.extend([0] * GAPS[block])
L = len(STEPS)
assert __debug__ and L == 143


def report(site, mask):
    return 1 if (site - mask) % 4 < 2 else -1


def blank(site, all_pass):
    return (site, -1, 0, 0, all_pass)


def branches(x, source):
    # Integer weights sum to 100. The last two entries are the report site
    # and the realization of the independent error on the selected port.
    if source == "rotor":
        if x < 4:
            y = (x + 1) % 4
            yield 100, y, y, 1
        else:
            yield 100, 4 + (x - 1) % 4, x - 4, 1
    else:
        for direction, u in ((1, 9), (-1, 1)):
            y = (x + direction) % 4
            for error, v in ((1, 9), (-1, 1)):
                yield u*v, y, y, error


def row(state, j, source, size):
    # K_j. Gap row integrates out the wait. Mark rows update the memory.
    x, last_mask, last, count, all_pass = state
    dst = defaultdict(int)
    if j == 0:
        assert state == blank(x, all_pass)
        for y in range(size):
            dst[blank(y, all_pass)] += 1 + size * (x == y)
        return dst, 2*size
    if j == 1:
        assert state == blank(x, all_pass)
        masks = (0, 1)
    else:
        assert last_mask in (0, 1) and last in (-1, 1) and 0 <= count <= j-2
        masks = (1 - last_mask,)
    for weight, y, site, error in branches(x, source):
        for mask in masks:
            mark = error*report(site, mask)
            hit = j > 1 and (1 - 2*last_mask)*last*mark == 1
            updated = count + int(hit)
            if j == 26:
                new = blank(y, all_pass and updated >= 13)
            else:
                new = (y, mask, mark, updated, all_pass)
            dst[new] += weight
    return dst, 100*len(masks)


def layers(source):
    size = 8 if source == "rotor" else 4
    mass = {blank(x, True): 1 for x in range(size)}
    # reachable includes the immediate post-renewal states of gap layers.
    reachable = set(mass)
    sizes, total_edges, peak_column = [], 0, F(0)
    for j in STEPS:
        if j == 0:
            reachable = {blank(y, s[-1]) for s in reachable for y in range(size)}
        sizes.append(len(reachable))
        rows = {}
        next_mass, column = defaultdict(int), defaultdict(int)
        for state in sorted(reachable):
            dst, den = row(state, j, source, size)
            assert sum(dst.values()) == den
            if state in mass:
                rows[state] = dst
                for target, w in dst.items():
                    next_mass[target] += mass[state]*w
            # For the high-bias machine, the renewal is within the current
            # gap layer. Its forward clock kernel at that layer is identity.
            if j:
                for target, w in dst.items():
                    column[target] += w
            else:
                column[state] += den
        assert sum(next_mass.values()) == den*sum(mass.values())
        assert set(rows) == set(mass)
        assert set(next_mass).issubset(column)
        # Bayes reverse weights before normalization. Each column sums to
        # its successor mass. This identity checks every populated edge.
        reverse = dict(next_mass)
        for state, dst in rows.items():
            for target, w in dst.items():
                joint = mass[state]*w
                assert 0 < joint <= next_mass[target]
                reverse[target] -= joint
                total_edges += 1
        assert all(weight == 0 for weight in reverse.values())
        peak_column = max(peak_column, F(max(column.values()), den))
        mass, reachable = next_mass, set(column)
    sizes.append(len(reachable))
    assert max(sizes) <= 1600 and peak_column <= max(sizes)
    print(source, "layers", len(sizes), "states in biased machine", sum(sizes),
          "maximum per layer", max(sizes))
    print("  Bayesian forward edges", total_edges, "biased peak column", peak_column)
    prob = F(sum(w for s,w in mass.items() if s[-1]), sum(mass.values()))
    print("  Ideal probability of all five positive %.12f" % float(prob))
    return prob


def independent_vote():
    # Separate check using only the current error and signed pair sum.
    w = {(1, 0): 9, (-1, 0): 1}
    for i in range(25):
        z = defaultdict(int)
        for (e, s), v in w.items():
            for b, u in ((1, 9), (-1, 1)):
                for d, a in ((1, 9), (-1, 1)):
                    z[b, s+e*b*d] += u*a*v
        w = z
    return F(sum(v for (_, s), v in w.items() if s > 0), sum(w.values()))


def thermal_clock():
    # Level 0 has weight one. W_j grows geometrically up to L-1.
    ratio = F(33, 32)
    weights = [F(1)] + [(ratio-1)*ratio**(j-1) for j in range(1,L)]
    weights.append(1023*sum(weights))
    Z = sum(weights)
    assert weights[-1]/Z == F(1023,1024)
    inv = [F(0)] + [weights[j-1]/weights[j] for j in range(1,L+1)]
    assert max(inv) == 32
    assert all(weights[j] == inv[j+1]*weights[j+1] for j in range(L))
    # Solve -Q u=1 with u_L=0 using increments u_j-u_{j+1}.
    step = F(1)
    times = [step]
    for j in range(1,L):
        step = 1 + inv[j]*step
        times.append(step)
    assert times == [1] + [33]*(L-1)
    mean = sum(times)
    assert mean == 1+(L-1)/(1-1/ratio) == 4687
    D = log(float(Z))
    print("Calibrated levels: mean first arrival",mean, "readout delay",20*mean)
    print("  Initial relative entropy %.9f, max backward rate %s" % (D,max(inv)))
    print("  Retention failure floor in equilibrium",1-weights[-1]/Z)
    success = (1-F(1,2**10))*weights[-1]/Z
    assert 1-success < F(1,500)
    print("  Fixed-time failure upper %.12f" % float(1-success))
    # Clear the fractional power in the universal mean inequality.
    assert (mean-L)**(L-1)*sum(weights[:-1])==(mean-1)**(L-1)
    return 1-success


def high_bias():
    # No posterior weights needed. Each suppressed reverse edge has at
    # most 2^-28 times the forward rate, and at most 1600 incoming mass.
    T, eta = 240, F(1,2**28)
    err = 1600*T*eta
    # A Chernoff bound on fewer than L forward steps by time T.
    exponent = F((T-L)**2,2*T)
    assert sum(exponent**k/factorial(k) for k in range(41)) > 10**6
    fail = err+F(1,10**6)
    prep = L*28*log(2) + log(float(400/(1-eta)))
    print("No-posterior clock: readout delay",T,"reverse ratio",eta)
    print("  Initial relative entropy upper %.9f"%prep)
    print("  Coupling failure upper %.12f"%float(fail))
    return fail



def solve(matrix, b):
    a = [list(map(F,row))+[F(c)] for row,c in zip(matrix,b)]
    for i,row in enumerate(a):
        pivot = row[i]
        assert pivot > 0
        a[i] = [x/pivot for x in row]
        for j,r in enumerate(a):
            if i != j and r[i]:
                a[j] = [x-r[i]*y for x,y in zip(r,a[i])]
    return [r[-1] for r in a]


def verify_paths(layer, pi, c, v, speed, volume, h):
    # Decompose the directed net occupation currents exactly.
    last, V = max(layer), range(len(layer))
    A = sum(p for p,l in zip(pi,layer) if l==0)
    B = sum(p for p,l in zip(pi,layer) if 0<l<last)
    C = [[c[i][j]*max(0,v[i]-v[j]) for j in V] for i in V]
    div = [sum(C[i])-sum(row[i] for row in C) for i in V]
    src = [max(d,0) for d in div]
    assert all(s<=(pi[i]/A if layer[i]==0 else 0) for i,s in enumerate(src))
    sink = [max(-d,0) for d in div]
    reached = F(0)
    mass = [F(0)]*last
    used = F(0)
    lower = F(0)
    back = False
    while sum(src):
        start = next(i for i in V if src[i])
        x = start
        route = []
        while not sink[x]:
            y = next(j for j in V if C[x][j])
            assert v[x]>v[y]
            route.append((x,y))
            x = y
        w = min([src[start],sink[x]]+[C[i][j] for i,j in route])
        src[start] -= w
        sink[x] -= w
        for i,j in route:
            C[i][j] -= w
        if layer[x] < last:
            continue
        reached += w
        back |= any(layer[i]>layer[j] for i,j in route)
        picked = {}
        for i,j in route:
            if layer[i]+1==layer[j]:
                picked.setdefault(layer[i],(i,j))
        assert len(picked)==last
        u = A
        used += w*A*v[start]
        for k in range(last):
            i,j = picked[k]
            z = 1/(speed*(v[i]-v[j]))
            mass[k] += w*z
            if k:
                u += z
                used += w*z*v[i]
            lower += w*u/z
    assert reached==h and sum(mass[1:])<=B and mass[0]<=A
    assert sum(sink)==0 and sum(map(sum,C))==0
    assert lower<=speed*used<=speed*volume
    # Raise both sides to an integer power to test the bound exactly.
    n = last-1
    a = h*A
    for value in (lower, speed*volume):
        D = (value-h*h)/h
        assert D>n and (D-n)**n*(a+B)>=D**n*a
    return back


def graph_case(layer, pi, c):
    last = layer[-1]
    d = layer.index(last)
    V = range(len(layer))
    U = range(d)
    A = sum(p for p,l in zip(pi,layer) if l==0)
    p = [pi[i]/A if layer[i]==0 else F(0) for i in U]
    assert all(c[i][j]==c[j][i] and (not c[i][j] or abs(layer[j]-layer[i])<=1)
               for i in V for j in V)
    speed = max(sum(c[i][j] for j in V if layer[j]==layer[i]+1)/pi[i] for i in U)
    matrix = [[sum(c[i])*(i==j)-c[i][j] for j in U] for i in U]
    v = solve(matrix,p)+[F(0)]*(len(layer)-d)
    mean = sum(x*y for x,y in zip(pi,v))
    assert mean==sum(x*y for x,y in zip(solve(matrix,pi[:d]),p))
    back = verify_paths(layer,pi,c,v,speed,mean,F(1))
    # Uniformize and stop at a fixed number of discrete ticks. The same
    # occupation equations apply with each visit lasting one tick unit.
    rate = max(sum(c[i])/pi[i] for i in V)
    occ = [F(0)]*len(layer)
    for _ in range(2*len(layer)):
        for i in U:
            occ[i] += p[i]/(pi[i]*rate)
        p = [p[i]-sum(p[j]*matrix[j][i]/(pi[j]*rate) for j in U) for i in U]
    h = 1-sum(p)
    assert 0<h<=1
    verify_paths(layer,pi,c,occ,speed,sum(x*y for x,y in zip(pi,occ)),h)
    return back


def graphs():
    from random import Random
    rng = Random(37865)
    back = 0
    for k in range(80):
        if k==0:
            layer = [0,1,1,2,2,3]
            lines = [(0,1),(1,3),(3,2),(2,4),(4,5)]
        else:
            layer = [j for j in range(rng.randint(3,6)) for i in range(rng.randint(1,3))]
            lines = [(i,j) for i in range(len(layer)) for j in range(i)
                     if abs(layer[i]-layer[j])<=1 and (i==j+1 or rng.randrange(2))]
        pi = [F(rng.randint(1,12)) for i in layer]
        c = [[F(0) for i in layer] for j in layer]
        for i,j in lines:
            c[i][j] = c[j][i] = F(rng.randint(1,13))
        back += int(graph_case(layer,pi,c))
    assert back>0
    print("80 layered networks: full first passage and truncated tick checks passed.")
    print("Networks with an extracted successful path crossing a level backwards:",back)


def main():
    graphs()
    pos = layers("ring")
    false_pos = layers("rotor")
    assert pos == independent_vote()**5
    assert false_pos == F(12393,262144)
    for name, fail in (("Calibrated",thermal_clock()),("No-posterior",high_bias())):
        assert false_pos+fail < F(1,20) and 1-pos+fail < F(1,20)
        print(name,"error caps, counting no output as failure")
        print("  false rejection %.12f, ring miss %.12f"%
              (float(false_pos+fail),float(1-pos+fail)))
    print("All probability and clock comparisons passed with integer or rational arithmetic.")
    print("Logarithms and decimal displays are floating approximations.")


if __name__ == "__main__":
    main()
