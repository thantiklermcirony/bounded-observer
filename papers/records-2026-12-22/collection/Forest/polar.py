"""Offline check of the full flux correlation by spherical Fourier integration.

We integrate over true k and both hemispheres. The azimuthal integral gives
2 pi J_0, the equal hemispheres give 2, and the inverse Fourier measure is
(2 pi)^(-3) k^2 dk dmu. P(k) = 2 pi^2 Delta^2(k) / k^3. The AP factors act on
the separations and bin widths only, since k is already in model coordinates.
This checks the stated flux ansatz, not its physical accuracy.
"""
from types import SimpleNamespace
import numpy as np
from scipy.interpolate import make_interp_spline
from scipy.special import roots_legendre, j0
from project import Projection, ap
from transfer import A, C, R, RD, W, AS, NS, root

# Last three rows are zero-based cells 1114, 2921 and 7744 of the pinned
# dmat_lya_x_lya.fits ATTRI extension. No observed flux values are used.
coords = np.array([
    [22., 28., 2.34], [58., 42., 2.34], [155., 89., 2.34],
    [22.99818118090082, 29.01063308233413, 2.34937096628334],
    [59.000082638131026, 43.007410641390244, 2.3506031347610925],
    [155.00032305036763, 89.00444735383134, 2.38330064592606],
])
c100 = 2997.92458
h = c100 * np.sqrt(A+C+R) / RD

def distances(z=2.34):
    """Ratios of radial and transverse intervals in respective Mpc/h units."""
    u, w = roots_legendre(48)
    a = 1/(1+z)
    def lengths(m, r, curvature):
        # Integrate in scale factor. Curvature here affects the transverse
        # distance and cancels out of the model expansion rate.
        def f(t):
            return 1/np.sqrt(r + m*t + (1-m-r)*t**4)
        radial = c100*a*a*f(a)
        chi = c100*(1-a)/2 * (w @ f(a + (1-a)*(1+u)/2))
        transverse = np.sin(chi*curvature)/curvature if curvature else chi
        return np.array([radial, transverse])
    model = lengths(C/(A+C+R), R/(A+C+R), np.sqrt(W)/(RD*h))
    return model / lengths(.315, .00007963, 0.)

def polar(order, angles):
    ar, at = distances()
    tab = np.loadtxt(root/'transfer.txt')
    knots = np.r_[0., tab[:, 0]]
    transfer = make_interp_spline(knots, np.vstack([np.zeros(3), tab[:, 1::4]]))
    x, wx = roots_legendre(order)
    half = np.diff(knots)[:, None]/2
    b = (knots[:-1, None] + half*(1+x)).ravel()
    k = b/(RD*h)
    dk = (half*wx).ravel()/(RD*h)
    # Work in (Mpc/h)^3 before including the inverse Fourier measure.
    primordial = AS*(k*h/.05)**(NS-1)
    power = (2*np.pi**2 * primordial / k**3)[:, None] * transfer(b)**2
    t = np.clip((100-b)/30, 0., 1.)
    taper = 10*t**3 - 15*t**4 + 6*t**5
    radial = 2 * 2*np.pi/(2*np.pi)**3 * k**2 * dk * taper * np.exp(-2*k**2)
    mu, w = roots_legendre(angles)
    mu = (mu+1)/2
    w = w/2
    # Integrate positive mu only. The mirrored half was included above.
    par = k[:, None]*mu
    perp = k[:, None]*np.sqrt(1-mu**2)
    flux = -.1078*(1+1.743*mu**2) - .0563*(1+.625*mu**2)*np.exp(-6.51*par)
    p, q = 2*ar*par, 2*at*perp
    kernel = w * flux**2 * (np.sin(p)/p) * (np.sin(q)/q)
    rows = []
    for rp, rt, z in coords:
        angular = np.sum(kernel*np.cos(ar*rp*par)*j0(at*rt*perp), axis=1)
        rows.append(((1+z)/3.34)**3.8 * ((radial*angular) @ power))
    return np.array(rows)

def main():
    data = SimpleNamespace(p=coords[:, 0], t=coords[:, 1], z=coords[:, 2], D=np.eye(len(coords)))
    assert np.allclose(distances(), ap(), rtol=0., atol=2.e-13)
    ref = polar(8, 192)
    coarse = polar(5, 128)
    other = [Projection(data, n=n, dr=512/n).apply()['full'] for n in (512, 1024)]
    print('Radial and transverse distance ratios %.10f %.10f' % tuple(distances()))
    print('rp rt z spherical_Early spherical_Cos4 spherical_Cos6 polar_repeat max_abs_error_512 max_abs_error_1024')
    for i, row in enumerate(coords):
        print('%.6f %.6f %.6f'%tuple(row), ' '.join('%.10e'%v for v in ref[i]),
              '<1e-13' if np.max(abs(coarse[i]-ref[i]))<1.e-13 else 'FAIL',
              ' '.join('%.4e'%np.max(abs(a[i]-ref[i])) for a in other))
    assert np.max(abs(coarse-ref)) < 1.e-13
    for result, limit in zip(other, (4.e-9, 4.e-10)):
        assert np.all(np.sign(result) == np.sign(ref))
        assert np.max(abs(result-ref)) < limit

if __name__ == '__main__':
    main()
