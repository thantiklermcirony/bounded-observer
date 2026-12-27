"""R271. Rebuild the 'catch' circuit of the local collaborator's
'Someone falls in' (27 December 2026), section 2. Only the three specified
seeds and that selection order are used. Add the two extremal reset tests.
"""

import os
from math import sqrt

if __name__ == "__main__":
    for name in ("OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "OMP_NUM_THREADS",
                 "VECLIB_MAXIMUM_THREADS", "BLIS_NUM_THREADS"):
        os.environ[name] = "1"

import numpy as np


BODY, EARLY, SEEDS = 14, 4, (1, 2, 3)
N = BODY+2
TOL = 2e-11


def circuit(seed):
    """Return amplitudes with reference first, then late light, then early."""
    gen = np.random.Generator(np.random.PCG64(seed))
    axes = list(range(N))
    live = list(range(BODY))
    emitted = []
    state = np.zeros(1 << N, complex)
    # The two low bits are the late input and its isolated reference.
    state[0] = state[3] = 1/sqrt(2)

    def mix(rounds):
        nonlocal state, axes
        if len(live) < 2:
            return
        for _ in range(rounds*len(live)):
            i, j = gen.choice(live, size=2, replace=False).tolist()
            z = gen.standard_normal((4, 4)) + 1j*gen.standard_normal((4, 4))
            q, r = np.linalg.qr(z)
            diag = r.diagonal()
            gate = q * (diag/np.abs(diag))
            # Keep the new wire order, instead of undoing each permutation.
            order = [i, j] + [bit for bit in axes if bit != i and bit != j]
            perm = [axes.index(bit) for bit in order]
            pairs = state.reshape((2,)*N).transpose(perm).reshape(4, -1)
            state = gate @ pairs
            axes = order

    mix(8)
    for count in range(BODY+1):
        if count == EARLY:
            live.append(BODY)
            mix(6)
        emitted.append(live.pop(gen.integers(len(live))))
        mix(4)
    assert not live and sorted(emitted) == list(range(BODY+1))
    order = [N-1] + emitted[EARLY:] + emitted[:EARLY]
    return state.reshape((2,)*N).transpose([axes.index(bit) for bit in order])


def check_orientation(state, k=2):
    """V[j,r,i] maps input i into selected output j and remainder r."""
    m = 1 << k
    d = 2*m
    amplitudes = state.reshape(d, -1)
    v = sqrt(2)*amplitudes.reshape(2, m, -1).transpose(1, 2, 0)
    flat = v.reshape(-1, 2)
    assert np.max(abs(flat.conj().T @ flat-np.eye(2))) < TOL
    # Unnormalized Choi matrix from the channel applied to each matrix unit.
    choi = np.block([[v[:, :, i] @ v[:, :, j].conj().T
                      for j in range(2)] for i in range(2)])
    gram = d*(amplitudes @ amplitudes.conj().T)
    assert np.max(abs(gram-m*choi)) < TOL
    # Raw reshuffle has a transpose. Conjugating the entries gives G itself.
    raw = sqrt(m)*v.transpose(1, 2, 0).reshape(-1, d)
    assert np.max(abs(raw.conj().T @ raw-gram.T)) < TOL
    assert np.max(abs(raw.T @ raw.conj()-gram)) < TOL
    assert np.max(abs(gram-gram.T)) > 1e-6


def scores(a, b):
    """TV over a normalized two-branch reset and a postselected one."""
    if b-a < TOL:
        assert abs(a-1) < TOL and abs(b-1) < TOL
        return 0.0, 0.0
    assert 0 <= a <= 1 <= b
    total = (1-a)*(b-1)/(b-a)
    conditional = (sqrt(b)-sqrt(a))/(sqrt(b)+sqrt(a))
    # Reference probability p on the b endpoint. Preserve total weight one.
    p = (1-a)/(b-a)
    assert abs((1-p)*a+p*b-1) < TOL
    assert abs(p*b-p-total) < TOL
    # When a=0 the optimal conditional bias is a supremum as p goes to zero.
    p = sqrt(a)/(sqrt(a)+sqrt(b)) if a else 1e-9
    q = p*b/((1-p)*a+p*b)
    assert abs(q-p-conditional) < (TOL if a else 2e-9)
    return total, conditional


def sweep(seed):
    state = circuit(seed)
    check_orientation(state)
    rows = []
    for k in range(N):
        d = 1 << (1+k)
        mat = state.reshape(d, -1)
        rest = mat.shape[1]
        # At most 256 nonzero eigenvalues. Never allocate a full large G.
        w = np.linalg.svd(mat, compute_uv=False)**2
        assert abs(w.sum()-1) < TOL
        assert len(w) == min(d, rest) and w[-1] > 1e-14
        missing = d-len(w)
        floor = max(0, 1-rest/d)
        distance = (np.abs(w-1/d).sum()+missing/d)/2
        assert abs(distance-np.maximum(w-1/d, 0).sum()) < TOL
        if k >= 8:
            # All nonzero weights exceed 1/d here, so the rank bound is tight.
            assert w[-1] >= 1/d and abs(distance-floor) < TOL
            distance = floor
        a = 0.0 if missing else float(d*w[-1])
        b = float(d*w[0])
        total, conditional = scores(a, b)
        assert floor <= distance+TOL and distance <= total+TOL
        assert total <= conditional+TOL and conditional <= 1+TOL
        rows.append((floor, distance, a, b, total, conditional))
    return rows


def main():
    tables = np.asarray([sweep(seed) for seed in SEEDS])
    means = tables.mean(axis=0)
    # The archived 'catch' output used three decimal places, including ties.
    reported = [0, .006, .012, .026, .053, .106, .212, .416, .750, .937,
                .984, .996, .999, 1, 1, 1]
    assert np.max(abs(means[:, 1]-reported)) <= 0.0005+TOL
    assert np.flatnonzero(means[:, 1] > 0.5)[0] == 8
    print("14 body qubits, 4 early emissions, then a reference-paired input.")
    print("Select late outputs before early ones. Means over seeds 1, 2, 3.")
    print("Each score is computed before averaging. Conditional is a supremum.")
    print(" k  rank floor   unital D       min G          max G    reset TV   conditional")
    for k, (floor, distance, a, b, total, conditional) in enumerate(means):
        print(f"{k:2d}  {floor:10.7f}  {distance:9.7f}  {a:10.7f}  "
              f"{b:13.7f}  {total:10.7f}  {conditional:12.7f}")
    weight = np.sqrt(tables[:, 7, 2]*tables[:, 7, 3]).mean()
    print(f"At k=7 the mean conditional optimizer normalization sqrt(a*b) is {weight:.8f}.")
    print("All 16 reported D values reproduced to the stated 3-decimal precision.")
    print("Rank, normalization, endpoint weights and k=2 Choi orientation checks passed.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    main()
