"""R316. Two fixed-link Maxwell readers, built from the real-space curl.

The small cubes use dense physical oscillators. A separately evaluated
momentum sum permits the comparison to continue to larger cubes.
"""
import os
for key in ("OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "OMP_NUM_THREADS",
            "BLIS_NUM_THREADS", "VECLIB_MAXIMUM_THREADS"):
    os.environ[key] = "1"
from math import pi
import numpy as np

if not __debug__:
    raise RuntimeError("Enable assertions for the numerical comparisons")


def check(x, y, tol=2e-11):
    assert np.max(np.abs(np.asarray(x)-np.asarray(y))) < tol


def lattice(L):
    """Real forward differences, then the entire link-to-face curl."""
    V = L**3
    cells = np.arange(V).reshape((L, L, L))
    I = np.eye(V)
    dx, dy, dz = [I[np.roll(cells, -1, axis=j).ravel()]-I for j in range(3)]
    O = np.zeros_like(I)
    curl = np.block([[O, -dz, dy], [dz, O, -dx], [-dy, dx, O]])
    left, s, right_t = np.linalg.svd(curl)
    n = 2*(V-1)
    assert s[n-1] > 1e-6 and s[n] < 1e-10
    U, W, omega = left[:, :n], right_t[:n].T, s[:n]
    check(curl@W, U*omega)
    fixed = np.kron(np.eye(3), np.ones((V, 1)))/np.sqrt(V)
    check(U.T@fixed, 0.)
    check(W.T@fixed, 0.)
    return U, W, omega, fixed


def layer_data(L):
    f = np.sqrt(2.)*np.cos(2*pi*np.arange(L)/L)
    check(f.mean(), 0.)
    check((f*f).mean(), 1.)
    return f, np.roll(f, -1)


def stack(L, a, b, c):
    return np.repeat(np.concatenate((a, b, c)), L*L)


def restrict(basis, weights):
    return basis.T@(weights[:, None]*basis)


def static_exact(basis, fixed, weights):
    """Minimize in the full zero-flux space for each imposed mean."""
    cross = basis.T@(weights[:, None]*fixed)
    return restrict(fixed, weights) - cross.T@np.linalg.solve(restrict(basis, weights), cross)


def static_second(basis, fixed, linear, quadratic):
    cross = basis.T@(linear[:, None]*fixed)
    return restrict(fixed, quadratic) - cross.T@cross


def physical_coefficients(L, cube, mix):
    """Compute vacuum and static coefficients by separate perturbations."""
    U, W, w, fixed = cube
    f, g = layer_data(L)
    avg = (f+g)/2
    zero = np.zeros_like(f)
    e1 = stack(L, avg, f, f)
    b1 = stack(L, f, avg, avg)
    curvature = -mix*(f-g)**2/4
    b2 = stack(L, zero, curvature, curvature)
    E = static_second(W, fixed, e1, 0.*e1)
    B = static_second(U, fixed, b1, b2)
    a = mix + (1-mix)*np.cos(pi/L)**2
    check(E, np.diag([0., -1., -1.]))
    check(B, np.diag([0., -a, -a]))

    # Expand the principal square root of the kinetic times stiffness
    # matrix. The first root correction need not be symmetric.
    t1 = restrict(W, e1)
    k1 = w[:, None]*restrict(U, b1)*w
    k2diag = (w*w)*((U*U).T@b2)
    s1 = (t1*(w*w)+k1)/(w[:, None]+w)
    s2diag = (k2diag+(t1*k1.T).sum(axis=1)-(s1*s1.T).sum(axis=1))/(2*w)
    check(s1.trace()/L**3, 0.)
    return s2diag.sum()/(2*L**3), np.trace(E)+np.trace(B)+4


def physical_at(L, cube, mix, P):
    """Fresh diagonalization at a nonzero source and exact flux tests."""
    U, W, w, fixed = cube
    f, g = layer_data(L)
    N, Nnext = 1+P*f, 1+P*g
    assert min(N) > 0
    avg = (N+Nnext)/2
    face = mix*2/(1/N+1/Nnext)+(1-mix)*avg
    we = stack(L, avg, N, N)
    wb = stack(L, N, face, face)
    E, B = static_exact(W, fixed, we), static_exact(U, fixed, wb)
    inv = 1/np.mean(1/N)
    inv_face = inv if mix == 1 else 1/np.mean(1/face)
    check(E, np.diag([1., inv, inv]))
    check(B, np.diag([1., inv_face, inv_face]))
    chol = np.linalg.cholesky(restrict(W, we))
    K = w[:, None]*restrict(U, wb)*w
    sq = np.linalg.eigvalsh(chol.T@K@chol)
    assert sq.min() > 0
    return np.sqrt(sq).sum()/(2*L**3)


def pair_sum(L):
    """R312 axial sum in the two transverse polarizations.

    Evaluate all ordered pairs, preserving the signed lift across the cut.
    """
    d = 2*np.sin(pi*np.arange(L)/L)
    r = (d[:, None]**2+d**2).ravel()
    C = np.cos(pi/L)
    e, pair = 0., 0.
    for i in range(L):
        v, v1 = d[i], 2*np.sin(pi*(i-1)/L)
        u = np.sqrt(r+v*v)
        w = np.sqrt(r+v1*v1)
        e += u.sum()
        uw = u*w
        keep = uw > 0
        # The sum excludes all pairs with a zero-frequency oscillator.
        a = uw-r-C*v*v1
        b = C*(uw-r)-v*v1
        pair += ((a*a+b*b)[keep]/(uw*(u+w))[keep]).sum()
    return e/L**3, pair/(8*L**3)


def targets(L):
    e, pair = pair_sum(L)
    h = np.sin(pi/L)**2
    assert pair > 0
    return e, (-pair, 2*h), (-pair-e*h/3, 0.)


def small(L):
    cube = lattice(L)
    flat = cube[2].sum()/(2*L**3)
    e, A, H = targets(L)
    check(flat, e)
    for label, mix in (("A", 0.), ("M", .75), ("H", 1.)):
        theory = (1-mix)*np.array(A) + mix*np.array(H)
        coeff, excess = physical_coefficients(L, cube, mix)
        check([coeff, excess], theory)
        def even(h):
            p = physical_at(L, cube, mix, h)
            m = physical_at(L, cube, mix, -h)
            return ((p-flat)+(m-flat))/(2*h*h)
        estimate = (4*even(1/128)-even(1/64))/3
        check(coeff, estimate, 8e-8)
        # Also test exact static reduction well away from the flat source.
        physical_at(L, cube, mix, .29)
        print(f"{L:2} {label} {flat:.8f} {coeff:.8f} "
              f"{estimate:.6f} {abs(excess):.8f}")


def scale(L):
    e, A, H = targets(L)
    k2 = (2*pi/L)**2
    total_A = (A[1]-6*A[0]/e)/k2
    total_H = (H[1]-6*H[0]/e)/k2
    check(total_A, total_H)
    print(f"{L:3} {e:.8f} {A[1]/k2:.8f} {-A[0]/k2:.8f} "
          f"{-H[0]/k2:.8f} {total_A:.8f}")


if __name__ == "__main__":
    print("Dense physical oscillators and constrained flux minimizations")
    print("A arithmetic, M one quarter arithmetic plus three quarters harmonic, H harmonic faces")
    print(" L rule flat vacuum  P^2 vacuum  direct fit  |flux excess|")
    for length in (3, 4, 5, 6):
        small(length)
    print("First axial mode, exact sums up to rounding. H flux excess is zero.")
    print("  L e_L        delta_A/k^2 -E_A/k^2   -E_H/k^2   (delta-6E/e_L)/k^2")
    for length in (8, 16, 32, 64, 128, 256):
        scale(length)
    print("All comparisons passed.")
