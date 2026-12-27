"""R304. Relative phase in the five-level reader.

Run with NumPy. The short exact-grid ring calculation uses R303 reader.py's
beat code below. The uniform-in-horizon error test uses the local R303
integer survival bounds and their 0.12 block contraction, not fitted tails.
"""
from fractions import Fraction as F
from itertools import combinations, product
from math import cos, exp, isqrt, pi, sin, sqrt

import numpy as np

Q = 10**30

# R303 reader.py, same integer conventions and rounding proof.
def zeros(shape):
    return np.zeros(shape, dtype=object)


def mul(X, Y):
    a, b = X
    c, d = Y
    return (a@c-b@d)//Q, (a@d+b@c)//Q


def power32(X):
    for _ in range(5):
        X = mul(X, X)
    return X


def evolution(H):
    """Scale by 32, use degree 24, square back."""
    assert max(abs(H).sum(1)) <= 16*Q
    a = Q*np.eye(len(H), dtype=object)
    b = zeros(a.shape)
    re, im = a, b
    for r in range(1, 25):
        a, b = (H@b)//(32*r*Q), (-H@a)//(32*r*Q)
        re, im = re+a, im+b
    return power32((re, im))


def sites(w):
    return [s for s in range(256) if s.bit_count() == w]


def beat(w):
    labels = sites(w)
    fields = [isqrt(k*Q*Q) % Q for k in (2, 3, 5, 7, 11, 13, 17, 19)]
    H = zeros((len(labels), len(labels)))
    K = zeros(H.shape)
    for i, x in enumerate(labels):
        for j in range(8):
            if not (x >> j) & 1:
                continue
            H[i, i] += (4*fields[j])//5
            K[i, i] += (13*Q//10)*((x >> ((j+1)%8)) & 1)
            for step in (-2, -1, 1, 2):
                dest = 1 << ((j+step)%8)
                if not dest & x:
                    H[i, labels.index(x - (1 << j) + dest)] = (
                        Q if abs(step) == 1 else 3*Q//5)
    assert (H == H.T).all()
    return power32(mul(evolution(H), evolution(K)))


def norm2(A):
    x, y = A
    return x*x+y*y


def short_ring():
    """Compute the first two unique moment sectors and two calibration terms."""
    U = {w: beat(w) for w in range(1,5)}
    cache = {"": (Q*np.eye(70, dtype=object), zeros((70,70)))}

    def follow(word):
        if word not in cache:
            w = 4-word[:-1].count("1")
            b = int(word[-1])
            mask = 1 << (len(word)-1)
            pre = mul(U[w], follow(word[:-1]))
            post = tuple(zeros((len(sites(w-b)),70)) for _ in range(2))
            for i, s in enumerate(sites(w)):
                if bool(s & mask) == bool(b):
                    j = sites(w-b).index(s-b*mask)
                    for p in (0,1):
                        post[p][j] = pre[p][i]
            cache[word] = post
        return cache[word]

    pair = [sites(4).index(x) for x in (85,170)]
    pair_floor, all_floor = F(0), F(0)
    arithmetic = F(1,10**15)
    for j, word in enumerate(("1111","11101"),6):
        mass = [F(x,Q**2) for x in norm2(follow(word))[0]]
        pair_floor += (min(mass[i] for i in pair)-arithmetic)/2
        all_floor += (sum(mass)-max(mass)-69*arithmetic)/70
        assert min(mass) > F(1,10000)+arithmetic
        if j == 6:
            assert mass[pair[0]] > F(43,10000)+arithmetic
            assert mass[pair[1]] > F(91,10000)+arithmetic
        print(f"Moment {j}   " + "  ".join(f"{float(mass[i]):.10f}" for i in pair))
    assert pair_floor > F(2977,10**6) and all_floor > F(12,1000)
    print(f"Uniform-offset errors, pair >= {float(pair_floor):.9f}, "
          f"70-way >= {float(all_floor):.9f} (rounded)")

    cross = [zeros(70), zeros(70)]
    for prefix in ("0","1"):
        a,b = follow(prefix+"10")
        c,d = follow(prefix+"01")
        cross[0] += 2*(a*c+b*d).sum(axis=0)
        cross[1] += 2*(a*d-b*c).sum(axis=0)
    for name, group in (("70", list(range(70))), ("pair",pair)):
        x,y = [F(sum(z[i] for i in group),len(group)*Q**2) for z in cross]
        assert x*x+y*y > (F(19,1000)+2*arithmetic)**2
        print(f"Pilot {name:4s}  real {float(x):+.10f}  imaginary {float(y):+.10f}  "
              f"length {sqrt(x*x+y*y):.10f}")


def limits():
    # Numerators over 2^50 from R303 pair.txt, worst individual basis start.
    bounds = [140243649464564,92701336798125,64398949595455,
              44941399413714,31372433872967,21904464611361,15293048170753]
    t = [0,48,72,96,120,144,168,192]
    p = [F(1)] + [F(x,2**50) for x in bounds]
    m, s = F(0), F(0)
    for a,b,q in zip(t,t[1:],p):
        m += (b-a)*q
        s += (b*b-a*a)*q
    # For k>=1, P(T>192*k) <= p[-1]*r^(k-1).
    r = F(12,100)
    m += p[-1]*192/(1-r)
    s += p[-1]*192**2*(2/(1-r)**2+1/(1-r))
    print(f"Last occupied beat, E[T] <= {float(m):.6f}, E[T^2] <= {float(s):.6f}")
    assert 16*s < F(3042,10)**2 and 16*m < F(3083,100)**2
    print(f"Root error factors, systematic {4*sqrt(s):.7f}, independent {4*sqrt(m):.7f}")
    base = sqrt(.000024192)
    print(f"768-packet upper errors, residual 1e-4: {(base+4*sqrt(s)*1.e-4)**2:.9f}, "
          f"independent 1e-3: {(base+4*sqrt(m)*1.e-3)**2:.9f}")


def adaptive():
    """Counter recursion against the shifted-stream rule on every leaf."""
    n, w = 5, 2
    words = [b for b in product((0, 1), repeat=n) if sum(b) == w]
    theta = np.array([.3, -.4, .13, .08])
    drift = np.exp(1j*np.outer(theta, np.arange(w+1)))
    size = len(words)
    complete = np.zeros((size,size),complex)
    for leaf in product((0, 1), repeat=n):
        # Adapt both the axis angle and its azimuth to preceding results.
        rows = []
        for j, y in enumerate(leaf):
            a = .27 + .08*j + .07*sum(leaf[:j])
            z = np.exp(.9j*sum(leaf[:j]))
            rows.append(((cos(a), z*sin(a)), (-sin(a), z*cos(a)))[y])
        response, plain = [], []
        for b in words:
            counter = np.eye(w+1, dtype=complex)[0]
            for j, bit in enumerate(b):
                counter = rows[j][bit]*np.roll(counter, bit)
                if j < n-1:
                    counter *= drift[j]
            response.append(counter[w])
            tail = np.array([sum(b[j+1:]) for j in range(n-1)])
            plain.append(np.prod([r[b[j]] for j,r in enumerate(rows)]) *
                         np.exp(-1j*(theta@tail)))
        effect = np.outer(np.conj(response), response)
        assert np.max(abs(effect-np.outer(np.conj(plain), plain))) < 1.e-13
        complete += effect
    assert np.max(abs(complete-np.eye(size))) < 1.e-13
    print("Adaptive counter, 32 leaves on all 10 two-particle inputs checked")


def aliases():
    for n in range(2,11):
        for w in range(1,n//2+1):
            a = np.array(list(combinations(range(n),w)))
            prefixes = (a[:,:,None] < np.arange(1,n)).sum(axis=1)
            J = a.sum(axis=1)
            assert np.all(prefixes.sum(axis=1) == (n-1)*w-J)
            R = w*(n-w)
            assert J.max()-J.min() == R
            v = w*w*(n-2*w+1) + 2*sum(i*i for i in range(w))
            assert sum((prefixes[0]-prefixes[-1])**2) == v
            theta = pi/(2*R)
            assert abs(cos(theta*R)) < 1.e-14
    n, w = 768, 4
    R = w*(n-w)
    v = w*w*(n-2*w+1)+2*sum(i*i for i in range(w))
    print(f"Extreme histories n={n}, charge={w}, span={R}, "
          f"alias half-width={pi/(2*R):.10f} radians")
    err = (1-exp(-.01**2*v/2))/2
    assert (1-err)**27 < .001
    print(f"Independent normal RMS 0.01, sign error {err:.9f}, "
          f"27 correct probability {(1-err)**27:.9f}")
    for delta,N in ((.1,10**7),(.0001,10**13)):
        fail = 4*exp(-N*(.0189*sin(delta))**2/4)
        assert fail < .001 and .0001*sin(delta) > 1.e-14
        print(f"Calibration +/-{delta:g}, {N} launches per axis, "
              f"failure bound {fail:.9f}")


if __name__ == "__main__":
    adaptive()
    aliases()
    limits()
    short_ring()
