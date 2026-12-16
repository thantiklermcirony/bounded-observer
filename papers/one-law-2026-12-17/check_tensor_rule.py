"""Checks for Step 5 (Full Multipartite Composite Tensor Rule).
Run: python check_tensor_rule.py (needs numpy only).
"""
import itertools
import numpy as np

rng = np.random.default_rng(2026)


def report(name, ok, detail):
    print(f"{'PASS' if ok else 'FAIL'}  {name}: {detail}")
    assert ok, name


def rand_unitary(n):
    z = rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n))
    q, r = np.linalg.qr(z)
    d = np.diag(r)
    return q * (d / np.abs(d))


def rand_psd(n):
    z = rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n))
    m = z @ z.conj().T
    return m / np.trace(m).real


def kron_all(mats):
    out = mats[0]
    for m in mats[1:]:
        out = np.kron(out, m)
    return out


def proj_factor(X_tens, dims, j, traceless):
    k = len(dims)
    nj = dims[j]
    tr_j = np.trace(X_tens, axis1=j, axis2=k + j) / nj
    iso = np.tensordot(tr_j, np.eye(nj, dtype=complex), axes=0)
    perm = (list(range(0, j)) + [2 * k - 2] + list(range(j, k - 1))
            + list(range(k - 1, k - 1 + j)) + [2 * k - 1] + list(range(k - 1 + j, 2 * k - 2)))
    q0 = np.transpose(iso, perm)
    return (X_tens - q0) if traceless else q0


def proj_VS(X, dims, S):
    N = int(np.prod(dims))
    T = X.reshape(dims + dims)
    for j in range(len(dims)):
        T = proj_factor(T, dims, j, j in S)
    return T.reshape(N, N)


def partial_transpose(X, dims, factors):
    N = int(np.prod(dims))
    T = X.reshape(dims + dims)
    for j in factors:
        T = np.swapaxes(T, j, len(dims) + j)
    return T.reshape(N, N)


def apply_psi(X, dims, coeffs):
    out = np.zeros_like(X, dtype=complex)
    for S, c in coeffs.items():
        out += c * proj_VS(X, dims, S)
    return out


# 1. Orthogonality, completeness, and SU(n_1)x...xSU(n_k) invariance of the 2^k subspaces V_S.
max_orth_err = 0.0
max_sum_err = 0.0
max_inv_err = 0.0
for dims in [(2, 3), (2, 2, 2), (2, 2, 3)]:
    N = int(np.prod(dims))
    z = rng.normal(size=(N, N)) + 1j * rng.normal(size=(N, N))
    X = (z + z.conj().T) / 2
    U = kron_all([rand_unitary(n) for n in dims])
    subsets = [frozenset(s) for r in range(len(dims) + 1)
               for s in itertools.combinations(range(len(dims)), r)]
    parts = {S: proj_VS(X, dims, S) for S in subsets}
    max_sum_err = max(max_sum_err, np.linalg.norm(sum(parts.values()) - X))
    for S1, S2 in itertools.combinations(subsets, 2):
        max_orth_err = max(max_orth_err, abs(np.trace(parts[S1] @ parts[S2])))
    for S in subsets:
        lhs = U @ parts[S] @ U.conj().T
        rhs = proj_VS(U @ X @ U.conj().T, dims, S)
        max_inv_err = max(max_inv_err, np.linalg.norm(lhs - rhs))

report("2^k Schur subspaces orthogonal, complete & local-unitary invariant",
       max(max_orth_err, max_sum_err, max_inv_err) < 1e-11,
       f"orth {max_orth_err:.1e}, sum {max_sum_err:.1e}, inv {max_inv_err:.1e}")


# 2. Exact induction check: any c_M != 1 (|M| >= 2) violates Psi(sigma_M) >= 0 for BOTH signs of delta.
worst_pass = -np.inf
for dims in [(2, 3), (3, 3), (2, 2, 2), (2, 2, 3)]:
    k = len(dims)
    subsets = [frozenset(s) for r in range(k + 1)
               for s in itertools.combinations(range(k), r)]
    for r in range(2, k + 1):
        for M_tup in itertools.combinations(range(k), r):
            M = frozenset(M_tup)
            factors = []
            for j, nj in enumerate(dims):
                if j in M:
                    p = np.zeros((nj, nj), dtype=complex)
                    p[0, 0] = 1.0
                    factors.append(p)
                else:
                    factors.append(np.eye(nj, dtype=complex) / nj)
            sigma_M = kron_all(factors)
            for delta in (+0.05, -0.05):
                coeffs = {S: (1.0 + delta if S == M else 1.0) for S in subsets}
                min_eig = float(np.linalg.eigvalsh(apply_psi(sigma_M, dims, coeffs)).min())
                worst_pass = max(worst_pass, min_eig)

report("induction kills every c_M != 1 (|M|>=2) on sigma_M",
       worst_pass < -1e-4,
       f"largest min-eigenvalue under |delta|=0.05 is {worst_pass:.5f} (< 0)")


# 3. Qubit sign-flip equivalence: R_j = Ad_{sigma_y^(j)} o T_j flips c_S for S containing j.
dims = (2, 3)
sy = np.array([[0, -1j], [1j, 0]], dtype=complex)
U_sy0 = np.kron(sy, np.eye(3, dtype=complex))
z = rng.normal(size=(6, 6)) + 1j * rng.normal(size=(6, 6))
X = (z + z.conj().T) / 2
subsets = [frozenset(s) for r in range(3) for s in itertools.combinations(range(2), r)]
lhs = U_sy0 @ partial_transpose(X, dims, [0]) @ U_sy0.conj().T
rhs = apply_psi(X, dims, {S: (-1.0 if 0 in S else 1.0) for S in subsets})
err_r0 = np.linalg.norm(lhs - rhs)
report("qubit sign flip c_{j}=-1 absorbed into T_j via Ad_{sigma_y}",
       err_r0 < 1e-12,
       f"operator difference {err_r0:.1e}")


# 4. Bipartite K_PT passes local CP invariance and naive identity correlation via SWAP/n.
n = 3
phi = np.eye(n, dtype=complex).ravel() / np.sqrt(n)
rho_bell = np.outer(phi, phi.conj())
swap_n = partial_transpose(rho_bell, (n, n), [1])
swap_min_eig = float(np.linalg.eigvalsh(swap_n).min())

# Naive identity correlation Tr((SWAP/n)(a x b)) == Tr(ab)/n
max_id_err = 0.0
for _ in range(10):
    a, b = rand_psd(n), rand_psd(n)
    max_id_err = max(max_id_err, abs(np.trace(swap_n @ np.kron(a, b)) - np.trace(a @ b) / n))

# Local CP map on B preserves K_PT: T_B o (I x F) o T_B is CP on K_std
kraus = [rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n)) for _ in range(3)]
rho_pt = partial_transpose(rand_psd(n * n), (n, n), [1])
out_pt = sum(np.kron(np.eye(n), K) @ rho_pt @ np.kron(np.eye(n), K.conj().T) for K in kraus)
min_eig_back = float(np.linalg.eigvalsh(partial_transpose(out_pt, (n, n), [1])).min())

report("bipartite K_PT satisfies local CP invariance & identity correlation",
       swap_min_eig < -0.1 and max_id_err < 1e-12 and min_eig_back > -1e-12,
       f"min eig(SWAP/n)={swap_min_eig:.3f}, id-corr err {max_id_err:.1e}, post-CP min eig {min_eig_back:.1e}")


# 5. Tripartite orientation cocycle: all 8 sign vectors satisfy sigma_AB * sigma_BC * sigma_AC == +1.
dims3 = (2, 2, 2)
phi2 = np.array([1, 0, 0, 1], dtype=complex) / np.sqrt(2)
bell2 = np.outer(phi2, phi2.conj())
I2 = np.eye(2, dtype=complex)
# Embed Bell pair on each pair (0,1), (1,2), (0,2) with maximally mixed 3rd qubit
pair_states = {
    (0, 1): np.kron(bell2, I2 / 2),
    (1, 2): np.kron(I2 / 2, bell2),
    (0, 2): np.einsum("acdf,be->abcdef", bell2.reshape(2, 2, 2, 2), I2 / 2).reshape(8, 8),
}
trace_axis = {(0, 1): 2, (1, 2): 0, (0, 2): 1}

cocycle_ok = True
observed_triples = set()
for s in itertools.product((1, -1), repeat=3):
    neg = [j for j, sj in enumerate(s) if sj == -1]
    sig = {}
    for pair, rho3 in pair_states.items():
        img = partial_transpose(rho3, dims3, neg).reshape(2, 2, 2, 2, 2, 2)
        ax = trace_axis[pair]
        red = np.trace(img, axis1=ax, axis2=3 + ax).reshape(4, 4)
        e_std = float(np.linalg.eigvalsh(red).min())
        e_pt = float(np.linalg.eigvalsh(partial_transpose(red, (2, 2), [1])).min())
        if e_std > -1e-12 and e_pt < -0.1:
            sig[pair] = 1
        elif e_pt > -1e-12 and e_std < -0.1:
            sig[pair] = -1
        else:
            cocycle_ok = False
    triple = (sig[(0, 1)], sig[(1, 2)], sig[(0, 2)])
    observed_triples.add(triple)
    if triple[0] * triple[1] * triple[2] != 1:
        cocycle_ok = False

report("tripartite cocycle forbids frustrated (-1,-1,-1) triangle",
       cocycle_ok and len(observed_triples) == 4 and (-1, -1, -1) not in observed_triples,
       f"allowed pairwise triples: {sorted(observed_triples)}")


# 6. Acin et al. witness separation: Sep* strictly contains Herm_8(C)_+.
W = np.kron(partial_transpose(bell2, (2, 2), [1]), I2 / 2)   # (SWAP/2) x (I/2)
w_min_eig = float(np.linalg.eigvalsh(W).min())
min_prod_val = np.inf
for _ in range(500):
    ps = [rand_psd(2) for _ in range(3)]
    val = float(np.trace(W @ kron_all(ps)).real)
    min_prod_val = min(min_prod_val, val)

report("Sep* strictly exceeds Herm_8(C)_+ (closed by Step 5)",
       w_min_eig < -0.1 and min_prod_val > -1e-12,
       f"min eig(W)={w_min_eig:.3f} < 0, min Tr(W prod)={min_prod_val:.4f} >= 0")
