"""Exact supplementary checks for Horizons.md. Python 3.10+, standard library."""
from fractions import Fraction as Q
from functools import reduce
from math import gcd

if not __debug__:
    raise RuntimeError("Please enable assertions.")


def loops(p, h):
    """Two oriented loops with a common orthogonal scatterer."""
    c, s = Q(3, 5), Q(4, 5)
    assert c*c + s*s == 1
    d = p + h
    den = [0] * (d + 1)
    den[0], den[d] = 1, -1
    den[p] -= c
    den[h] += c
    state = [1] + [0] * (d - 1)
    mu = []
    for _ in range(d*(d+1) + 1):
        mu.append(state[0])
        a, b = state[p-1], state[-1]
        state = [c*a + s*b] + state[:p-1] + [s*a - c*b] + state[p:-1]
    return den, mu


def clocks(spec):
    """Equal-weight signed clocks with pairwise disjoint spectra."""
    den = [1]
    for i, (k, x) in enumerate(spec):
        for j, y in spec[:i]:
            g = gcd(k, j)
            assert x**(j//g) != y**(k//g)
        old = den
        den = old + [0]*k
        for j, value in enumerate(old):
            den[j+k] -= x*value
    d = len(den) - 1
    mu = [Q(sum(x**(t//k) for k, x in spec if t % k == 0), len(spec))
          for t in range(d*(d+1) + 1)]
    return den, mu


def coefficient(f, g, t):
    return sum(f[k]*g[t-k] for k in range(min(t+1, len(f))))


def translations(words, mu, p, d, reps):
    """Model the unknown table phases by turns in Z/(101 p)."""
    mod = 101*p
    x = {t: p*((13*t*t + 11*t + 9) % 101)
         for t, word in enumerate(words) if word is not None}
    x[0] = x[p] = 0

    def split(parts, duration):
        a = [t for t in parts if t]
        assert (duration-sum(a)) % p == 0 and duration >= sum(a)
        a += [p]*((duration-sum(a))//p)
        value = 0
        t = a[0]
        for j in a[1:]:
            value += x[t] + x[j] - x[t+j]
            t += j
        assert t == duration
        return value % mod

    edges = 0
    for a, sa in reps.items():
        for j in range(1, d+1):
            if not mu[j]:
                continue
            b = (a+j) % p
            sb = reps[b]
            t = max(sa+j, sb)
            eta = split([sa, j], t) - split([sb], t)
            assert (eta + x[sb] - x[sa] - x[j]) % mod == 0
            for k in range(p):
                # e_a coefficient of the joint eigenvector has phase
                # -x[s_a] - 101*k*a. Compare coefficients at e_b.
                left = eta - x[sa] - 101*k*a
                right = x[j] + 101*k*j - x[sb] - 101*k*b
                assert (left-right) % mod == 0
            edges += 1
    return edges


def check(data):
    den, mu = data
    d = len(den)-1
    p = next(t for t in range(1, d+1) if mu[t])
    h = d-p
    num = [coefficient(den, mu, t) for t in range(len(mu))]
    assert num[0] == 1 and num[h] and not any(num[h+1:])
    num = num[:h+1]
    first = [0]
    words = [()]
    reps = {0: 0}
    for t in range(1, len(mu)):
        first.append(mu[t] - sum(first[i]*mu[t-i] for i in range(1, t)
                                 if first[i] and mu[t-i]))
        i = next((i for i in range(1, t)
                  if words[i] is not None and words[t-i] is not None), None)
        if i is not None:
            words.append(words[i] + words[t-i])
        elif mu[t]:
            assert first[t] == mu[t]
            words.append((t,))
        else:
            words.append(None)
        if first[t]:
            assert words[t] is not None
        if words[t] is not None:
            reps.setdefault(t % p, t)
    b = first[p:]
    for t in range(h+1, len(b)):
        assert coefficient(num, b, t) == 0

    g = reduce(gcd, (t for t in range(1, d+1) if mu[t]))
    assert set(reps) == set(range(0, p, g))
    largest = max(reps.values())
    assert largest <= p*h + (p-1)*min(p-1, h)
    assert d + largest <= d*(d+1)//2
    multi = zero = 0
    for w in reps.values():
        word = words[w]
        multi += int(len(word) > 1)
        zero += int(not mu[w])
        offsets = [divmod(k-p, p) for k in word]
        assert len(word) < p and sum(m+1 for m, _ in offsets) <= h
        prefix = [0]
        for m, delta in offsets:
            assert m >= 0 and 0 < delta < p
            prefix.append(prefix[-1]+delta)
        assert len(set(t % p for t in prefix)) == len(prefix)
        for i, (m, _) in enumerate(offsets):
            for j in range(i, len(offsets)):
                for s in range(m+1):
                    for t in range(offsets[j][0]+1):
                        u = prefix[j+1]-prefix[i]+(s+t)*p
                        assert u > 0
                        if j > i or s+t < m:
                            assert b[u] == 0
                        elif s+t == m:
                            assert b[u] != 0
    edges = translations(words, mu, p, d, reps)
    return d, p, largest, len(reps), multi, zero, edges


def main():
    rows = [check(loops(p, h)) for p in range(1, 9) for h in range(1, 9)]
    for p in range(1, 9):
        for q in range(p+1, 11):
            if (p//gcd(p, q)) % 2:
                rows.append(check(clocks([(p, 1), (q, -1)])))
    rows.append(check(clocks([(5, 1), (6, -1), (7, -1)])))
    rows.append(check(clocks([(5, 1)])))
    assert rows[55][:3] == (15, 7, 55)
    assert rows[-2][5] >= 1
    print("Exact rational examples:", len(rows))
    print("Shortest representatives including zero:", sum(r[3] for r in rows))
    print("Representatives using multiple parts:", sum(r[4] for r in rows))
    print("Representatives with vanishing bare moment:", sum(r[5] for r in rows))
    print("Translation edges checked with all characters:", sum(r[6] for r in rows))
    for name, row in (("Scattering loops 7 and 8", rows[55]),
                      ("Signed clocks 5, 6, 7", rows[-2]),
                      ("One clock", rows[-1])):
        d, p, w = row[:3]
        print(f"{name}: d={d}, p={p}, W={w}, d+W={d+w}")
    print("All supplementary assertions passed.")


if __name__ == "__main__":
    main()
