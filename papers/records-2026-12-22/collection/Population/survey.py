"""BOSS DR12 local curvature diagnostic. Offline, no fit to a BAO template."""
from pathlib import Path
import math
import numpy as np
from scipy.integrate import quad
from scipy.stats import norm

H_FID, RD_FID = .676, 147.78
A, C, W = .00080594, .00034124, 1e-7
# (central bin or band centre in h^-1 Mpc, bins per band)
WINDOWS = ((102.5, 3), (97.5, 3), (100, 2), (105, 2), (100, 4), (105, 4))
# Five contiguous equal-width bands, array ordered from left to right.
WEIGHTS = np.array([[0, -.5, 1, -.5, 0], [0, -1, 1, 0, 0],
                    [0, 0, 1, -1, 0], [1/6, -2/3, 1, -2/3, 1/6]])
NTAIL = 3*(9*8 + 2*len(WINDOWS)*len(WEIGHTS))
CUT = norm.isf(.05/NTAIL)


def load():
    txt = Path(__file__).with_name('survey_sdss.txt').read_text(encoding='utf-8')
    blocks = txt.split('## ')[1:]
    assert len(blocks) == 7
    values = [np.loadtxt(block.splitlines()[1:]) for block in blocks]
    for i, (redshift, alpha, sigma) in enumerate(values[-1]):
        s, y, err = values[2*i].T
        cov = values[2*i+1]
        assert all(t.startswith(f'Ross_2016_COMBINEDDR12_zbin{i+1}_')
                   for t in blocks[2*i:2*i+2])
        assert np.array_equal(s, np.arange(52.5, 155, 5))
        assert cov.shape == (len(s), len(s)) and np.array_equal(cov, cov.T)
        np.linalg.cholesky(cov)
        assert np.max(abs(err**2/cov.diagonal()-1)) < 1e-9
        yield redshift, alpha, sigma, s, y, cov


def contrasts(s, y, cov, centre, n):
    band = (abs(s[None, :]-(centre+5*n*np.arange(-2, 3)[:, None])) < 2.5*n)/n
    assert np.allclose(band.sum(axis=1), 1)
    mat = WEIGHTS @ band
    x = (s-centre)/10
    assert max(abs(mat[0] @ x**j) for j in range(2)) < 1e-12
    assert max(abs(mat[3] @ x**j) for j in range(4)) < 1e-12
    value = mat @ y
    err = np.sqrt(np.diag(mat @ cov @ mat.T))
    return band @ y, value, err


def maximum(s, y, cov):
    mask = (s >= 80) & (s < 125)
    a, b, v = s[mask], y[mask], cov[np.ix_(mask, mask)]
    assert len(a) == 9
    # Retain j unless a lower bound for the mean difference i-j is positive.
    variance = v.diagonal()[:, None]+v.diagonal()[None, :]-2*v
    assert variance.min() >= 0
    lo = b[:, None]-b[None, :]-CUT*np.sqrt(variance)
    return a[b.argmax()], a[lo.max(axis=0) <= 0]


def projection(z):
    # Fixed chapter 28 dust proxy and a late-time approximation to BOSS fiducial geometry.
    inv_h = lambda x: 1/math.sqrt(A+C*(1+x)**3)
    inv_fid = lambda x: 1/math.sqrt(.69+.31*(1+x)**3)
    dm = math.sin(math.sqrt(W)*quad(inv_h, 0, z)[0])/math.sqrt(W)
    # c/100 times dimensionless fiducial integrals yields h_fid^-1 Mpc.
    perp = 2997.92458*quad(inv_fid, 0, z)[0]/dm
    para = 2997.92458*inv_fid(z)/inv_h(z)
    shell = (perp**2*para)**(1/3)
    return perp, para, shell, H_FID*RD_FID/shell


def main():
    print('Ross et al., DR12 monopole, bincent0. Separations in fiducial h^-1 Mpc.')
    print(f'Gaussian simultaneous diagnostic, {NTAIL} tails, multiplier {CUT:.6f}.')
    print('All amplitudes and errors below multiplied by 1000. No joint likelihood.')
    print('B=middle minus flank mean. L,R=middle minus respective flank. Q=fourth difference / 6.')
    for z, alpha, sig, s, y, cov in load():
        print(f'\nz_eff={z:.2f}')
        print('centre width    B      err   B/err   L/err   R/err   Q/err')
        for j, (centre, n) in enumerate(WINDOWS):
            bands, val, err = contrasts(s, y, cov, centre, n)
            print('%6.1f %5d %7.4f %7.4f %7.3f %7.3f %7.3f %7.3f'
                  % (centre, 5*n, 1000*val[0], 1000*err[0], *(val/err)))
            if j == 0:
                primary = bands, val, err
        bands, val, err = primary
        print('Primary left, middle, right means: ' + ' '.join(f'{t:.5f}' for t in 1000*bands[1:4]))
        print('Primary simultaneous lower bounds B,L,R,Q: ' +
              ' '.join(f'{t:.5f}' for t in 1000*(val-CUT*err)))
        peak, possible = maximum(s, y, cov)
        print(f'Highest bin in [80,125): {peak:.1f} ({peak/H_FID:.2f} fiducial Mpc)')
        print('Retained bin centres: ' + ' '.join(f'{b:.1f}' for b in possible))
        perp, para, shell, pred = projection(z)
        print(f'Assumed ruler, transverse {perp:.3f}, radial {para:.3f}, volume mean {shell:.3f}')
        print(f'Approx. alpha {pred:.5f}, Table 6 {alpha:.3f} +/- {sig:.3f}, '
              f'marginal residual {(pred-alpha)/sig:+.3f}')


if __name__ == '__main__':
    main()
