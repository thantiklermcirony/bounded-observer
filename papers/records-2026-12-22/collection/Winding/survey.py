"""Bounds from six archived radial BAO summaries. Python 3.12, python-flint 0.9.0."""
from pathlib import Path
from hashlib import sha256
from flint import arb as F, ctx

ctx.prec = 128
root = Path(__file__).resolve().parent.parent / 'Return-Field'


def archived(key, digest):
    data = (root / ('desi_gaussian_bao_ALL_GCcomb_' + key + '.txt')).read_bytes()
    if sha256(data).hexdigest() != digest:
        raise ValueError('Unexpected bytes in ' + key)
    return [line.split() for line in data.decode('ascii').splitlines() if line and not line.startswith('#')]


mean = archived('mean', '9ac154ab583ce759c0f7eef3c978c7c70a6ead2d18774caceadf1a350a640585')
cov = archived('cov', '252a143274c8a07c78694c119617d36594f6d7965d00319ca611c6ffb886e509')
idx = [i for i, row in enumerate(mean) if row[2] == 'DH_over_rs']
assert idx == [2, 4, 6, 8, 10, 11]
# Marginalize out transverse/volume readings. The resulting radial block is diagonal.
assert all(int(F(cov[i][j]).unique_fmpz()) == 0 for i in idx for j in idx if i != j)
Y = [1 + F(mean[i][0]) for i in idx]
D = [F(mean[i][1]) for i in idx]
S = [F(cov[i][i]).sqrt() for i in idx]


def emit(label, *values):
    assert all(x.rad() < F('1e-22') for x in values)
    print(label, *[x.str(10, radius=False) for x in values])


def endpoints():
    G = [y * y.sqrt() * z for y, z in zip(Y, D)]
    E = [y * y.sqrt() * z for y, z in zip(Y, S)]
    print('y DH/r_d error scaled scaled_error')
    for row in zip(Y, D, S, G, E):
        emit('row', *row)
    ratio = G[0] / G[-1]
    emit('center half_width derivative_ratio', (Y[0]*Y[-1]).sqrt(), (Y[-1]/Y[0]).log()/2, ratio)
    assert F('.7734') < ratio < F('.7735')
    threshold = (G[-1] - G[0]) / (E[0] + E[-1])
    assert all(abs(a-b) <= threshold*(s+t) for i,(a,s) in enumerate(zip(G,E))
               for j,(b,t) in enumerate(zip(G,E)) if i < j and (i,j) != (0,5))
    fitted = sum(a/s**2 for a,s in zip(G,E)) / sum(1/s**2 for s in E)
    score = sum(((a-fitted)/s)**2 for a,s in zip(G,E))
    emit('min_box_width fitted_scaled quadratic_residual', threshold, fitted, score)
    assert F('8.42') < threshold < F('8.44')


def envelope(B, t, center=2, bins=8, N=2048):
    # Assume 0 <= d log H / d log y <= B (no smoothness beyond absolute continuity).
    v = Y[center]
    d = (v/Y[0]).log()
    assert v*d.exp() < Y[-1]
    widths = [t*s for s in S]
    lower = [a-b for a,b in zip(D,widths)]
    upper = [a+b for a,b in zip(D,widths)]
    assert min(lower) > 0
    # Central values themselves are compatible with the imposed slope range.
    assert all(D[i] > D[i+1] and D[i] * Y[i]**B < D[i+1] * Y[i+1]**B for i in range(5))
    sums = [[F(0), F(0), F(0), F(0)] for _ in range(bins)]
    cuts = [lower[center] + 2*widths[center]*j/bins for j in range(bins+1)]

    def bounds(y):
        # Contributions from the central measurement are added separately.
        l, h = F(0), F(1000)
        for i, z in enumerate(Y):
            if i == center:
                continue
            f = (z/y)**B
            l = l.max(lower[i]*f.min(1))
            h = h.min(upper[i]*f.max(1))
        # 1000 exceeds the first-row upper bound, which applies throughout.
        return l, h

    # The common factor d/N cancels. Each subbox uses the same central
    # observation in the numerator and denominator.
    a = F(1)
    assert upper[0] < 1000
    for j in range(N):
        b = (d*(j+1)/N).exp()
        tl = bounds(v/a)[0]
        th = bounds(v/b)[1]
        ml = bounds(v*b)[0]
        mh = bounds(v*a)[1]
        r, k, z = b**B, a**3, b**3
        for i,row in enumerate(sums):
            row[0] += tl.max(cuts[i])
            row[1] += th.min(cuts[i+1]*r)
            row[2] += k*ml.max(cuts[i]/r)
            row[3] += z*mh.min(cuts[i+1])
        a = b
    low, high = F(1000), F(0)
    for tl, th, ml, mh in sums:
        assert ml > 0 and mh > 0
        low, high = low.min(tl/mh), high.max(th/ml)
    emit('B=%d t=%d ratio_bounds' % (B,t), low, high)
    return low, high


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Use Python with assertions enabled')
    endpoints()
    emit('window_y_min y_center y_max half_width', Y[0], Y[2], Y[2]**2/Y[0], (Y[2]/Y[0]).log())
    assert envelope(2,2)[1] < F('.994')
    assert envelope(3,1)[1] < F('.999')

