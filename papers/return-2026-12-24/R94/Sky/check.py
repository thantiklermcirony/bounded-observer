"""R94. Conditional invisible/visible population budgets. Python standard library only."""
from argparse import ArgumentParser
from fractions import Fraction as Q
from hashlib import sha256
from math import pi, expm1, log1p, sqrt, fsum
from pathlib import Path
from gzip import decompress
from struct import iter_unpack

if not __debug__:
    raise RuntimeError("Assertions are required. Run without -O.")

DIR = Path(__file__).resolve().parent
FIRAS_HASH = '04b4d6f8ea31d137d4fd4bfb677331473e259d277afde28986f2d2141ebb2d14'
FITS_HASH = '0331c1c5090849628ae6eb9c92a0e610dc02c6a47ada6746e5591b915e99fedd'
HFI_HASH = {
    217: 'e417632acb8373d34768da4efb398b8e2f560b9500568e95f61b5f4f2bd3b5e5',
    353: 'da2b79c706d4a77716bc0b014daa7b4629266ec6bb8637bdd257696183e51ac7',
    857: '3aeab4b6d5f514aad75807802498a8513328747313a1e413f1cf00e8a04af746',
}
# Odegard et al. (2019), Table 9, column 1, kJy/sr. No color correction.
OBS = {217: (60, 23), 353: (149, 17), 857: (576, 34)}
# Gap and daughter mass, each expressed as energy divided by h_P c in cm^-1.
MODE = {'RA': (36, 12), 'RB': (24, 12), 'CA': (108, 36), 'CB': (24, 36)}
C = 299792458
H = 6.62607015e-34
KB = 1.380649e-23
MPC = 3.085677581491367e22
G = 6.67430e-11
RHO = 3*(1e5/MPC)**2*.120/(8*pi*G)
INTENSITY = 1e9*RHO*C**3/(4*pi)
IREF = 4832000  # rounded down at fixed central parameters
assert IREF <= INTENSITY < IREF+1000


def raw(band):
    payload = decompress((DIR/f'BANDPASS_F{band}.dat.gz').read_bytes())
    assert sha256(payload).hexdigest() == HFI_HASH[band]
    return payload


def crosscheck(path):
    # Read just the structure of this pinned FITS file, not a general FITS reader.
    data = Path(path).read_bytes()
    assert sha256(data).hexdigest() == FITS_HASH
    pos, found = 0, set()
    while pos < len(data):
        header = {}
        while True:
            field = data[pos:pos+80].decode('ascii')
            pos += 80
            k = field[:8].strip()
            if k == 'END':
                break
            if field[8:10] == '= ':
                val = field[10:].lstrip()
                header[k] = val.split("'")[1].strip() if val.startswith("'") else val.split('/')[0].strip()
        pos = (pos+2879)//2880*2880
        n = int(header.get('NAXIS1', 0))*int(header.get('NAXIS2', 0))
        for band in HFI_HASH:
            if header.get('EXTNAME') == f'BANDPASS_F{band}':
                assert header['NAXIS1'] == '13' and header['TUNIT1'] == '1/cm'
                assert [header[f'TFORM{i}'] for i in range(1, 5)] == ['E', 'E', 'E', 'L']
                assert data[pos:pos+n] == raw(band)
                found.add(band)
        pos += (n+2879)//2880*2880
    assert found == set(HFI_HASH)
    print("PASS original HFI RIMO file and three exact table payloads")


def firas():
    content = (DIR/'FIRAS_CIB_spectrum.dat').read_bytes()
    assert sha256(content).hexdigest() == FIRAS_HASH
    rows = [list(map(float, s.split())) for s in content.splitlines()[5:]]
    assert len(rows) == 200 and all(len(r) == 4 for r in rows)
    assert rows[0][0] < 5 < 80 < rows[-1][0]
    power = [0.]*3
    for left, right in zip(rows, rows[1:]):
        x, y = left[0], right[0]
        assert x < y
        a, b = max(x, 5.), min(y, 80.)
        if a < b:
            for j in range(3):
                l, r = left[1+j], right[1+j]
                val = l+((a+b)/2-x)*(r-l)/(y-x)
                # 1 MJy/sr = 1e-20 SI, dnu/dq=100c, 1 W=1e9 nW.
                power[j] += (b-a)*val*C*1e-9
    def fit(q):
        nu = q*100*C
        return 1.3e-5*(q/100)**.64*2*H*nu**3/C**2/expm1(H*nu/(KB*18.5))*100*C*1e9
    def midpoint(n):
        return fsum(fit(5+75*(i+.5)/n) for i in range(n))*75/n
    approx = midpoint(10000)
    assert abs(approx-midpoint(20000)) < 1.e-7
    print('FIRAS integrated 5-80 cm^-1 in nW/m^2/sr, three methods, then rounded analytic fit')
    print(' '.join(f'{x:.6f}' for x in power+[approx]))
    assert 13.5 < approx < 14.5


def endpoint(d, m):
    return Q(d*(2*m+d), 2*(m+d))


def band_budget():
    print('mode M u minimum in-band fraction, upper processed fraction at I=14,28')
    minima = []
    for name, (d, m) in MODE.items():
        M, u = m+d, endpoint(d, m)
        s = u*Q(2, 3)
        assert 10 < s and u < 80
        eta = (s-5)/M
        minima.append(eta)
        print(name, M, u, eta, *(f'{float(I/IREF/eta):.8g}' for I in (14, 28)))
        # Sharp limit: at z=1/2 take collinear photons and one just below the band.
        for n in (10, 100, 1000):
            x = 5-Q(1, n)
            y = s-x
            assert x < 5 <= y <= 80 and y/M == eta+Q(1, n*M)
            assert (M-u)**2-u**2 == m*m
    assert min(minima) == Q(13, 100)
    print('all modes at 28, complete escape', f'{float(28/IREF/min(minima)):.8g}')
    # Two explicit loss-of-coverage constructions. Collinear soft pair, or a
    # back-to-back equal pair with the daughter at rest.
    assert endpoint(24, 12)/2/2 < 5
    assert 108*2/2 > 80


# Positive sums are rounded outwards to avoid giant rational denominators.
UNIT = 10**16


def ceil_unit(q):
    return -((-q.numerator*UNIT)//q.denominator)


def floor_unit(q):
    return q.numerator*UNIT//q.denominator


def response(band):
    rows = list(iter_unpack('>fffc', raw(band)))
    assert all(flag in (b'T', b'F') and r >= 0 for x, r, err, flag in rows)
    assert rows[0][0] == 0
    pts = [(Q(x), Q(r)) for x, r, err, flag in rows if flag == b'F' and x > 0]
    # Piecewise linear transmission. D = integral R(q) dq/q.
    pieces, upper, lower = [], 0, 0
    for (a, left), (b, right) in zip(pts, pts[1:]):
        assert a < b
        area = (b-a)*(left+right)/2
        upper += ceil_unit(area/a)
        lower += floor_unit(area/b)
        if a <= 68:  # all spectra vanish beyond this wavenumber
            pieces.append((a, b, area))
    print(band, len(rows), len(pts), f'{lower/UNIT:.8f}', f'{upper/UNIT:.8f}')
    return Q(upper, UNIT), pieces


def density(d, m):
    M, u = m+d, endpoint(d, m)
    mode = d/(2*u)
    def kernel(t):
        if t >= 1:
            return Q(0)
        return (t*(1-t)/(1-2*u*t/M))**3
    n = 2000
    total = 0
    for i in range(n):
        # Clamp the unique mode to each interval to bound the normalizer above.
        t = max(Q(i, n), min(Q(i+1, n), mode))
        total += ceil_unit(kernel(t))
    return u, M, kernel, Q(total, n*UNIT)


def bound(shape, instrument):
    u, M, kernel, norm = shape
    denominator, segments = instrument
    total = 0
    for a, b, area in segments:
        if a >= u:
            break
        lo, hi = a/u, b*Q(3, 2)/u
        # t K(t) log-concave on (0,1), zero above 1.
        val = min(lo*kernel(lo), hi*kernel(hi))
        total += floor_unit(area*val)
    return 2*Q(total, UNIT)/(M*norm*denominator)


def numerical(shape, instrument):
    # Independent floating-point check: uniform source grid for normalization,
    # composite trapezoids for the response, 51 redshifts. No proof by sampling.
    u, M, _, _ = shape
    u = float(u)
    def K(t):
        return (t*(1-t)/(1-2*u*t/M))**3 if 0 < t < 1 else 0.
    norm = fsum(K(i/10000) for i in range(1, 10000))/10000
    raw_rows = list(iter_unpack('>fffc', raw(instrument)))
    points = [(x, y) for x, y, _, flag in raw_rows if x > 0 and flag == b'F']
    areas = [(a, y, b, r) for (a, y), (b, r) in zip(points, points[1:])]
    D = fsum((b-a)*(y/a+r/b)/2 for a, y, b, r in areas)
    segments = [(a, y, b, r) for a, y, b, r in areas if a <= u]
    def test(z):
        def g(q):
            t = q*(1+z)/u
            return t*K(t)
        return fsum((b-a)*(y*g(a)+r*g(b)) for a, y, b, r in segments)/(M*norm*D)
    return min(test(i/100) for i in range(51))


def mixture(mapping, branch, bands):
    # Exact two-variable LP. Produce a feasible primal point and an equal-cost
    # positive dual certificate for the two chosen relaxed constraints.
    j, k = bands
    a, b = (mapping[j][branch+tag] for tag in 'AB')
    c, d = (mapping[k][branch+tag] for tag in 'AB')
    det = a*d-b*c
    w, v = (d-c)/det, (a-b)/det
    assert w >= 0 and v >= 0 and w*a+v*c == w*b+v*d == 1
    def budget(f):
        mean, err = OBS[f]
        return Q(f*(mean+3*err), 100000*IREF)
    u, t = budget(j), budget(k)
    A, B = (d*u-b*t)/det, (a*t-c*u)/det
    assert A >= 0 and B >= 0 and A+B == w*u+v*t
    assert a*A+b*B == u and c*A+d*B == t
    print(branch, j, k, 'dual weights', f'{float(w):.7f}', f'{float(v):.7f}')
    print('A alone, B alone, mixture', *(f'{float(x):.8g}' for x in (min(u/a, t/c), min(u/b, t/d), A+B)))
    return A+B


def contact():
    print('HFI GHz, input records, used nodes, D lower and upper')
    resp = {v: response(v) for v in OBS}
    model = {tag: density(*spec) for tag, spec in MODE.items()}
    result = {}
    for v, instrument in resp.items():
        result[v] = {}
        target = 'RA RB CA CB'.split() if v == 217 else ('RA RB'.split() if v == 353 else 'CA CB'.split())
        for tag in target:
            low = bound(model[tag], instrument)
            test_min = numerical(model[tag], v)
            assert 0 < low <= test_min
            # Explicit outward rounding for the reported lower coefficients.
            low = Q(low*10**7//1, 10**7)
            result[v][tag] = low
            print(v, tag, 'certified lower, sampled minimum', f'{float(low):.7f}', f'{test_min:.7f}')
    limR = mixture(result, 'R', (217, 353))
    limC = mixture(result, 'C', (217, 857))
    assert limR < Q(8, 10**7) and limC < Q(12, 10**6)
    print('lifetime / elapsed interval if all initially excited and transparent',
          *(f'{-1/log1p(-float(q)):.3f}' for q in (limR, limC)))
    print('PASS raw data hashes, kinematics, response bounds and two mixture duals')


if __name__ == '__main__':
    parser = ArgumentParser()
    parser.add_argument('--rimo', metavar='PATH', help='optional original HFI_RIMO_R2.00.fits')
    options = parser.parse_args()
    if options.rimo:
        crosscheck(options.rimo)
    print(f'rho_ref kg/m^3 {RHO:.8g}, I_ref nW/m^2/sr {INTENSITY:.4f}, divisor used {IREF}')
    print(f'b in meV {24*H*100*C/(1.602176634e-22):.8f}')
    firas()
    band_budget()
    contact()
