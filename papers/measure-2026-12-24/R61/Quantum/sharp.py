"""Numerical checks of Context.md with NumPy. Use Python 3 with assertions."""
import os
os.environ["OPENBLAS_NUM_THREADS"] = "1"
import math
import numpy as np

if not __debug__:
    raise RuntimeError("Run with assertions enabled")

pi = math.pi


def bare_error(root, angle):
    # λ I - path is positive definite exactly above the largest eigenvalue.
    # Tridiagonal elimination tests this using positive pivots only.
    n = len(root)
    edges = np.sin(angle * root) / 2
    squares = (edges ** 2).tolist()
    lo, hi = 0.0, 1.0
    for _ in range(46):
        mid = (lo + hi) / 2
        pivot = mid
        for d in squares:
            pivot = mid - d / pivot
            if pivot <= 0:
                lo = mid
                break
        else:
            hi = mid
    if n <= 64:
        path = np.diag(edges, 1) + np.diag(edges, -1)
        assert abs(np.linalg.eigvalsh(path)[-1] - hi) < 5e-14
    error = (1 - (lo + hi) / 2) / 2
    assert error >= pi / (16*n + 4*pi) - 1e-13
    return error


def bare(n):
    root = np.sqrt(np.arange(1, n+1) / n)
    # Smaller angles are dominated. A quadratic grid resolves the narrow
    # peak by π/2. Refinement supplies a candidate, not a global certificate.
    angles = (pi/2) * (1 + np.linspace(0, 1, 25)**2)
    fixed = bare_error(root, pi/2)
    for _ in range(4):
        errors = [bare_error(root, angle) for angle in angles]
        j = int(np.argmin(errors))
        best, angle = errors[j], angles[j]
        angles = np.linspace(angles[max(j-1, 0)], angles[min(j+1, len(angles)-1)], 9)
    assert best <= fixed + 1e-13
    r = n - math.floor(n**0.75)
    trial_angle = pi/2 * math.sqrt(n/r)
    x = np.exp(-pi/8 * (np.arange(n+1)-r)**2 / n)
    x /= np.linalg.norm(x)
    trial = (1 - (x[:-1]*x[1:]) @ np.sin(trial_angle * root)) / 2
    # Compare the trial to the best pump at exactly the same angle.
    assert bare_error(root, trial_angle) <= trial + 1e-13
    print(f"{n:5d}  {angle:.6f}    {n*pi/(16*n+4*pi):.7f}    "
          f"{n*best:.7f}    {n*fixed:.7f}    {n*trial:.7f}")


def direct_isometry(x, k, success, fidelity):
    # Explicit sign-sector isometries on all 2^k signs for small examples.
    m = 2**k
    weight = np.array([i.bit_count() for i in range(m)])
    chars = np.array([[(-1)**((i & j).bit_count()) for i in range(m)] for j in range(m)])
    prob, overlap = np.zeros(m), np.zeros(m)
    for t in range(len(x)+k):
        keep = (0 <= t-weight) & (t-weight < len(x))
        signs = chars[:, keep]
        incoming = signs * x[t-weight[keep]] / math.sqrt(m)
        norms = np.linalg.norm(incoming, axis=1)
        # Flatten the label and physical-state axes into the output space.
        V = (np.einsum("sb,sc->sbc", incoming / norms[:, None], signs)
             / math.sqrt(m)).reshape(-1, keep.sum())
        assert np.linalg.norm(V.T @ V - np.eye(keep.sum())) < 1e-11
        output = (incoming @ V.T).reshape(m, m, -1)
        correct = output[np.arange(m), np.arange(m)]
        prob += np.sum(correct**2, axis=1)
        overlap += np.sum(correct*incoming, axis=1)
    assert max(abs(prob - success)) < 1e-11
    assert max(abs(overlap**2 - fidelity)) < 1e-11


def collective(n, k):
    # Direct binomial matrix and separate convolution calculation.
    b = np.array([math.comb(k, j)/2**k for j in range(k+1)])
    row = np.array([math.comb(2*k, k+j)/4**k for j in range(n+1)])
    i = np.arange(n+1)
    K = row[abs(i[:, None] - i[None, :])]
    vals, vecs = np.linalg.eigh(K)
    x = abs(vecs[:, -1])
    r, q = np.convolve(b, x), np.convolve(b, x**2)
    prob, fidelity = r @ r, (np.sqrt(q) @ r)**2
    assert abs(prob - vals[-1]) < 1e-11
    assert np.linalg.norm(K @ x - prob*x) < 1e-11
    assert prob**2 - 1e-11 <= fidelity <= prob + 1e-11
    assert prob <= min(1, (n+1)*row[0]) + 1e-11
    flat = math.cos(pi/(2*(n+2)))**2
    assert prob >= 1 - k*(1-flat) - 1e-11
    if k == 1:
        assert abs(prob - flat) < 1e-11
    if k <= 4:
        direct_isometry(x, k, prob, fidelity)
    ratio = (1-prob) * 4*n*n / (pi*pi*k)
    print(f"{n:4d} {k:4d}     {prob:.9f}   {fidelity:.9f}   {flat**(2*k):.9f}   {ratio:.6f}")


print("One exchange, specified mixer. Columns after A are errors times N.")
print("Finite angular search, not a certificate of the optimal angle.")
print(f"Analytic optimized limit pi/16 = {pi/16:.9f}")
print("    N  chosen A    lower bound   grid best    fixed pi/2   Gaussian trial")
for n in (16, 64, 256, 1024, 4096, 8192):
    bare(n)
print("Collective optimum and coherent return at the success-maximizing pump.")
print("Last column (1-P)*4N^2/(pi^2 k) tends to one for k=o(N^2).")
print("   N    k     P(all right)  joint return  seq. lower    ratio")
for n, k in [(1, 1), (2, 3), (6, 4), (13, 12), (64, 100), (128, 100),
             (256, 100), (512, 100)]:
    collective(n, k)
print("Checks passed, including direct isometries for k=1,3,4.")
