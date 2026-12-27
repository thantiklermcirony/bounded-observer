"""R308. Entropy and Bell limits for a retained finite register.
All circuits explicitly use an older purifying register. No sampling.
"""
import os
for key in ("OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "OMP_NUM_THREADS"):
    os.environ[key] = "1"

from math import comb, exp, log2, prod, sqrt
import numpy as np


def entropy(rho):
    vals = np.linalg.eigvalsh(rho)
    assert vals[0] > -1e-10 and abs(vals.sum()-1) < 1e-10
    vals = vals[vals > 1e-13]
    return float(-vals@np.log2(vals))


def dicke(groups):
    """Isometry into physical qubits. Label 0 is all empty."""
    n = sum(groups)
    D = prod(g+1 for g in groups)
    T = np.zeros((1 << n, D))
    for x in range(1 << n):
        index, radix, count, bits = 0, 1, 1, x
        for g in groups:
            j = (bits & ((1 << g)-1)).bit_count()
            index += j*radix
            radix *= g+1
            count *= comb(g, j)
            bits >>= g
        T[x, index] = 1/sqrt(count)
    assert np.linalg.norm(T.T@T-np.eye(D)) < 1e-10
    return T


def controls(d, s, kind):
    if kind == "Pauli":
        mats = np.zeros((s, d, d), complex)
        for j in range(s):
            for b in range(d):
                sign = (-1)**((j//d & b).bit_count())
                mats[j, (j % d)^b, b] = sign
        return mats
    assert kind == "phase"
    H = np.array([[(-1)**((a & b).bit_count()) for b in range(d)]
                  for a in range(d)])/sqrt(d)
    labels = np.arange(s)[:, None]*np.arange(d)
    before = np.exp(2j*np.pi*labels/d**2)
    after = np.exp(2j*np.pi*labels/d)
    return after[:, :, None]*H*before[:, None, :]


def trial(m, groups, gates, kind, fixed_one=False):
    d = 1 << m
    T = dicke(groups)
    if fixed_one:
        assert len(groups) == 1
        T = T[:, 1:2]
    s = min(d*d, T.shape[1], 1 << gates)
    T = T[:, :s]
    U = controls(d, s, kind)
    assert np.linalg.norm(U.conj().transpose(0, 2, 1)@U-np.eye(d)) < 1e-10
    F = U.reshape(s, -1)
    assert np.linalg.norm(F@F.conj().T/d-np.eye(s)) < 1e-10

    # Open labels are the outgoing string A, the physical room B and old light L.
    psi = np.einsum("xj,jal->axl", T, U)/sqrt(d*s)
    out = psi.reshape(d, -1)
    assert np.linalg.norm(out@out.conj().T-np.eye(d)/d) < 1e-10

    # Calculate each contribution using spectra on the two sides of a pure cut.
    def remaining(k):
        R = psi.reshape(1 << k, -1, d).transpose(0, 2, 1).reshape((1 << k)*d, -1)
        return entropy(R@R.conj().T)
    ledger = 0.
    prev = remaining(0)
    for i in range(m):
        nxt = remaining(i+1)
        mi = 1+nxt-prev
        assert -1e-9 < mi < 2+1e-9
        ledger += mi
        prev = nxt
    assert abs(ledger-log2(s)) < 1e-9
    if s == 1:
        ledger = 0.0

    # Explicit decoder from B to copy A' and discarded register E.
    decoder = F.conj().T@T.T/sqrt(d)
    assert np.linalg.norm(decoder.conj().T@decoder-T@T.T) < 1e-10
    recovered = np.einsum("axl,yex->ayel", psi, decoder.reshape(d, d, -1))
    bell = np.trace(recovered, axis1=0, axis2=1)/sqrt(d)
    score = float(np.vdot(bell, bell).real)
    assert abs(score-s/d**2) < 1e-10

    # Expected swap sign on old light and outgoing string only.
    ext = psi.transpose(0, 2, 1).reshape(d*d, -1)
    rho = ext@ext.conj().T
    purity = float(np.vdot(rho, rho).real)
    assert abs(purity-1/s) < 1e-10
    cap = str(gates) if kind == "Pauli" else "-"
    print("fixed_one" if fixed_one else kind, "+".join(map(str, groups)), cap, s,
          f"{ledger:.8f} {score:.8f} {purity:.8f}")


def local(steps):
    # Fresh full-purity cell at one end of a chain. Each nearest-neighbor
    # layer swaps the cell one site closer to the sole outgoing port.
    n = 6
    d = 1 << (n-1)
    u = np.arange(d) << 1
    for j in range(steps):
        mask = 3 << j
        u = (u & ~mask) | (((u >> j) & 1) << (j+1)) | (((u >> (j+1)) & 1) << j)
    # Start of the old body is diagonal I/d. Convert final gap between
    # the empty cell and port into a classical correlation by CNOT.
    u ^= ((u >> (n-1)) & 1) << (n-2)
    left = np.bincount(u >> (n-1), minlength=2)/d
    right = np.bincount(u % d, minlength=d)/d
    gain = entropy(np.diag(left))+entropy(np.diag(right))-log2(d)
    expected = 1 if steps == n-2 else 0
    assert abs(gain-expected) < 1e-10
    return expected


def main():
    print("control groups binary_cap s ledger joint_Bell exterior_swap")
    for groups in ((6,), (3, 3), (2, 2, 2), (1,)*6):
        trial(3, groups, 6, "Pauli")
        trial(3, groups, 6, "phase")
    for gates in (0, 1, 2, 3, 4, 5):
        trial(3, (1,)*6, gates, "Pauli")
    trial(1, (6,), 2, "Pauli")
    trial(2, (6,), 4, "Pauli")
    trial(3, (6,), 6, "Pauli", fixed_one=True)
    print("Local model, total layers 1..5, first-packet mutual information",
          *(local(k) for k in range(5)))
    threshold = (1/7+1/64)/2
    tail = exp(-4096*((1/7-1/64)/2)**2/2)
    assert tail < .00026
    print(f"4096 exterior swap tests, threshold {threshold:.9f}, error <= {tail:.9f}")
    N = 400_000_000_000
    print(f"Nominal {N} fresh qubits, one group, cap {log2(N+1):.9f} bits")


if __name__ == "__main__":
    main()
