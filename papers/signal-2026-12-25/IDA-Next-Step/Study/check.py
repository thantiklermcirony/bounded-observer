"""Published aggregates only. Python 3.8+, standard library, no files read."""
from fractions import Fraction as Q
from functools import lru_cache
from itertools import product
from math import comb, erfc, sqrt


def field():
    # van Eerde et al., Table 2. Rows are estimate, standard error.
    print("Evening detachment: selected-data models; normal 1.96-SE intervals")
    for label, d, se in [
            ("Goals vs diary, M1", .01, .19),
            ("Plans vs diary, M1", -.24, .21),
            ("Planning interaction, M2", -1.09, .30),
            ("High planning, reported M2", -.82, .26),
            ("Low planning, reported M2", .29, .22)]:
        print(f"{label:28s} {d:+.3f} [{d-1.96*se:+.4f}, {d+1.96*se:+.4f}]")
    contrast = -.24-.01
    print(f"M1 plan minus goals {contrast:+.2f}, possible SE [{abs(.21-.19):.2f}, {.21+.19:.2f}]")
    print("M2 using rounded coefficients and descriptive SD 0.52")
    for x in (-.52, 0, .52):
        d1 = .04 + .02*x
        d2 = -.27 - 1.09*x
        print(f"habit deviation {x:+.2f}  plans-diary {d2:+.4f}  goals-diary {d1:+.4f}"
              f"  plans-goals {d2-d1:+.4f}")
    assert 38+35+41 == 114 and 117+121+200 == 438
    print("Reported numbers: 169 sign-ups, 114 with matches (438 records), Table 2 107/368")


def group_options(n, rate10):
    # rate10 is percent times ten, e.g. 652 represents 65.2%.
    return [(k,m) for m in range(1,n+1) for k in range(m+1)
            if abs(1000*k-rate10*m)*2 <= m]


def pearson(a, b):
    k,n = a
    j,m = b
    return Q((n+m)*(k*m-j*n)**2, n*m*(k+j)*(n+m-k-j))


def reconstruct():
    # Masicampo & Baumeister (2011), Study 1: any reported wandering in four probes.
    possibilities = product(*(group_options(69, r) for r in (333,652,500)))
    hits = [(a,b,c) for a,b,c in possibilities if a[1]+b[1]+c[1]==69
            and abs(pearson(a,b)-Q(411,100)) <= Q(1,200)]
    assert hits == [((6,18),(15,23),(14,28))]
    a,b,c = hits[0]
    print("\nConditional reconstruction: any off-task report, (count, arm size)")
    print(f"plan {a}  unfinished {b}  completed {c}")
    chi = float(pearson(a,b))
    k,n = a
    j,m = b
    # Probability-ordering two-sided Fisher test with fixed margins.
    ways = {i:comb(k+j,i)*comb(n+m-k-j,n-i)
            for i in range(max(0,k+j-m), min(n,k+j)+1)}
    assert sum(ways.values()) == comb(n+m,n)
    tail = Q(sum(w for w in ways.values() if w <= ways[k]), sum(ways.values()))
    print(f"Pearson {chi:.6f}  asymptotic p {erfc(sqrt(chi/2)):.6f}  exact p {float(tail):.6f}")
    assert Q(61,1000) < tail < Q(62,1000)
    # This secondary mean fails a simple integer check. Do not reconstruct a full dataset.
    assert not any(abs(100*i-149*m)*2 <= m for i in range(4*m+1))
    print("Separate reported 1.49/4 probe count is incompatible with 23 integer counts.")
    return (n-k,n),(m-j,m)


@lru_cache(None)
def counts(lo, hi, n, total, squares, cutoff):
    """All possible numbers >= cutoff in score histograms with these aggregate moments."""
    if n == 0:
        return frozenset([0] if total == squares == 0 else [])
    if (hi < lo or not lo*n <= total <= hi*n or squares*n < total**2
            or squares > (hi+lo)*total-hi*lo*n):
        return frozenset()
    return frozenset(j + (i if hi >= cutoff else 0)
                     for i in range(n+1)
                     for j in counts(lo,hi-1,n-i,total-hi*i,squares-hi*hi*i,cutoff))


def compatible(n, lo, hi, mean100, sd100, cutoff):
    # Means and sample standard deviations printed to 0.01. Keep rounding ties.
    valid = set()
    for s in range(lo*n,hi*n+1):
        if 2*abs(100*s-mean100*n)>n:
            continue
        for q in range(lo*lo*n, hi*hi*n+1):
            v = Q(n*q-s*s, n*(n-1))
            if Q(2*sd100-1,200)**2 <= v <= Q(2*sd100+1,200)**2:
                valid.update(counts(lo,hi,n,s,q,cutoff))
    assert valid
    return valid


def joint(n, a, b):
    # Vary all possible pairings of the two marginal histograms.
    return (max(0,min(a)+min(b)-n), min(max(a),max(b)))


def extrema(n, p, m, u, excluded=0):
    # i excluded people assigned plan, j unfinished, the rest completed.
    splits = [(i,j) for i in range(excluded+1) for j in range(excluded-i+1)]
    return (min(Q(p[0],n+i)-Q(u[1]+j,m+j) for i,j in splits),
            max(Q(p[1]+i,n+i)-Q(u[0],m+j) for i,j in splits))


def reading():
    (quiet_p,n),(quiet_u,m) = reconstruct()
    focus_p = compatible(n,1,7,556,86,5)
    focus_u = compatible(m,1,7,461,170,5)
    print(f"Reported focus >=5 counts: plan {min(focus_p)}..{max(focus_p)},"
          f" unfinished {min(focus_u)}..{max(focus_u)}")
    for k in (6,7):
        p = compatible(n,0,8,694,87,k)
        u = compatible(m,0,8,613,146,k)
        print(f"Quiz >= {k}: possible counts plan {sorted(p)}, unfinished {sorted(u)}")
        for label,ap,au in (("no wandering", {quiet_p}, {quiet_u}), ("focus >=5", focus_p, focus_u)):
            jp,ju = joint(n,p,ap),joint(m,u,au)
            print(f"  also {label}: plan {jp}/{n} unfinished {ju}/{m}")
            for e in (0,4):
                low,high = extrema(n,jp,m,ju,e)
                print(f"    add back {e} exclusions: plan-minus-unfinished"
                      f" [{float(100*low):+.2f}, {float(100*high):+.2f}] pp")
                if k==6 and label=="no wandering":
                    assert low == (Q(1,10) if e else Q(10,18)-Q(8,23))
                else:
                    assert low < 0 < high


def self_test():
    # Exhaust a tiny score problem independently and compare with histogram recursion.
    for k in (1,2,3):
        exact = {}
        for values in product(range(1,4),repeat=5):
            key = sum(values), sum(x*x for x in values)
            exact.setdefault(key,set()).add(sum(x>=k for x in values))
        for (s,q),v in exact.items():
            assert counts(1,3,5,s,q,k) == v


if __name__ == "__main__":
    self_test()
    field()
    reading()
