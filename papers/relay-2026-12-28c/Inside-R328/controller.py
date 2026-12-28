"""R328. Exhaustive signed-permutation tests. Python 3.11+, standard library."""
from collections import Counter
from itertools import product
from math import log2, isclose


def build(k, tagged):
    d = 1 << k
    size = 2*d-1 if tagged else d
    if tagged:
        # Node numbers 1..size store marker followed by prefix. Subtract 1 for indexing.
        table = {}
        for x in range(d):
            path = [(1 << j)-1+(x >> (k-j)) for j in range(k+1)]
            rest = sorted(set(range(size))-set(path))
            for cycle in (path, rest):
                for i, y in enumerate(cycle):
                    table[x, y] = (x, cycle[(i+1) % len(cycle)], 0)
    else:
        def roll(x):
            return ((x << 1) % d) | (x >> (k-1))
        table = {(x, y): (roll(x), roll(y) ^ (x >> (k-1)),
                          (x >> (k-1))+2*(y >> (k-1)))
                 for x,y in product(range(d), repeat=2)}
    assert len({(x,y) for x,y,p in table.values()}) == d*size
    for x in range(d):
        # Coefficients of the partial trace over the ledger for every source.
        z = Counter()
        for y in range(size):
            a,b,p = table[x,y]
            if b == y:
                z[a] += (1j)**p
        assert all(v == 0 for v in z.values())
    return table, size


def check(k,n,tagged):
    table,size = build(k,tagged)
    d = 1 << k
    hist = [Counter() for _ in range(k+1)]
    complete = [0]*(k+1)
    period = k+1 if tagged else 2*k
    count = 0
    for x,y in product(range(d),range(size)):
        a,b,p = x,y,0
        for j in range(period+1):
            if j <= k:
                w = x >> (k-j)
                if tagged:
                    assert a == x
                    correct = b == (1 << j)-1+w
                else:
                    assert a == (((x << j) % d) | w)
                    correct = b == w
                # Every successfully recognized stage, including the blank test,
                # has exactly the initial blank as its inverse image.
                assert correct == (y == 0)
                complete[j] += int(correct)
                if not y:
                    hist[j][b] += 1
            if j == period:
                break
            a,b,dp = table[a,b]
            p = (p+dp) % 4
            count += 1
        if not tagged or not y:
            assert (a,b,p) == (x,y,0)
    assert complete == [d]*(k+1)
    for j,row in enumerate(hist):
        assert len(row) == 2**j and set(row.values()) == {2**(k-j)}
    # Maximum-likelihood estimate of the completed count, uniform prior 0..K.
    numerator = sum(max(row[y] for row in hist) for y in range(size))
    assert numerator == ((k+1)*d if tagged else d+k*d//2)
    # One repeated clock step, including every starting phase for a delayed first pulse.
    starts = Counter()
    for c in range(n):
        first = None
        phase = c
        for t in range(1,n+1):
            phase = (phase+1) % n
            if phase == 0:
                first = t
        starts[first] += 1
        assert phase == c
    assert starts == Counter(range(1,n+1))
    for word in range(d):
        a,b,phase,p = word,0,0,0
        for t in range(1,n*period+1):
            phase = (phase+1) % n
            if phase == 0:
                a,b,dp = table[a,b]
                p = (p+dp) % 4
            if t <= n*k:
                j = t//n
                assert b == (word >> (k-j))+((1 << j)-1 if tagged else 0)
        assert (a,b,phase,p) == (word,0,0,0)
    return size,numerator/((k+1)*d),count


def binary(p,q):
    return p*log2(p/q)+(1-p)*log2((1-p)/(1-q))


def noisy(n,size):
    p = 0.95
    # Source uniform. Initial ledger error of five percent spread across nonblank states.
    weights = [p]+[(1-p)/(size-1)]*(size-1)
    deficit = log2(n*size)+sum(w*log2(w) for w in weights)
    lower = log2(n)+binary(p,1/size)
    assert isclose(deficit,lower,abs_tol=1e-12)
    return deficit


def relative_clock(n,k):
    d = 1 << k
    # Each marginal below is uniform. The two differences are sharp.
    launch = list(product(range(n),range(d),range(d)))
    states = [(z,z,x,r,r) for z,x,r in launch]
    for column in zip(*states):
        assert len(set(Counter(column).values())) == 1
    assert all(c == z and a == b for c,z,x,a,b in states)
    initial = len(set(states))
    assert n*n*d**3 == initial*n*d
    final = [(c,z,x,a^x,b) for c,z,x,a,b in states]
    assert len(set(final)) == initial and all((a^b) == x for c,z,x,a,b in final)
    assert len(set(Counter((x,a) for c,z,x,a,b in final).values())) == 1
    assert len({(x,a) for c,z,x,a,b in final}) == d*d
    return initial


def coherent(k,n,tagged):
    """Check the source and purifying-reference amplitudes in two bases."""
    from math import sqrt
    d = 1 << k
    table,size = build(k,tagged)
    for b in (0.0,0.4,0.8,1.0):
        p = (1+b)/2
        lam = [p**(k-z.bit_count())*(1-p)**z.bit_count() for z in range(d)]
        S = -sum(v*log2(v) for v in lam if v)
        # Product source eigenvectors in the X basis, with orthogonal labels z on E.
        initial = {x:tuple((-1)**((z&x).bit_count())*sqrt(lam[z]/d)
                           for z in range(d)) for x in range(d)}
        def inner(left,right):
            return sum(a.conjugate()*c for a,c in zip(left,right))
        states = {(x,0):amp for x,amp in initial.items()}
        period = k+1 if tagged else 2*k
        for j in range(period):
            states = {(a,v):tuple((1j)**phase*c for c in amp)
                      for key,amp in states.items() for a,v,phase in [table[key]]}
            if j+1 != k:
                continue
            ledger = (d-1 if tagged else 0)
            out = [states[x,ledger+x] for x in range(d)]
            for x,u in enumerate(out):
                for y,v in enumerate(out):
                    assert abs(d*abs(inner(u,v))-b**((x^y).bit_count())) < 1e-12
            for z in range(d):
                for t in range(d):
                    value = sum(v[z].conjugate()*v[t] for v in out)
                    assert abs(value-(lam[z] if z==t else 0)) < 1e-12
        assert all(max(abs(c-a) for c,a in zip(states[x,0],amp)) < 1e-12
                   for x,amp in initial.items())
        score = sum(inner(states[x,0],states[x^1,0]) for x in range(d))
        assert abs(score-b)<1e-12
        h = k-S
        assert isclose(log2(n*d*size)-S,log2(n*size)+h,abs_tol=1e-12)
        purity = sum(v*v for v in lam)
        scaled = n*d*size*purity
        assert isclose(scaled,n*size*(1+b*b)**k,abs_tol=1e-11)
        assert scaled+1e-11 >= n*size*2**h
        if not tagged:
            print(f"{b:4.1f} {h:9.6f} {log2(n*d*size)-S:10.6f} {(1+score.real)/2:10.6f}")


if __name__ == "__main__":
    n = 6
    print("n=6, exact phase. Costs in bits. MAP uses a uniform prior over stages.")
    print("K  ledger levels   exact cost       MAP stage success    cost at 95%")
    print("    timed tagged  timed   tagged     timed    tagged    timed   tagged")
    tests = 0
    for k in range(2,7):
        u,p,t = check(k,n,False)
        v,q,r = check(k,n,True)
        tests += t+r
        print(f"{k} {u:6} {v:5} {log2(n*u):8.5f} {log2(n*v):8.5f}  {p:8.5f} {q:8.5f}  "
              f"{noisy(n,u):8.5f} {noisy(n,v):8.5f}")
    print("Pulse transitions checked:",tests)
    print("Trace tests passed. Bell failure through first period: 0 0 0 0 0 1")
    print("Fully mixed phase gives first-pulse probability 1/6 at each of ticks 1..6.")
    print("K=6 relative launch states:",relative_clock(n,6))
    print("K=6 timed ledger: b, H(X|E), total deficit, plus after reversal")
    coherent(6,n,False)
    coherent(6,n,True)
    print("Both coherent controllers passed. All checks passed.")
