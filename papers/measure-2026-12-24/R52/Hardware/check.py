"""R52. Full finite product basis, all sectors, and independent spinor evolution.
Run with Python 3 + NumPy. All energies below are in units of Omega.
"""
from math import comb, sqrt
from itertools import product

import numpy as np

if not __debug__:
    raise RuntimeError("Enable Python assertions")

N = 4
rho = 1 / 2
eps = 1 / 50
sites = N // 2 + 1
registers = list(product(range(5), repeat=sites))
signs = (1, -1)
blank = (0,) * sites
basis = list(product(signs, range(N + 1), registers))
number = {state: i for i, state in enumerate(basis)}
size = len(basis)
counter = np.array([n for d, n, m in basis])
mass = rho * np.array([sum(min(t, 5 - t) for t in m) for d, n, m in basis])
flip = np.array([number[-d, n, tuple(-t % 5 for t in m)] for d, n, m in basis])
assert size == 1250 and np.all(mass >= 0)
assert np.array_equal(flip[flip], np.arange(size))

# Build each row of B directly from the destination-site operation on physical
# registers. There are no history constraints in this construction.
src, dst = [], []
for j, (d, n, m) in enumerate(basis):
    if n == N:
        continue
    u = list(m)
    place = min(n+1, N-n-1)
    u[place] = (u[place] + d) % 5
    src.append(j)
    dst.append(number[d, n+1, tuple(u)])
src, dst = np.array(src), np.array(dst)
assert len(set(src)) == len(set(dst)) == 1000
assert set(dst) == set(np.flatnonzero(counter != 0))
left, right = np.sqrt(N-counter[src]), eps*np.sqrt(1+counter[src])


def full_R(psi, targets=dst):
    """Apply B* B on one full vector. Targets must be injective."""
    tmp = left * psi[src] + right * psi[targets]
    result = np.zeros_like(psi)
    result[src] += left * tmp
    result[targets] += right * tmp
    return result


def history(d, n, offset):
    # Closed visit formula, independent of the update loop.
    counts = [(0 < j <= n) + (j < N//2 and N-j <= n)
              for j in range(sites)]
    return tuple((t + d*k) % 5 for t, k in zip(offset, counts))


# Index all unconstrained sectors by the memory at n=0.
keys = list(product(signs, registers))
idx = np.array([[number[d, n, history(d, n, m)] for n in range(N+1)]
                for d, m in keys])
assert np.array_equal(np.sort(idx.ravel()), np.arange(size))
clean = [keys.index((d, blank)) for d in signs]
legal = idx[clean].ravel()
outside = np.ones(size, dtype=bool)
outside[legal] = False
assert np.array_equal(flip[idx[clean[0]]], idx[clean[1]])
assert np.array_equal(mass[legal], rho*counter[legal])
assert np.array_equal(mass[flip], mass)

# Independent small matrices, one for each candidate sector.
n = np.arange(N+1)
bands = eps*np.sqrt((N-n[:-1])*(n[:-1]+1))
R = np.diag(N-n + eps**2*n) + np.diag(bands, 1) + np.diag(bands, -1)
M = mass[idx, None] * np.eye(N+1)[None, :, :]
assert np.linalg.eigvalsh(R)[0] > -1e-12
assert np.linalg.eigvalsh(M).min() >= 0


def sectors_to_full(v):
    state = np.zeros(size, dtype=complex)
    state[idx] = v
    return state


def exhaustive():
    # Test the proposed direct sum on every column, including all dirty states.
    worst, leak = 0., 0.
    for i in range(size):
        v = np.zeros(size, dtype=complex)
        v[i] = 1.
        r = full_R(v)
        m = mass*v
        worst = max(worst, np.linalg.norm(r[idx]-v[idx]@R.T),
                    np.linalg.norm(m[idx]-np.einsum("bij,bj->bi", M, v[idx])),
                    np.linalg.norm(full_R(v[flip])-r[flip]))
        if not outside[i]:
            leak = max(leak, np.linalg.norm(r[outside]), np.linalg.norm(m[outside]))
    assert worst < 2e-14 and leak == 0
    print(f"Physical product states {size}, B rows {len(src)}, all {len(keys)} sectors of size {N+1}")
    print(f"Legal states {len(legal)}, outside states {sum(outside)}")
    print(f"All-column block and flip error {worst:.3e}, legal leakage {leak:g}")


def exp_apply(H, state, duration):
    # Batched Hermitian matrix exponentials via exact spectral formula in
    # floating point. No time discretization on a constant-x interval.
    eig, vec = np.linalg.eigh(H)
    coeff = np.einsum("...ji,...j->...i", vec.conj(), state)
    return np.einsum("...ij,...j->...i", vec, np.exp(-1j * duration * eig)*coeff)


def dynamics():
    # One column for each sign is propagated together as a coherent
    # superposition. A separate arbitrary full state excites every sector.
    state = np.zeros(size, complex)
    state[idx[clean, 0]] = np.array([1, 1j])/sqrt(2)
    spin = np.array([1., 0.], complex)
    rng = np.random.default_rng(5311)
    other = rng.normal(size=size) + 1j*rng.normal(size=size)
    other /= np.linalg.norm(other)
    schedule = [(1., 2.3), (.72, 3.7), (.51, 8.1), (rho/(1-eps**2), 51.),
                (rho/(1-eps**2), 86.), (.47, 16.8), (.35, 4.1), (.25, 1.1)]
    errors = np.zeros(7)
    print("\nPrescribed plateaus in x, scaled time u = Omega*sigma")
    print(" x          duration   p            <n>          <M>/Omega    <H>/Omega")
    for x, du in schedule:
        blocks = M + x * R[None, :, :]
        T = np.array([[x, eps*x], [eps*x, rho+eps**2*x]])
        spin = exp_apply(T, spin, du)
        state = sectors_to_full(exp_apply(blocks, state[idx], du))
        e0 = np.vdot(other, mass*other+x*full_R(other)).real
        other = sectors_to_full(exp_apply(blocks, other[idx], du))
        e1 = np.vdot(other, mass*other+x*full_R(other)).real
        # Compare complex amplitudes, not just histograms.
        L, S = spin
        p = abs(S)**2
        target = np.array([sqrt(comb(N,k))*L**(N-k)*S**k for k in range(N+1)])
        embedded = np.outer([1, 1j], target)/sqrt(2)
        probs = abs(state)**2
        mean = counter@probs
        store = mass@probs
        energy = np.vdot(state, mass*state+x*full_R(state)).real
        errors = np.maximum(errors, [
            np.linalg.norm(state[idx[clean]]-embedded), np.linalg.norm(state[outside]),
            abs(mean-N*p), abs(store-rho*N*p),
            abs(energy-N*np.vdot(spin,T@spin).real),
            abs(np.linalg.norm(other)-1), abs(e1-e0)])
        # The site-1 modulo-five pointer has values 0, d, 2d at count
        # intervals {0}, {1,2}, {3,4}. Check both signs with no postselection.
        for d in signs:
            hist = np.zeros(5)
            for a, (label,k,reg) in enumerate(basis):
                if label == d:
                    hist[reg[1]] += probs[a]
            expected = np.zeros(5)
            for k in range(N+1):
                expected[d*((k >= 1)+(k >= 3)) % 5] += abs(target[k])**2/2
            assert np.max(abs(hist-expected)) < 2e-12
        print(f"{x:.8f}   {du:5.1f}     {p:.9f}  {mean:.9f}  {store:.9f}  {energy:.9f}")
    assert errors.max() < 2e-12 and errors[1] == 0
    print("Max errors for amplitude, leakage, count, store, energy, full norm, plateau energy")
    print(" ".join(f"{a:.3e}" for a in errors))


def controls():
    # Omit the first arrival update on the whole n=0 slice. The replacement
    # map is still bijective on that edge, and B*B stays positive.
    wrong = dst.copy()
    for a, i in enumerate(src):
        d, k, reg = basis[i]
        if k == 0:
            wrong[a] = number[d, 1, reg]
    assert len(set(wrong)) == len(wrong)
    v = np.zeros(size, complex)
    v[number[1, 0, blank]] = 1.
    bad = np.linalg.norm(full_R(v,wrong)[outside])
    assert abs(bad-eps*sqrt(N)) < 1e-14
    print(f"\nFirst update omitted, immediate outside amplitude rate at x=1 in u: {bad:.6f}")
    print("Legal histories for +, registers ordered by site 0,1,2")
    for i in idx[clean[0]]:
        d,k,m = basis[i]
        print(f" n={k}   position={min(k,N-k)}   registers={m}   M/Omega={mass[i]:.1f}")
    dirty = idx[keys.index((1,(0,2,0)))]
    assert mass[dirty[0]] == mass[dirty[1]] and counter[dirty[0]] != counter[dirty[1]]
    # Opposite sign, same dirty register, does not have the same cost.
    opposite = idx[keys.index((-1,(0,2,0)))]
    assert mass[dirty[1]] != mass[opposite[1]]
    print("Initial register (0,2,0), M/Omega along n=0..4")
    print(" + sign", mass[dirty].tolist())
    print(" - sign", mass[opposite].tolist())
    print("All checks passed.")


if __name__ == "__main__":
    exhaustive()
    dynamics()
    controls()
