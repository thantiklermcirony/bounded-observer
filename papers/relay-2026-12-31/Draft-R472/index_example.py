"""R472 rational clock example. Python 3.11, NumPy, local walk.py.

For each orientation certify the inertia of H and H +/- I/5 exactly.
Floating eigensolvers only suggest a change of basis for this certificate.
The overlap calculations at the end are separate numerical checks.
"""
import numpy as np
from walk import GAMMA, CHI


N = 8
D = 4*N*N
DEN = 290                 # 2 * 29 * 5, including the gap shifts
SCALE = 10_000
I = np.eye(D, dtype=np.int64)


def multiply(a, b):
    """Gaussian integer matrices, represented by two signed integer arrays."""
    r, s = a
    x, y = b
    return r@x - s@y, r@y + s@x


def adj(a):
    return a[0].T, -a[1].T


def tensor(a, b):
    r, s = a
    x, y = b
    return (np.kron(r, x) - np.kron(s, y),
            np.kron(r, y) + np.kron(s, x))


def exact_kernel(reverse):
    """Return DEN*H and the diagonal of chi, without rational rounding."""
    i8 = np.eye(N, dtype=np.int64)
    zero = np.zeros_like(i8)
    x = np.roll(i8, 1, axis=0)
    zr = np.array([29, 20, 0, -20, -29, -20, 0, 20], np.int64)
    zi = np.array([0, 21, 29, 21, 0, -21, -29, -21], np.int64)
    assert np.all(zr*zr + zi*zi == 29**2)
    eye, X, Z = (i8, zero), (29*x, zero), (np.diag(zr), np.diag(zi))
    # The numerators below are 29*T_j. Reverse only the second clock.
    translations = (tensor(X, eye), tensor(Z, eye), tensor(eye, X),
                    tensor(eye, adj(Z) if reverse else Z))
    assert np.array_equal(CHI, np.diag([-1, 1, 1, -1]))
    chi = np.repeat(CHI.diagonal().real.astype(np.int64), N*N)
    i4 = np.eye(4, dtype=np.int64)
    real, imag = 3*DEN*I, np.zeros_like(I)
    for gamma, tr in zip(GAMMA, translations, strict=True):
        g, f = gamma.real.astype(np.int64), gamma.imag.astype(np.int64)
        assert np.array_equal(gamma, g + 1j*f)
        assert np.all((abs(g)+abs(f)).sum(axis=1) == 1)
        assert np.array_equal(g, g.T) and np.array_equal(f, -f.T)
        for sign, matrix in ((1, tr), (-1, adj(tr))):
            dr, di = tensor((i4+sign*g, sign*f), matrix)
            real -= 5*dr
            imag -= 5*di
    real *= chi[:, None]
    imag *= chi[:, None]
    assert np.array_equal(real, real.T) and np.array_equal(imag, -imag.T)
    return (real, imag), chi


def certify(kernel, proposed):
    """Check strict diagonal dominance of B* (DEN H + shift I) B.

    Scaling the off-diagonal entries continuously to zero preserves strict
    dominance and hence nonsingularity. This proves B invertible as well.
    Sylvester's law transfers the signed diagonal counts to the input.
    Equal counts for all three shifts exclude eigenvalues in [-1/5,1/5].
    """
    assert np.all(np.isfinite(proposed)) and np.max(abs(proposed)) <= 1.01
    basis = (np.rint(SCALE*proposed.real).astype(np.int64),
             np.rint(SCALE*proposed.imag).astype(np.int64))
    assert max(int(abs(a).max()) for a in basis) <= SCALE
    # Absolute row sum uses |Re|+|Im|. Each of eight Kronecker terms
    # contributes <= 5*2*41, since 20+21=41. Chi changes only row signs.
    # All construction operations are therefore small signed integers.
    # Each basis row or column costs <= 2*D*SCALE. Submultiplicativity
    # bounds even sums of absolute products in either congruence, including
    # all partial dot products, both shift terms and row reductions.
    cap = 3*DEN + 8*5*2*41 + DEN//5
    upper = cap*(2*D*SCALE)**2
    assert 2*upper < int(np.iinfo(np.int64).max)
    assert int((abs(kernel[0])+abs(kernel[1])).sum(axis=1).max()) <= cap-DEN//5
    core = multiply(adj(basis), multiply(kernel, basis))
    gram = multiply(adj(basis), basis)
    inertia = []
    for sign in (-1, 0, 1):
        factor = sign*(DEN//5)
        r, s = (core[j]+factor*gram[j] for j in (0, 1))
        assert r.dtype == s.dtype == np.int64
        assert np.array_equal(r, r.T) and np.array_equal(s, -s.T)
        diag = np.diag(r)
        off = (abs(r)+abs(s)).sum(axis=1)-abs(diag)
        # A conservative fixed slack, independent of choices of eigenbasis.
        assert np.all(abs(diag)-off > DEN*SCALE**2//100)
        inertia.append((int(sum(diag > 0)), int(sum(diag < 0))))
    assert inertia[0] == inertia[1] == inertia[2]
    positive, negative = inertia[1]
    assert positive+negative == D and (negative-positive) % 2 == 0
    return positive, negative, (negative-positive)//2


def numerical_overlap(H, chi, values, vectors, index):
    """The polar factor of chi*H is chi*sign(H). O is I plus that factor."""
    def near(a, b):
        assert np.max(abs(a-b)) < 2e-10

    C = np.diag(chi)
    signH = (vectors*np.sign(values)) @ vectors.conj().T
    polar = C@signH
    left, singular, right = np.linalg.svd(C@H)
    near(polar, left@right)
    near(polar.conj().T@polar, I)
    near(singular.min(), np.min(abs(values)))
    O = I+polar
    near(C@O + O@C, O@C@O)                # Ginsparg-Wilson identity
    near(O.conj().T, C@O@C)
    near(np.trace(C@(I-O/2)), index)
    near(-np.trace(signH)/2, index)
    _, s, vh = np.linalg.svd(O)
    null = vh.conj().T[:, s < 1e-9]
    near(np.trace(null.conj().T@C@null), index)
    return singular.min(), null.shape[1]


if __name__ == "__main__":
    print("8 x 8 clock space, four spin components, kernel dimension", D)
    print("exact integer congruences of H-I/5, H, H+I/5")
    print("all three have the same inertia in each row")
    print("fourth clock   positive   negative   index")
    numerical = []
    for reverse in (False, True):
        kernel, chi = exact_kernel(reverse)
        H = (kernel[0]+1j*kernel[1])/DEN
        values, vectors = np.linalg.eigh(H)
        pos, neg, index = certify(kernel, vectors)
        assert index == (1 if reverse else -1)
        label = "reversed" if reverse else "forward"
        print(f"{label:12s}{pos:10d}{neg:11d}{index:8d}")
        gap, dim = numerical_overlap(H, chi, values, vectors, index)
        numerical.append((label, gap, dim, index))
    print("certified |eigenvalue| > 1/5, strict dominance, signed int64 bounds passed")
    print("numerical polar, GW and chirality checks")
    for label, gap, dim, index in numerical:
        print(f"{label:10s} min |H| {gap:.10f}   dim ker O {dim}   trace chi(I-O/2) {index:+d}")
