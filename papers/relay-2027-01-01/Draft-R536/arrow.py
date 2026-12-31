"""Reproduce finite record and time-pairing calculations. Python 3.11+, stdlib only."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import log2


def run_fraction(states, ell):
    n = len(states)
    count = 0
    for i, (r, direction) in enumerate(states):
        path = [states[(i-j*direction) % n] for j in range(ell+1)]
        count += all(x[1] == direction and x[0] > y[0] and y[1] == direction
                     for x, y in zip(path, path[1:]))
    return F(count, n)


def test_clocks():
    trials = 0
    for k in (1, 2):
        vals = list(product(range(k+1), (-1, 1)))
        for ell in range(1, k+1):
            best = F(0)
            for n in range(1, 6):
                for states in product(vals, repeat=n):
                    best = max(best, run_fraction(states, ell))
                    trials += 1
            assert best == F(k+1-ell, k+1)
            paired = ([(r, 1) for r in range(k+1)] +
                      [(r, -1) for r in reversed(range(k+1))])
            assert run_fraction(paired, ell) == best
    print("Monotone window bound checked on", trials, "signed cycles and window lengths.")


def reverse(state):
    r, sign, tape, masks = state
    return (r, -sign, tape, masks)


def step(state, k, mode):
    r, sign, x, m = state
    j = r if sign == 1 else r-1
    if j < 0 or j >= k:
        return reverse(state)
    b = 1 << j
    if mode == "copy":
        # XOR into independent cells. Their old contents may be arbitrary.
        return (r+sign, sign, x, tuple(z ^ (x & b) for z in m))
    assert len(m) == 1 and mode in ("swap", "invert")
    # Exchange, optionally complementing both. Either gate is an involution.
    switch = ((x ^ m[0]) & b) ^ (b if mode == "invert" else 0)
    return (r+sign, sign, x ^ switch, (m[0] ^ switch,))


def audit(k, ell, readers, mode):
    bank = range(1 << k)
    states = set(product(range(k+1), (-1, 1), bank, product(bank, repeat=readers)))
    out = {x:step(x, k, mode) for x in states}
    assert set(out.values()) == states
    back = {z:x for x,z in out.items()}
    assert all(reverse(out[reverse(x)]) == back[x] for x in states)
    coverage = Counter()
    truth = Counter()
    for s in states:
        r, sign, x, m = s
        z = s
        for _ in range(2*(k+1)):
            z = out[z]
        assert z == s
        if r < ell:
            continue
        # Use the source JUST BEFORE each write in the reader's order.
        z = s
        agree = True
        for i in range(r-1, r-ell-1, -1):
            z = back[z] if sign == 1 else out[z]
            assert z[:2] == (i,sign)
            agree &= all(((a ^ z[2]) & (1 << i)) == 0 for a in m)
        coverage[sign] += 1
        truth[sign] += agree
    assert coverage[-1] == coverage[1] and truth[-1] == truth[1]
    assert F(sum(coverage.values()),len(states)) == F(k+1-ell,k+1)
    q = F(sum(truth.values()),sum(coverage.values()))
    expected = {"copy":F(1,2**(readers*ell)), "swap":F(1), "invert":F(0)}
    assert q == expected[mode]
    print(mode, "states", len(states), "eligible", sum(coverage.values()),
          "correct in each sign", truth[1], "conditional fidelity", q)


def score_law(n, ell, readers):
    # State is length of current success run, capped at ell-1, and total hits.
    k = 2**readers
    table = Counter({(0, 0):1})
    for _ in range(n):
        nxt = Counter()
        for (run, score), mass in table.items():
            nxt[0, score] += (k-1)*mass
            nxt[min(ell-1, run+1), score+(run == ell-1)] += mass
        table = nxt
    hist = Counter()
    for (_,score), mass in table.items():
        hist[score] += mass
    windows = n-ell+1
    assert sum(hist.values()) == k**n
    assert sum(s*mass for s,mass in hist.items()) == windows*k**(n-ell)
    assert hist[windows] == 1
    return hist


def select(hist, alpha):
    n = sum(hist.values())
    todo = alpha*n
    got = 0
    for s in sorted(hist, reverse=True):
        take = min(todo,hist[s])
        got += s*take
        todo -= take
        if todo == 0:
            assert got == min(q*alpha*n+sum(max(0,i-q)*hist[i] for i in hist)
                              for q in range(max(hist)+1))
            return F(got,alpha*n*max(hist)),s
    raise AssertionError("insufficient mass")


def archive():
    count = 0
    for n in range(1,6):
        for ell in range(1,n+1):
            for readers in (1,2):
                law = score_law(n, ell, readers)
                actual = Counter()
                for errors in product(range(2**readers),repeat=n):
                    s = sum(not any(errors[i:i+ell]) for i in range(n-ell+1))
                    actual[s] += 1
                assert actual == law
                for a in [F(1,100),F(1,2),F(1),F(1,sum(law.values()))]:
                    p,_ = select(law,a)
                    assert (p==1) == (a<=F(1,sum(law.values())))
                count += 1
    print("Window-count polynomial matches exhaustive archive errors:",count,"cases.")
    n,ell,readers = 24,6,1
    law = score_law(n,ell,readers)
    m = n-ell+1
    count = sum(law.values())
    print("24 ticks, 6-bit rolling checks, one reader, 19 eligible ages per sign.")
    print("Eligible moment baseline",F(1,2**ell),"all windows true",F(1,count))
    print("Selection  conditional moment ceiling  conditional life ceiling  last score used")
    for alpha in (F(1),F(1,2),F(1,100),F(1,1024),F(1,count)):
        p,s = select(law,alpha)
        print(alpha, min(F(1), F(1,2**ell)/alpha),p,f"{float(p):.9f}",s)
    for h in (1,2):
        z = sum(c*2**(h*s) for s,c in law.items())
        mean = F(sum(c*s*2**(h*s) for s,c in law.items()),z)
        cost = float(h*mean)-log2(z/count)
        assert 0<cost<n
        print(f"Tilt {h}, mean fraction correct {float(mean/m):.9f}, entropy deficit {cost:.9f} bits.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    test_clocks()
    audit(3,2,2,"copy")
    audit(3,2,1,"swap")
    audit(3,2,1,"invert")
    archive()

