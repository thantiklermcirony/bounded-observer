"""R95. Offline Hanford noise comparison. Python and NumPy, no network."""
from gzip import decompress
from hashlib import sha256
from io import BytesIO
from math import pi, sqrt
from pathlib import Path
import numpy as np

if not __debug__:
    raise RuntimeError("Assertions are required. Run without -O.")

FILE = 'H-H1_GWOSC_4KHZ_R1-1126259447-32.txt.gz'
PACKED = 'fefe8717306109460b6c9cff74da6beb9e80ee624824b4b09bdd2c54ce9b4dfc'
STRAIN = '9bade84f00b0ac5640c2d6f4ab509bacd30f217e53981bd5832c8151f7eada34'
FS = 4096
SAMPLES = np.arange(FS)/FS
HANN = np.sin(pi*SAMPLES)**2
OFF = np.r_[0:12, 20:32]


def load():
    source = Path(__file__).resolve().with_name(FILE).read_bytes()
    assert sha256(source).hexdigest() == PACKED
    raw = decompress(source)
    assert sha256(raw).hexdigest() == STRAIN
    assert raw.splitlines()[1:3] == [b'# This file has 4096 samples per second',
                                   b'# starting GPS 1126259447 duration 32']
    x = np.loadtxt(BytesIO(raw))
    assert x.size == 32*FS and np.isfinite(x).all()
    assert np.all((OFF+1 <= 12) | (OFF >= 20))
    return x.reshape(32, FS)[OFF]


def spectrum(x):
    tapered = HANN*(x-x.mean(axis=-1, keepdims=True))
    ft = np.fft.rfft(tapered, axis=-1)/FS
    # Parseval with 1 Hz frequency spacing and one-sided endpoint correction.
    energy = 2*np.sum(abs(ft)**2, axis=-1)-abs(ft[..., 0])**2-abs(ft[..., -1])**2
    np.testing.assert_allclose(energy, np.mean(tapered**2, axis=-1), rtol=3e-13, atol=0)
    return ft


def noise(x, lo=20, hi=500):
    f = np.arange(lo, hi+1)
    assert 0 < lo < hi < FS//2
    psd = 2*np.mean(abs(spectrum(x)[:, f])**2, axis=0)/np.mean(HANN**2)
    assert np.all(psd > 0.)
    # Fourier phase for the trigger at the middle of a one-second record.
    H0 = (-1.)**f/(2j*pi*f)
    w = 4*abs(H0)**2/psd
    return f, psd, H0, w


# Distributions suggested by minimum-norm fitting, rounded before replay.
# Each row gives (offset in microseconds, total mass in ppm) reflected about zero.
# The verification needs a feasible candidate, not a particular optimizer.
TRIAL = {
    1: ((500., 1000000),),
    3: ((0., 132331), (1500., 867669)),
    10: ((0., 137504), (1662.5, 301909), (3323.7, 217605), (5000., 342982)),
    20: ((930.3, 204476), (2756.9, 190351), (4569.6, 184597), (6424.7, 161938),
         (8141.4, 120254), (10000., 138384)),
}


def choose5(f, W):
    # For each interior pair, project zero onto its segment to the endpoint pair.
    endpoint = np.cos(2*pi*f*.0025)

    def solve(us):
        diff = np.cos(2*pi*f*us*1.e-6)-endpoint
        denominator = np.dot(W, diff*diff)
        p = np.clip(-np.dot(W, endpoint*diff)/denominator, 0., 1.) if denominator else 0.
        return np.dot(W, (endpoint+p*diff)**2), us, p

    trial = min(solve(us) for us in range(0, 2501, 10))
    for step in (1., .1, .01, .001, .0001):
        trial = min(solve(trial[1]+j*step) for j in range(-10, 11)
                    if 0 <= trial[1]+j*step <= 2500.)
    _, us, p = trial
    return ((us, p), (2500., 1-p))


def bracket(f, w, ms, n=4096):
    T = ms/1000
    W = w/w.sum()
    if ms == 5:
        atoms = choose5(f, W)
    else:
        atoms = [(t, p/1.e6) for t, p in TRIAL[ms]]
    assert all(0 <= t <= ms*500 and p >= 0 for t, p in atoms)
    assert abs(sum(p for t, p in atoms)-1.) < 1.e-14
    candidate = sum(p*np.cos(2*pi*f*t*1.e-6) for t, p in atoms)
    upper = sqrt(np.dot(W, candidate**2))
    filt = candidate/upper
    grid = np.linspace(0, T/2, n+1)
    dual = np.cos(2*pi*np.outer(grid, f)) @ (W*filt)
    loss = np.dot(W*abs(filt), (2*pi*f)**2)*(T/(2*n))**2/8
    lower = dual.min()-loss
    assert 0 < lower <= upper <= 1
    return lower, upper, filt, atoms, loss


def main_test(x):
    f, psd, H0, w = noise(x)
    h0 = 1/sqrt(w.sum())
    print('Hanford GW150914 v3. SHA-256 checks passed. 24 off-event one-second records.')
    print('median ASD in 11 bins about 30, 100, 200, 400 Hz, 1/sqrt(Hz)')
    print(' '.join('%.6e' % sqrt(np.median(psd[abs(f-u) <= 5])) for u in (30, 100, 200, 400)))
    print('instantaneous strain at unit ideal SNR %.8e' % h0)
    print('T ms  linear ramp h1   lower ratio  upper ratio  conservative h1   short-band h1')
    for ms in (1, 3, 5, 10, 20):
        a, b, filt, atoms, loss = bracket(f, w, ms)
        assert a/b > .9997
        T = ms/1000
        ramp = 1/sqrt(w @ np.sinc(T*f)**2)
        short = np.where(f*T <= .5, np.cos(pi*f*T), 0.)
        short_h = 1/sqrt(w @ short**2)
        assert ramp <= h0/a and short_h >= h0/b
        if ms == 1:
            assert abs(short_h-h0/b) < 1e-34
        if ms == 5:
            assert b-a < 1.e-6
            h5 = h0/a
            saved = atoms, loss, a, b
        print(f'{ms:>4}   {ramp:.8e}   {a:.8f}   {b:.8f}   {h0/a:.8e}    {short_h:.8e}')
    atoms, loss, a, b = saved
    print('5 ms positive offsets (us), total masses across each reflected pair')
    for t, p in atoms:
        print(f'{t:.2f} {p:.6f}')
    print(f'interpolation penalty {loss:.6g}, h1 bracket {h0/b:.9e} {h0/a:.9e}')
    # Naive FFT of a truncated plateau introduces a second edge at the boundary.
    rise = np.clip(.5+(SAMPLES-.5)/.005, 0., 1.)
    wrong = np.fft.rfft(rise)[f]/FS
    ratio = sqrt(4*np.sum(abs(wrong)**2/psd)/(w @ np.sinc(.005*f)**2))
    print('5 ms naive untapered periodic-FFT SNR / correct ramp SNR %.6f' % ratio)
    print('lower frequency cutoff Hz and 5 ms robust one-SNR strain')
    for cutoff in (20, 30, 50, 100):
        freq, _, _, weight = noise(x, cutoff)
        low, high, _, _, _ = bracket(freq, weight, 5)
        print(f'{cutoff:3}   {1/(sqrt(weight.sum())*low):.7e}   relative gap {1-low/high:.3e}')
    return h0, h5


def injections(train, hold):
    f, p, H0, w = noise(train)
    low, high, filt, _, _ = bracket(f, w, 5)
    template = H0*filt/sqrt(w.sum())
    assert abs(4*np.sum(abs(template)**2/p)-1.) < 2.e-14

    def statistic(arr):
        return 4*np.real(spectrum(arr)[:, f] @ np.conj(template/p))

    y = statistic(hold)
    amplitude = 4.51215e-22
    injected = amplitude*np.clip(.5+(SAMPLES-.5)/.005, 0., 1.)
    diff = statistic(hold+injected)-y
    expected = 4*amplitude*np.real(np.sum(H0*np.sinc(.005*f)*np.conj(template/p)))
    assert np.max(abs(diff-expected)) < 1.e-4
    assert np.ptp(diff) < 1.e-10
    print(f'{1/(sqrt(w.sum())*low):.7e}   {np.mean(y): .5f} {np.std(y,ddof=1):.5f}'
          f'   {np.mean(diff):.6f} {expected:.6f}')


def scale(h0, h5):
    c, G, GM_sun, Mpc = 299792458., 6.67430e-11, 1.3271244e20, 3.085677581491367e22
    C = sqrt(.14607908213801177/4)
    response = 4*GM_sun/(c*c*Mpc)
    print('single-axis RMS coefficient, strain per solar mass at 1 Mpc')
    print(f'{C:.9f}   {response*C:.7e}')
    print(f'any monotone profile, necessary mass per Mpc for SNR 1, using cap: {h0/(response*(15/32)):.8g}')
    print('5 ms: solar masses per Mpc at target SNR 1 and 8, same projected coefficient')
    print(f'{h5/(response*C):.8g}   {8*h5/(response*C):.8g}')
    # Illustrative upper bound for uncorrelated microscopic emissions.
    T = .005
    m = 6.62607015e-34*4800/c  # parent rest energy h_P c (48 inverse cm)
    R = c*T
    M = c*c*R/(2*G)
    print('single parent kg, generous mass cap in solar units, effective random mass in kg')
    print(f'{m:.7e}  {M*G/GM_sun:.6f}  {sqrt(m*M):.8g}')
    for label, r in [('100 cT', 100*R), ('1 Mpc', Mpc)]:
        one = 4*G*m*C/(r*c*c)
        ensemble = 4*G*sqrt(m*M)*C/(r*c*c)
        print(f'{label}: RMS single h {one:.7e}, incoherent effective h <= {ensemble:.7e},'
              f' ideal oracle RMS SNR <= {ensemble/h0:.7e}')
        assert ensemble/h0 < 1.e-15
    print('PASS Parseval, candidate distributions, dual response, folded injections and scales')


if __name__ == '__main__':
    data = load()
    instant, robust = main_test(data)
    print('5 ms separate fits: h1, held-out mean and sample sd, injected shift and analytic shift')
    injections(data[:12], data[12:])
    injections(data[12:], data[:12])
    scale(instant, robust)
