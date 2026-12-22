"""Reproduce Joint.md with Python and NumPy. No file inputs or network."""
from itertools import combinations
from math import pi, sinh, sqrt, cosh, exp
from statistics import NormalDist
import numpy as np

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")


def close(x, y, tol=2e-11):
    np.testing.assert_allclose(x, y, atol=tol, rtol=tol)


I = np.eye(2)
O = np.zeros((2, 2))
J = np.block([[O, I], [-I, O]])
g1, g2 = 2**(-0.25), 2**0.25
probe = np.array([1/g1, 0]), np.array([g1, 1/g2]), I
cR2 = 3/(4*pi) * (1141/3840)  # R^2 C for the flat pair


def wave_basis(u, weight, b, comm):
    fg = np.array([np.cos(u/2), np.sin(u/2)]) * b * np.sqrt(weight*u/(pi*pi*comm))
    gram = fg @ fg.T
    close(gram[0, 1], 1, 2e-10)
    L = np.linalg.cholesky(gram)
    basis = np.linalg.inv(L) @ fg
    close(basis @ basis.T, I)
    K = (basis*u) @ basis.T
    close(L @ K @ L.T, (fg*u) @ fg.T)
    return L[0], L[1], K


def grid(n, order):
    # Integrate over n segments of length pi with separate Gauss rules.
    z, w = np.polynomial.legendre.leggauss(order)
    u = (np.arange(n)[:, None] + (1+z)/2).ravel()*pi
    return u, np.tile(w, n)*pi/2


def ball(x):
    return 3*(np.sin(x)-x*np.cos(x))/x**3


def packets(n, order):
    u, weight = grid(n, order)
    return wave_basis(u, weight, ball(u)*np.sinc(u/(4*pi)), cR2)


def smooth_packets(n, order):
    # receiver.py uses smooth profiles, express each as a mixture of sharp ones.
    z, w = np.polynomial.legendre.leggauss(order)
    z = (1+z)/2
    a = np.exp(-abs(1/z-1/(1-z)))
    w = (w/2)*a/(1+a)**2*(1/z**2+1/(1-z)**2)
    close(w.sum(), 1, 1e-8)
    rho, t = 1-.1*z, .25-.05*z
    ell2 = (w@rho**5)/(5*(w@rho**3))
    u, weight = grid(n, 16)
    spatial = ball(np.outer(u, rho)) @ (rho**3*w)/(w@rho**3)
    temporal = np.sinc(np.outer(u, t)/pi) @ (t*w)/(w@t)
    b = spatial*temporal
    comm = (u*b**2*np.sin(u))@weight/(2*pi**2)
    return wave_basis(u, weight, b, comm), sqrt(ell2), comm


def adj(a):
    return np.trace(a)*I - a


def ground(model, lam):
    # Return excitation cost, mean variance, pure covariance and dual energy.
    F, G, K = model
    if np.isinf(lam):
        return 0., (F@F+G@G)/4, np.eye(4)/2, (F@F+G@G)/4
    A, B = np.outer(F, F)+lam*K, np.outer(G, G)+lam*K
    alpha = F @ adj(K) @ F + lam*np.linalg.det(K)
    beta = G @ adj(K) @ G + lam*np.linalg.det(K)
    d = sqrt(np.trace(A@B)+2*lam*sqrt(alpha*beta))
    Q = (B+sqrt(beta/alpha)*adj(A))/(2*d)
    P = (A+sqrt(alpha/beta)*adj(B))/(2*d)
    e = np.trace(K@(Q+P-I))/2
    v = (F@Q@F + G@P@G)/2
    dual = (d-lam*np.trace(K))/2
    close(Q@P, I/4)
    close(Q@A@Q, B/4)
    close(v+lam*e, dual)
    if model is probe:
        close(F@Q@F, G@P@G)
        close(v, (sqrt(2)*(1+e)-sqrt(max(0, e*(e+2))))/2, 1e-8)
    return e, v, np.block([[Q, O], [O, P]]), dual


def threshold(model):
    F, G, K = model
    return (F@K@F+G@K@G+2*sqrt((F@adj(K)@F)*(G@adj(K)@G))-2*np.trace(K))/4


print("Flat massless field, cutoff/pi  vacuum variance  saturation energy")
for cutoff, order in [(256, 16), (512, 20), (1024, 24), (2048, 24)]:
    field = packets(cutoff, order)
    print("%6d   %.12f   %.12f" % (cutoff, ground(field, np.inf)[1], threshold(field)))
F, G, K = field
close(threshold(field), 0.849804345, 1e-8)
close(ground(field, 0.)[0], threshold(field))
close(ground(probe, 0.)[0], sqrt(2)-1)
print("F, G and frequency matrix K")
for a in (F, G, *K):
    print("% .10f % .10f" % tuple(a))


def block(a, b):
    z = np.zeros((4, 4))
    return np.block([[a, z], [z, b]])


# Direct check of both time-ordered canonical transformations.
sym = block(J, J)
x = np.r_[F, -G, np.zeros(4)]/sqrt(2)
y = np.r_[F, G, np.zeros(4)]/sqrt(2)
q1, p2, p1, negq2 = np.eye(8)[4:]
q2 = -negq2
close(x@sym@y, 1)


def gate(z, p, g):
    a = sym @ (np.outer(z, p)+np.outer(p, z))
    close(a@a, np.zeros_like(a))
    return np.eye(8)+g*a


S = gate(y, p2, g2) @ gate(x, p1, g1)
close(S@sym@S.T, sym)
records = np.array([q1/g1, q2/g2])@S
close(records, np.array([x+q1/g1, y+q2/g2-g1*p1]))
close(records@sym@records.T, O)
hfield = np.block([[K, O], [O, K]])


def joint(lam):
    ef, vf, cf, lf = ground(field, lam)
    ep, vp, cp, lp = ground(probe, lam)
    cov = block(cf, cp)
    close(np.diag(records@cov@records.T), [vf+vp]*2)
    if np.isfinite(lam):
        close(lf+lp-lam*(ef+ep), vf+vp)
    delta = S@cov@S.T - cov
    df = np.trace(hfield@delta[:4, :4])/2
    dp = np.trace(delta[4:, 4:])/2
    return ef, ep, vf, vp, vf+vp, df, dp


cap = threshold(field)+threshold(probe)


def at_budget(energy):
    if energy <= 0:
        return joint(np.inf)
    if energy >= cap:
        return joint(0)
    lo, hi = 0., 1.
    while sum(joint(hi)[:2]) > energy:
        hi *= 2
    for _ in range(56):
        mid = (lo+hi)/2
        if sum(joint(mid)[:2]) > energy:
            lo = mid
        else:
            hi = mid
    sol = joint(hi)
    close(sum(sol[:2]), energy)
    return sol


print("Budget     field E   probe E   intrinsic   added     record   kick field   kick probe")
for energy in (0, .1, .25, .5, 1., cap):
    result = at_budget(energy)
    print(" ".join("%9.6f" % d for d in (energy, *result)))
close(result[4], 1)
close(result[5], 9*(F@K@F+G@K@G)/16)
close(result[6], 1/sqrt(2))

print("Smooth receiver signal, cutoff/pi   ell/R        C*R^2       vacuum var    signal E")
for cutoff, order in ((32, 64), (64, 96), (128, 128)):
    model, ell, comm = smooth_packets(cutoff, order)
    close(threshold(model), ground(model, 0.)[0])
    print("%29d   %.10f  %.10f  %.10f  %.10f" %
          (cutoff, ell, comm, ground(model, np.inf)[1], threshold(model)))
close(comm, .07557972831, 2e-10)
close(threshold(model), 1.04300172, 1e-8)

# Six radial entries (redshift, mean, variance) from Clock-Sky mean.txt and cov.txt.
data = [(0.510, 21.86294686, .183928040), (.706, 19.45534918, .111469198),
        (.934, 17.64149464, .0404183878), (1.321, 14.17602155, .0504233092),
        (1.484, 12.81699964, .268336193), (2.330, 8.631545674846294, .0102136194)]
k = NormalDist().inv_cdf(1-.05/12)
pairs = []
for (u, a, va), (v, b, vb) in combinations(data, 2):
    assert a > k*sqrt(va) and b > k*sqrt(vb)
    D = (b-k*sqrt(vb))**-2 - (a+k*sqrt(va))**-2
    assert D > 0
    load = (1+v)**6-(1+u)**6+3*((1+v)**2-(1+u)**2)
    pairs.append((load/D, u, v, D))
factor, u, v, D = max(pairs)
close([u, v], [1.321, 2.33])
nu = cR2/10 - 3/(40*pi)*1.5*(sinh(.01)/.01-1)
print("Radial pair %.3f %.3f   D_max %.11f   nu %.11f" % (u, v, D, nu))
scale_um = 1e6*sqrt(1.616255e-35*147*3.085677581491367e22)
print("Two complete frames   width (um)   radius (um)   tolerance at 1 mm (um)")
for name, mult in (("alternative", 1), ("joint", 2)):
    width = scale_um*(4*4*pi*nu*mult/3*factor)**.25
    print("%12s %19.7f %13.7f %15.7f" % (name, width, sqrt(5)*width, width**2/1000))
close(width, 112.66705, 1.e-7)
print("EPR check    r    record variance    field variance    total effective quanta")
for r in (0., .5, 1., 2.):
    V = exp(-2*r)
    n = 2*sinh(r)**2
    close((V+1/V)/2-1, n)
    close(cosh(2*r)-sinh(2*r), V)
    print("%14.2f %17.8f %17.8f %17.8f" % (r, V, cosh(2*r)/2, n))
print("All checks passed.")
