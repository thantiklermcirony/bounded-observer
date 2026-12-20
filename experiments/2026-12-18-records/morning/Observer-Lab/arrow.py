"""Direction-free tests on finite records. Python 3.9+, standard library.

All probabilities, comparisons, rank tests and reconstructions use exact
fractions. The final logarithms and displayed decimals use floats.
Run normally, with assertions enabled.
"""
from fractions import Fraction as F
from itertools import combinations, product
from math import isqrt, log, prod, comb
from statistics import NormalDist
from functools import lru_cache


def words(n, length):
    return product(range(n), repeat=length)


def probability(w, p, K):
    return p[w[0]] * prod(K[a][b] for a, b in zip(w, w[1:])) if w else F(1)


def markov_checks(K, p):
    assert sum(p) == 1 and min(p) > 0
    for j, row in enumerate(K):
        assert sum(row) == 1 and min(row) > 0
        assert sum(z*r[j] for z,r in zip(p,K)) == p[j]


def symmetrize(prob):
    @lru_cache(None)
    def q(w):
        return (prob(w)+prob(w[::-1]))/2
    return q


def reversible_extension(q, L):
    """Canonical Markov extension of the length-L symmetrized blocks."""
    assert L >= 2
    def prob(w):
        if len(w) <= L - 1:
            return q(w)
        return q(w[:L-1])*prod(q(w[i:i+L])/q(w[i:i+L-1])
                               for i in range(len(w)-L+1))
    return prob


def turn(w):
    return all(len(set(w[i:i+3])) == 3 for i in range(len(w)-2))


def question(prob):
    def f(i):
        return int(i == 0) - F(1, 3)
    r = [sum(f(w[0])*prob(w)*f(w[-1]) for w in words(3, t+1)) for t in range(3)]
    return r[1]/r[0], r[2]/r[0], (r[1]/r[0])**2-r[2]/r[0]


def palindrome_test(prob,n,h):
    """Only uses a count of endpoint matches and pooled endpoint labels."""
    assert h == h[::-1]
    joint = [[prob((i,)+h+(j,))/prob(h) for j in range(n)] for i in range(n)]
    assert sum(map(sum,joint)) == 1
    pooled = [(sum(joint[i])+sum(row[i] for row in joint))/2 for i in range(n)]
    return sum(joint[i][i] for i in range(n)), sum(x*x for x in pooled)


def memory_experiment():
    p = (F(1, 3),)*3
    a, b = F(8, 10), F(1, 10)
    K = ((b,a,b), (b,b,a), (a,b,b))
    markov_checks(K, p)
    P = lambda w: probability(w, p, K)
    q = symmetrize(P)
    print("Length  steps of memory   turn probability at next length  (ring, rival, gap)")
    for L in range(2, 7):
        R = reversible_extension(q, L)
        for length in range(1, L+3):
            mass = F(0)
            for w in words(3, length):
                v = R(w)
                mass += v
                assert v == R(w[::-1])
                if length <= L:
                    assert v == q(w)
                if length == L+1:
                    assert sum(R((i,)+w) for i in range(3)) == v
                    assert sum(R(w+(i,)) for i in range(3)) == v
            assert mass == 1
        event = [w for w in words(3, L+1) if turn(w)]
        assert len(event) == 6
        x, y = [sum(prob(w) for w in event) for prob in (P, R)]
        assert x == a**L + b**L
        assert x-y == (a*b)**(L-2)*(a-b)**2/(a**(L-2)+b**(L-2))
        for j in range(3):
            h = (j,)*(L-1)
            # Only pass the symmetrized window distribution to this test.
            assert palindrome_test(q,3,h) == (F(17,100),F(83,200))
            assert palindrome_test(R,3,h) == (F(83,200),F(83,200))
        print(f"{L:3}       {L-1:2}               {float(x):.8f} {float(y):.8f} {float(x-y):.8f}")
        if L == 3:
            assert question(P) == question(R) == (F(-7,20), F(-49,200), F(147,400))
            print("Same r(1), r(2), gap:", *question(P))
            print("Exact four-reading probabilities:", x, y, "difference", x-y)
            print("P(outer match | equal middle readings), ring vs rival: 17/100 vs 83/200")
            print("Path reversal KL rate (nats/step):", round(kl(K,p),9), "vs", 0)
    return K, p


def root(x):
    assert x >= 0
    r = F(isqrt(x.numerator), isqrt(x.denominator))
    assert r*r == x
    return r


def kl(K, p):
    total = 0.0
    for i,j in combinations(range(len(K)),2):
        x, y = p[i]*K[i][j], p[j]*K[j][i]
        total += float(x-y)*log(float(x/y))
    return total


def recover(q, n):
    """Use only the symmetrized triple table q on a labelled alphabet.

    Return every admissible positive first-order kernel for valid exact
    rational Markov input. Root assumes an exact rational square.
    """
    I = range(n)
    p = [sum(q((i,j,k)) for i,k in words(n,2)) for j in I]
    d, s = [], []
    for j in I:
        T = [[q((i,j,k))/p[j] for k in I] for i in I]
        mean = list(map(sum,T))
        C = [[mean[i]*mean[k]-T[i][k] for k in I] for i in I]
        i = max(I, key=lambda i:C[i][i])
        h = root(C[i][i])
        dev = [v/h for v in C[i]] if h else [F(0)]*n
        assert all(C[a][b] == dev[a]*dev[b] for a,b in words(n,2))
        assert dev[j] == sum(dev) == 0
        s.append(mean)
        d.append(dev)
    # Orient one nonzero row per component, then propagate its sign.
    signs = [0]*n
    components = []
    for j in I:
        if signs[j] or not any(d[j]):
            continue
        signs[j] = 1
        comp = [j]
        for a in comp:
            for b in I:
                if d[a][b]:
                    t = -signs[a]*p[a]*d[a][b]/(p[b]*d[b][a])
                    assert t in (-1,1)
                    if not signs[b]:
                        signs[b] = int(t)
                        comp.append(b)
                    assert signs[b] == t
        components.append(comp)
    result = []
    for flips in product((-1,1), repeat=len(components)):
        direction = [0]*n
        for comp,flip in zip(components,flips):
            for j in comp:
                direction[j] = signs[j]*flip
        K = tuple(tuple(s[j][i]+direction[j]*d[j][i] for i in I) for j in I)
        markov_checks(K, p)
        check = symmetrize(lambda w:probability(w,p,K))
        assert all(check(w)==q(w) for w in words(n,3))
        result.append(K)
    return result


def stationary3(K):
    w = []
    for i in range(3):
        j,k = [a for a in range(3) if a != i]
        w.append(K[j][i]*K[k][i] + K[j][k]*K[k][i] + K[k][j]*K[j][i])
    return [x/sum(w) for x in w]


def test_edges(K,p):
    markov_checks(K,p)
    q = symmetrize(lambda w:probability(w,p,K))
    zero = True
    total = 0.
    for i,j in combinations(range(len(K)), 2):
        s = 2*q((i,j))
        diff = root(s*s-4*p[j]*q((i,j,i)))
        assert diff == abs(p[i]*K[i][j]-p[j]*K[j][i])
        zero &= diff == 0
        total += float(diff)*log(float((s+diff)/(s-diff)))
    assert abs(total-kl(K,p)) < 1e-12
    return zero, q


def design():
    # Design only. No observations are being counted. Use an upper bound
    # slightly below a one-sided five-standard-deviation normal tail.
    N = 300
    alpha = F(28665,10**11)
    def cdf(x, p):
        return sum(comb(N,i)*p**i*(1-p)**(N-i) for i in range(x+1))
    boundary = -1
    cumulative = F(0)
    for i in range(N+1):
        cumulative += F(comb(N,i)*2**(N-i),3**N)
        if cumulative > alpha:
            boundary = i-1
            break
    size = cdf(boundary,F(1,3))
    power = cdf(boundary,F(17,100))
    assert size <= alpha < cdf(boundary+1,F(1,3))
    print("Design only. Retain",N,"independent windows. Reject for at most",boundary,"matches.")
    print("Null tail bound, one-sided normal equivalent, power vs ring:",
          float(size),-NormalDist().inv_cdf(float(size)),float(power))


def grid():
    rows = [tuple(F(v,7) for v in row)
            for row in product(range(1,6),repeat=3) if sum(row)==7]
    count = balanced = 0
    for K in product(rows, repeat=3):
        p = stationary3(K)
        zero, q = test_edges(K,p)
        clockwise, reverse = [prod(K[i][(i+t)%3] for i in range(3)) for t in (1,-1)]
        assert zero == (clockwise == reverse)
        assert abs(kl(K,p)-float(p[0]*K[0][1]-p[1]*K[1][0])*log(float(clockwise/reverse))) < 1e-12
        # Fully reconstruct a deterministic subsample in addition to the edge tests.
        if count % 53 == 0:
            fits = recover(q,3)
            assert K in fits and len(fits) == (1 if zero else 2)
            for m in (1,2,3):
                R = reversible_extension(q,m+1)
                for j in range(3):
                    a,b = palindrome_test(q,3,(j,)*m)
                    assert b-a == sum((p[i]*K[i][j]/p[j]-K[j][i])**2 for i in range(3))/4
                    assert palindrome_test(R,3,(j,)*m) == (b,b)
                    assert (b==a)==zero  # For three states, any current visits all states.
        count += 1
        balanced += zero
    assert count == 3375
    print("Exhaustive 3-state grid: total / balanced / unbalanced:", count, balanced, count-balanced)
    # Two disjoint current triangles on a positive connected six-state chain.
    def offset(i,j):
        if i//3 != j//3 or i == j:
            return 0
        return 1 if (i-j)%3 == 1 else -1
    K = tuple(tuple(F(2+offset(i,j),12) for j in range(6)) for i in range(6))
    p = (F(1,6),)*6
    _,q = test_edges(K,p)
    fits = recover(q,6)
    assert K in fits and len(set(fits)) == 4
    print("Six-state example, orientations consistent with all triples:", len(fits))


def twins():
    a,b = (1,-1,0,0,0), (0,0,1,-1,0)
    c,d = (1,1,-1,-1,0), (1,1,1,1,-4)
    u = [x+y for x,y in zip(a,b)]
    I = range(5)
    def entry(i,j,sign):
        return (10 + 3*u[i]*u[j] + 4*(a[i]*b[j]-b[i]*a[j])
                + sign*(c[i]*d[j]-d[i]*c[j]))
    def mat(fn):
        return tuple(tuple(fn(i,j) for j in I) for i in I)
    A,B = [mat(lambda i,j:entry(i,j,t)) for t in (1,-1)]
    def mul(X,Y):
        return mat(lambda i,j:sum(X[i][h]*Y[h][j] for h in I))
    X,Y = A,B
    for lag in range(1,13):
        assert all(X[i][j]+X[j][i] == Y[i][j]+Y[j][i] for i,j in words(5,2))
        X,Y = mul(X,A),mul(Y,B)
    p = (F(1,5),)*5
    values = []
    for Z in (A,B):
        K = mat(lambda i,j:F(Z[i][j],50))
        _, q = test_edges(K,p)
        fits = recover(q,5)
        assert K in fits and len(fits) == 2
        values.append((kl(K,p),q((0,2,0))))
    print("Identical symmetrized pairs, lags 1 to 12. KL rate and P(0,2,0):")
    for rate,return_prob in values:
        print(f"{rate:.9f}",return_prob)
    assert abs(values[0][0]-values[1][0]) > .0001 and values[0][1] != values[1][1]


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions to run the checks.")
    K, p = memory_experiment()
    assert K in recover(test_edges(K,p)[1],3)
    twins()
    grid()
    design()
    print("All arrow tests passed.")
