"""R393. Synthetic audits of clock scores, entropy witnesses and shared clocks."""
from itertools import product, combinations
from math import cos, exp, log, log2, pi, sin, sqrt, comb
import numpy as np

rng = np.random.default_rng(393)
T = lambda a: a.conj().T
X = np.array([[0, 1], [1, 0]], complex)
Z = np.diag([1., -1.]).astype(complex)
Y = 1j * X @ Z
I = np.eye(2)
kron = np.kron


def h(p):
    return -sum(x * log2(x) for x in (p, 1-p) if x > 0)


def unit(d):
    return np.linalg.qr(rng.normal(size=(d, d)) + 1j*rng.normal(size=(d, d)))[0]


def instrument(a, disturb=False):
    """Unitary within each outcome eigenspace after projection."""
    w, v = np.linalg.eigh(a)
    pairs = []
    for s in (1, -1):
        u = v[:, s*w > 0]
        b = unit(u.shape[1]) if disturb else np.eye(u.shape[1])
        pairs.append((s, u @ b @ T(u)))
    return pairs


def trace(a):
    return np.trace(a).real/len(a)


def square(a):
    return trace(T(a) @ a)


def sweep(series):
    """Enumerate branches. Record Z bits and calculate final mismatch."""
    d = len(series[0][0][1])
    states = [((), np.eye(d)/d)]
    for j, ins in enumerate(series):
        states = [(word + ((s,) if j % 2 else ()), a @ rho @ T(a))
                  for word, rho in states for s, a in ins]
    assert np.max(np.abs(sum(rho for _, rho in states)-np.eye(d)/d)) < 1e-11
    probabilities = {}
    errors = np.zeros(len(series)//2)
    for word, rho in states:
        probabilities[word] = probabilities.get(word, 0.) + np.trace(rho).real
        for i, bit in enumerate(word):
            for s, a in series[2*i+1]:
                if s != bit:
                    errors[i] += np.trace(a @ rho @ T(a)).real
    return -sum(x*log2(x) for x in probabilities.values() if x > 0), errors


def midpoint(a, b, u):
    return trace((a-b) @ T(u) @ a @ u + (a+b) @ T(u) @ b @ u)/(2*sqrt(2))


def polar():
    for d in np.linspace(-1, 1, 101):
        f = (sqrt(1+d)+sqrt(1-d))/2
        assert 1-h((1+d)/2) <= 4*(1-f)/log(2)+1e-12
        for y in np.linspace(0, 1, 41):
            b = lambda x: 1-(sqrt(1+x)+sqrt(1-x))/2
            assert b(d*y)*b(1) >= b(d)*b(y)-1e-13
        if abs(d) == 1:
            continue
        a, b = X, d*X+sqrt(1-d*d)*Z
        v, w = (a-b)/sqrt(2-2*d), (a+b)/sqrt(2+2*d)
        xp, zp = (v+w)/sqrt(2), (w-v)/sqrt(2)
        assert square(xp @ zp + zp @ xp) < 1e-20
        for err in (a-xp, b-zp):
            assert abs(square(err)-2*(1-f)) < 1e-11
    print("101 sector values. Midpoint entropy, 4141 window pairs, 99 roundings checked.")


def arbitrary_updates():
    tight = 0
    for run in range(36):
        axes = []
        for j in range(2):
            a, d = unit(4), rng.uniform(-1, 1)
            axes.extend([a @ kron(s, I) @ T(a)
                         for s in (X, d*X+sqrt(1-d*d)*Z)])
        series = [instrument(p, True) for p in axes]
        u = unit(4)
        if run >= 32:
            a = (.0001, .001, .01, .02)[run-32]
            v = cos(a)*np.eye(4)+1j*sin(a)*kron(X, X)
            axes = [kron(X, I), kron(Z, I), kron(I, X),
                    v @ kron(I, cos(a)*Z+sin(a)*X) @ T(v)]
            series = [instrument(p) for p in axes]
            half = cos(pi/8)*I+1j*sin(pi/8)*Y
            u = kron(half, half)
        fs = [midpoint(axes[i], axes[i+1], u) for i in (0, 2)]
        hz, errors = sweep(series)
        assert hz >= sum(1-4*(1-f)/log(2) for f in fs)-1e-11
        assert hz-sum(map(h, errors)) <= 2+1e-10
        for i, p in enumerate(axes):
            eps = 0.
            for j, q in enumerate(axes):
                if j == (i ^ 1):
                    t = square(p @ q + q @ p)/4
                    assert t <= 8*(1-fs[i//2])+1e-11
                else:
                    t = square(p @ q - q @ p)/4
                    out = sum(square(p @ k-k @ p)/4 for _, k in series[j])
                    assert t <= 2*out+1e-11
                eps += t
            bias = 0.
            for bits in product((0, 1), repeat=4):
                w = np.eye(4)
                for bit, q in zip(bits, axes):
                    if bit:
                        w = w @ q
                bias += (-1)**bits[i ^ 1]*trace(T(w) @ p @ w @ p)/16
            prob = (1-bias)/2
            assert prob <= eps+1e-11
            if eps < .005:
                tight += 1
    assert tight >= 16
    print("32 non-Luders, 4 near-ideal calibrations. 144 parity decoders checked.")


def overlap():
    # Three labels, labels 0 and 2 on the same qubit.
    sites = [0, 1, 0]
    tests = [kron(p, I) if j == 0 else kron(I, p) for j in sites for p in (X, Z)]
    hz, err = sweep(list(map(instrument, tests)))
    assert abs(hz-3) < 1e-10 and np.allclose(err, [.5, 0., 0.])
    u = cos(pi/8)*I+1j*sin(pi/8)*Y
    for x, z in zip(tests[::2], tests[1::2]):
        assert abs(midpoint(x, z, kron(u, u))-1) < 1e-11
    print("3 labels on 2 qubits. All midpoints perfect. Readback errors 0.5, 0, 0.")
    m, r = 3, 2
    # r+1 consecutive binary convolution rows with a shifted start.
    for diff in range(1, 2**m):
        hist = np.zeros(2**(r+1), int)
        for seed in range(2**(m+r)):
            val = sum((((seed >> row) & diff).bit_count() % 2) << row
                      for row in range(r+1))
            hist[val] += 1
        assert min(hist) == max(hist) == 2**(m-1)
    n, count = 12, 4
    hist = {p: 0 for p in combinations(range(n), 2)}
    for center in range(n-1):
        pairs = [(n-1, center)] + [((center-i) % (n-1), (center+i) % (n-1))
                                 for i in range(1, n//2)]
        assert len({a for pair in pairs for a in pair}) == n
        for start in range(n//2):
            for edge in (pairs+pairs)[start:start+count]:
                hist[tuple(sorted(edge))] += 1
    assert all(x == count for x in hist.values())
    print("Binary masks for 8 labels and 4 qubits. 66 matching masks for 12 labels verified.")
    n, count = 1024, 384
    print("1024 labels. log2 dimension %.6f, worst pair error %.9f, readback %.6f."
          % (n-count+10+log2(n*(n-1)/2), count/(n*(n-1)), count/(2*n)))


def clock():
    for length in (2, 8, 32, 128):
        n = 4*length
        z = (1+1j)*1j**(np.arange(n)//length)
        s = np.array([np.vdot(z, np.roll(z, -r))/(2*n) for r in range(n)])
        u = np.arange(length+1)/length
        assert np.max(abs(s[:length+1]-(1-u+1j*u))) < 1e-11
        angles = np.linspace(0, pi/2, 1025)
        p = np.arange(n)
        probs = abs(np.fft.ifft(np.exp(-1j*np.outer(angles, p)), axis=1))**2
        curve = probs @ s
        triangular = 1-angles*2/pi+1j*angles*2/pi
        bound = (1+.5*sum(1/i for i in range(1, n//2+1)))/length
        assert np.max(abs(curve-triangular)) < sqrt(2)*bound
        fs = (curve*np.exp(-1j*angles)).real
        assert abs(fs[512]-1/sqrt(2)) < 1e-11 and abs(fs[-1]-1) < 1e-11
        assert min(fs) >= 1/sqrt(2)-sqrt(2)*bound
        print("L=%3d. Grid minimum score %.7f. Uniform analytic allowance %.7f."
              % (length, min(fs), sqrt(2)*bound))


def confidence():
    # One-sided bounded-variable tails, designed example only.
    p0 = (1+.98/sqrt(2))/2
    good = (1+1/sqrt(2))/2
    s = 1-4*.02/log(2)-h(.01)
    assert s > .8 and p0 < .85 < good
    false = max(exp(-600000*(.85-p0)**2), .99**700)
    miss = exp(-600000*(good-.85)**2)
    print("Sweep bit fraction %.8f. Null bound %.8f, ideal miss bound %.8f."%
          (s, false, miss))
    assert false < .0009 and miss < .0006


def layers():
    # Compare both endpoint states under the replacement channels.
    for j in range(40):
        x, d = X, rng.uniform(-1., 1.)
        z = sqrt(1-d*d)*Z+d*X
        a = (x+1j*z)/2
        p, q = T(a) @ a, a @ T(a)
        t = (x @ z+z @ x)/4
        pos, neg = (p, T(a), t), (a, q, t)
        v = unit(2)
        rho = v @ np.diag([.15, .85]) @ T(v)
        tp = sum(k @ rho @ T(k) for k in pos)
        tn = sum(k @ rho @ T(k) for k in neg)
        assert abs(np.trace(tp)-1)+abs(np.trace(tn)-1) < 1e-11
        assert np.allclose(sum(k @ T(k) for k in pos+neg), 2*I)
        assert np.trace(tp @ q).real <= d*d+1e-11
        assert np.linalg.norm(tn-a @ tp @ T(a), ord="nuc") <= 4*abs(d)+1e-11
        u, f = unit(2), np.exp(2j*pi*rng.random())
        err = u @ a - f*a @ u
        assert abs(np.trace((tn-f*tp) @ u)) <= 5*abs(d)+sqrt(np.trace(tp @ T(err) @ err).real)+1e-11
    print("40 channel pairs checked for trace, mean calibration and phase transfer.")
    for n, cut in [(6, 2), (7, 3), (8, 4)]:
        words = [w for w in product((-1, 1), repeat=n) if abs(sum(w)) <= cut]
        index = {w:j for j, w in enumerate(words)}
        extra = comb(n-1, (n+cut)//2)
        levels = np.array([sum(w) for w in words]+[-cut-2]*extra+[cut+2]*extra)
        num = len(levels)
        outside = np.mean(abs(levels)>cut-4)
        axes = []
        for i in range(n):
            match, cursor = np.zeros(num, int), {-1:len(words), 1:len(words)+extra}
            y = np.array([w[i] for w in words]+[-1]*extra+[1]*extra)
            for j, w in enumerate(words):
                v = w[:i]+(-w[i],)+w[i+1:]
                if v in index:
                    match[j] = index[v]
                else:
                    s = -w[i]
                    match[j] = cursor[s]
                    match[cursor[s]] = j
                    cursor[s] += 1
            assert np.all(match[match] == np.arange(num))
            assert np.all(levels-levels[match] == 2*y)
            assert np.all(y == -y[match])
            axes.append((match, y))
        for (ax, ay), (bx, by) in combinations(axes, 2):
            interior = abs(levels) <= cut-4
            assert np.all(ax[bx][interior] == bx[ax][interior])
            assert np.all(ay[bx][interior] == ay[interior])
            assert np.all(by[ax][interior] == by[interior])
        s = np.arange(-n, n+1, 2)
        probs = np.array([comb(n, k)/2**n for k in range(n+1)])
        tail = abs(s)>cut
        c = (probs @ (abs(s)*np.maximum(abs(s)-cut, 0)))/(probs @ (abs(s)*tail))
        clipped = np.where(tail, np.sign(s)*(cut+c), s)
        assert abs(probs @ (s*clipped)-n) < 1e-11
        print("Clocks %d. Cut %d. Matched carrier %d. Exterior %.5f. Rate correction %.5f."
              % (n, cut, num, outside, c))


if __name__ == "__main__":
    polar()
    arbitrary_updates()
    overlap()
    clock()
    confidence()
    layers()
