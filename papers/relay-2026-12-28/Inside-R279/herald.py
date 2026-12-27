"""R279. Exact, heralded Bell reading with a bounded energy reference.

Model. B and D are qubits with levels 0,1. The sole initial reference
has energies 0,...,L and its state can be optimized. Other helpers
start at fixed energy, which we subtract. Operations conserve total
energy, including the readout of a neutral success flag and the retained
neutral pointer. A successful map is exactly p times the requested
channel on every input, including a reference entangled with BD. Thus
no input-dependent filtering is hidden in the reported probabilities.
Failure is unrestricted and its probability is 1-p for every input.
No extra work ladder is used in the constructions.

Write N = floor(L/2)+1, the longest chain of levels two apart. Optima
for one reading, with negative numerators replaced by zero, are

    classical four Bell labels only                  (N-1)/N
    coherent Bell basis to a neutral label, BD reset (L-1)/(L+1)
    classical four labels plus their Lueders states  2m/(2m+1), m=floor(L/4)
    coherent labels plus their Lueders states        (N-2)/(N-1) if N>2, else 0

The last line also holds for a coherent yes/no test of Phi+, including
the undisturbed complement. Adding a coherently controlled skip costs
nothing extra on that line. For a classical binary test retaining the
whole Lueders complement, the last line again applies, as shown below.
All statements optimize over the initial reference. A fixed arbitrary
reference, especially one lacking coherence, need not attain them.

Sector principle. Purify any mixed reference with a zero-energy register
for an upper bound. For a pure ideal isometry V, success must be
    sqrt(p) V psi tensor r
with the same normalized leftover r on all inputs by linearity, or
equivalently rank one of the channel's Choi matrix. For classical
outcomes the same argument applies separately on each rank-one Kraus
branch, allowing a different leftover for each. At each total energy
the success Gram cannot exceed the input Gram, by conservation and
contractivity. Conversely, for chosen pure inputs and outputs these
inequalities suffice. Map the sector input columns to their targets.
The inequality makes this well-defined and contractive even on singular
inputs. Extend the contraction K by a separate neutral failure flag
with amplitude sqrt(I-K* K), and complete orthonormal columns in each
sector to a unitary. Extra degeneracy can be neutral. Frequencies
outside the input's integer energy lattice cannot contribute on success.

Full coherent reading. V psi = sum_j P_j psi tensor |j>. In the even
sector, write u,v for the sum and difference of the two Phi pointer
labels divided by sqrt(2). Then
    V |00> = (|00,u> + |11,v>)/sqrt(2),
    V |11> = (|11,u> + |00,v>)/sqrt(2).
The two odd Bell basis vectors keep energy one. In this input basis
all cross terms vanish in every output energy sector. The binary
version has the same even action and leaves the odd vectors untouched.
For one parity chain let a_i be the initial reference weights and b_i
the success leftover weights including p. Index i increases by TWO
energy units. Extend both by zero. The exact conditions are
    a_i >= T(b)_i = max(b_i, (b_i+b_(i-1))/2, (b_i+b_(i+1))/2).
The odd vectors require a_i >= b_i, as would a coherent skip. Summed
over both chains, a has mass one, b mass p. Thus b vanishes on both
ends of every chain and outside it. On each chain
    sum T(b) >= sum b + max b.
Indeed, summing T(b)-b toward any peak telescopes on both sides, giving
at least half the peak on each side. At most N-2 interior sites carry
mass. The bound follows, with equality on a longest chain by taking b
constant on its interior, zero elsewhere, and a=T(b). The endpoint
weights are half the interior weight.

Classical record only. Compare the two Phi inputs. In a total-energy
sector their initial overlap is (a_i-a_(i-1))/2. Successful outputs
are distinguishable by neutral labels, so failure must carry this
overlap. Cauchy-Schwarz summed over sectors gives
    sum_chains sum_i |a_i-a_(i-1)|/2 <= 1-p.
The left side is at least the sum of the chain peaks, hence >= 1/N.
Use a uniform longest chain. For each even label reset BD to 00,
and give the environment weights 1/N on every chain site except the
first. Opposite Bell signs cancel cross terms. For each odd label keep
its energy-one state, discard BD at the end and use leftover p a.
Copy the classical label into a discarded neutral register. If the
binary no outcome preserves coherences across Phi- and the odd states,
its common leftover b^- must instead be interior, by the two final
energies of Phi-. Thus p=0 for N<=2. Also b^-_i <= a_i by the odd
inputs. For N>2 this gives p <= (N-2) sum_chains max a <= (N-2)(1-p),
attained by dephasing the binary coherent construction.

Coherent neutral label alone. Reset BD to 00 on every branch. The
common success weights now use indices j in SINGLE energy units.
The conditions are a_j >= max(b_j,b_(j+1),b_(j+2)), with b supported
on 2,...,L. Every nonempty superlevel set of b acquires at least two
extra sites under those shifts. Integrating gives sum a >= p+2 max b,
attained by uniform a and b_j = 1/(L+1) for 2 <= j <= L.

Classical four labels retaining the poststates. Let b be the mean of
the two even success distributions on a parity chain. Diagonal tests
on 00 and 11 require a_i >= (b_i+max(b_(i-1),b_(i+1)))/2. This is
sufficient by using identical b for both even branches, with odd
leftovers p a. Again b vanishes at the endpoints. The sum of the lower
bounds is sum b + sum_i |b_(i-1)-b_(i+1)|/4. The excess is at least
half the sum of the two alternating subchain peaks. Each subchain
has at most m interior sites, so 1 >= p + p/(2m) if m>0, else p=0.
Use a uniform block of 2m+1 sites with b twice that weight at the m
odd interior indices only. This gain over the coherent reading in
some sizes comes from allowing the odd and even leftovers to differ.

Repeated full readings. For k separate online successes, earlier
outputs are released and no fresh coherent reference is supplied.
Every prefix is exact when declared successful. The residual state
after each such prefix is independent of all earlier inputs. Using
unnormalized weights at each prefix thus iterates a_(j-1) >= T(a_j).
Terminal mass lies at least k sites from both chain ends. Each step
back costs at least the terminal peak, since T never lowers a peak.
Consequently the optimum joint success probability is
    (N-2k)/(N-k) for N>2k, and zero otherwise.
For equality start at the end with a unit plateau of length N-2k and
iterate T backwards k times, then normalize by the initial mass. Each
iterate stays unimodal with the same peak and costs exactly that peak.
Every prefix can use the original reference ladder. Exact indefinite
reuse with positive success per step is impossible in this model.

A batch with one final herald need not meet the prefix condition.
For r even inputs 00, s even inputs 11 and k-r-s odd Bell inputs the
only constraints are
    a_i >= E b_(i-U+W),  U~Bin(r,1/2), W~Bin(s,1/2) independent.
This uses the same orthogonality in each energy sector as for one use.
Taking all r,s with r+s <= k gives an exact finite linear program.
The terminal support restriction is unchanged. At N=5,k=2 only the
center can carry b. Unit center mass needs a >= (1/4,1/2,1,1/2,1/4)
entrywise and those weights suffice. Thus batch success is 2/5 versus
1/3 online. A shared batch flag cannot be silently promoted to an
earlier herald.

At the minimum chain size N=2k+1 one can solve the batch program for
every k. Put m=floor(k/2), c_j=binom(2j,j)/4^j. The optimum is
    p_batch = 1 / ((2k + indicator(k even)) c_m).
In fact unit terminal mass must be at the center. At distance d>=0
the input weight needed is the largest probability of displacement d
for U-W, distributed as Bin(n,1/2)-s with n=r+s<=k. For n<2d choose
s=0 and the probability is nondecreasing in n. For n>=2d one can
choose s to hit a central coefficient, which is nonincreasing with n.
Thus the maximum is c_d if d<=m, otherwise binom(k,d)/2^k. Adding both
tails uses sum_(j=0)^m c_j = (2m+1)c_m by induction and gives the
stated reciprocal. Stirling gives p_batch asymptotic to sqrt(pi/(8k)),
whereas online success is 1/(k+1) here. These are exact-success costs
in different interfaces, with different times of certification.
"""

from math import comb

import numpy as np
from scipy.optimize import linprog


def full_step(b):
    return b + .5 * np.maximum(0., np.maximum(np.r_[0., b[:-1]],
                                               np.r_[b[1:], 0.]) - b)


def online(n, k):
    if n <= 2*k:
        return 0.
    weights = np.zeros(n)
    weights[k:n-k] = 1.
    terminal = weights.sum()
    for _ in range(k):
        previous = full_step(weights)
        assert abs(previous.sum() - weights.sum() - 1) < 1e-12
        weights = previous
    return terminal / weights.sum()


def plan(L, mode):
    """Return p and level profiles for the actual sector constructions."""
    n = L // 2 + 1
    a = np.zeros(L + 1)
    b = np.zeros(L + 1)
    if mode == "labels":
        a[::2] = 1. / n
        b[2::2] = 1. / n
    elif mode == "reset":
        a[:] = 1. / (L + 1)
        b[2:] = 1. / (L + 1)
    elif mode == "classical":
        m = L // 4
        a[:4*m+1:2] = 1. / (2*m + 1)
        b[2:4*m+1:4] = 2. / (2*m + 1)
    elif mode in ("full", "binary"):
        if n > 2:
            b[2:2*(n-1):2] = 1. / (n-1)
            a[::2] = full_step(b[::2])
        else:
            a[0] = 1.
    else:
        raise ValueError(mode)
    p = b.sum()
    odd = p * a if mode in ("labels", "classical") else b
    return p, a, b, odd


def sector_replay(L, mode):
    """Build desired success columns and check a conserving dilation."""
    p, a, b, odd = plan(L, mode)
    assert abs(a.sum() - 1) < 1e-12 and abs(odd.sum() - p) < 1e-12
    if p == 0:
        return p
    bell = np.array([[1, 0, 0, 1], [1, 0, 0, -1],
                     [0, 1, 1, 0], [0, 1, -1, 0]], float) / np.sqrt(2.)
    # A tag for a classical outcome includes a second, discarded label copy.
    tags = 2 if mode == "binary" else 4
    out = np.zeros((tags, 4, L + 1, 4))
    for j, bra in enumerate(bell):
        tag = min(j, tags-1)
        post = bra
        if mode == "reset" or (mode == "labels" and j < 2):
            post = np.array([1., 0., 0., 0.])
        env = np.sqrt(b if j < 2 else odd)
        out[tag] += np.einsum("i,j,k->ijk", post, env, bra)
    energy = np.array([0, 1, 1, 2])
    levels = energy[:, None] + np.arange(L+1)
    success = out.reshape(-1, 4)
    np.testing.assert_allclose(success.T @ success, p * np.eye(4), atol=1e-12)
    costs = np.zeros((4, 4))
    for total in range(L+3):
        target = out[:, levels == total, :].reshape(-1, 4)
        active = np.flatnonzero((total >= energy) & (total-energy <= L))
        source = np.zeros((len(active), 4))
        source[np.arange(len(active)), active] = np.sqrt(a[total-energy[active]])
        k = target @ np.linalg.pinv(source)
        np.testing.assert_allclose(k @ source, target, atol=1e-12)
        eig, u = np.linalg.eigh(np.eye(len(active)) - k.T @ k)
        assert min(eig) > -1e-11
        fail = (u * np.sqrt(np.maximum(eig, 0.))) @ u.T
        iso = np.vstack((k, fail))
        np.testing.assert_allclose(iso.T @ iso, np.eye(len(active)), atol=1e-11)
        costs += source.T @ fail.T @ fail @ source
    np.testing.assert_allclose(costs, (1-p) * np.eye(4), atol=1e-11)
    return p


def minimize_initial(levels, margin_left, margin_right, kernels):
    """Minimize input mass for unit success mass, then rescale."""
    sites = list(range(margin_left, levels-margin_right))
    if not sites:
        return 0.
    rows = []
    for index in range(levels):
        for rule in kernels:
            row = np.zeros(levels+len(sites))
            row[index] = -1.
            for j, site in enumerate(sites):
                row[levels+j] = rule.get(site-index, 0.)
            rows.append(row)
    objective = np.r_[np.ones(levels), np.zeros(len(sites))]
    result = linprog(objective, A_ub=np.array(rows), b_ub=np.zeros(len(rows)),
                     A_eq=(1-objective)[None, :], b_eq=[1.], method="highs")
    assert result.success
    return 1. / result.fun


def singles_lp(L, mode):
    if mode == "labels":
        return minimize_initial(L+1, 2, 0, [{0: 1}, {2: 1}])
    if mode == "reset":
        return minimize_initial(L+1, 2, 0, [{0: 1}, {1: 1}, {2: 1}])
    kernels = [{0: .5, 2: .5}, {0: .5, -2: .5}]
    if mode == "full":
        kernels.append({0: 1.})
    return minimize_initial(L+1, 2, 2, kernels)


def batch(n, k):
    rules = []
    for r in range(k+1):
        for s in range(k+1-r):
            kernel = {}
            for u in range(r+1):
                for w in range(s+1):
                    weight = comb(r, u) * comb(s, w) / 2**(r+s)
                    kernel[w-u] = kernel.get(w-u, 0.) + weight
            rules.append(kernel)
    # A shorter parity chain can be embedded in the longest by zero padding.
    return minimize_initial(n, k, k, rules)


def minimum_batch(k):
    m = k // 2
    return 4**m / ((2*k + int(k % 2 == 0)) * comb(2*m, m))


def main():
    modes = ("labels", "reset", "classical", "full")
    print("One use. Reset keeps the coherent label alone. Full keeps the poststate too.")
    print(" L      labels      reset    classical     full")
    for L in range(17):
        values = []
        for mode in modes:
            p = sector_replay(L, mode)
            assert abs(p - singles_lp(L, mode)) < 1e-9
            values.append(p)
        assert abs(sector_replay(L, "binary") - values[-1]) < 1e-12
        if L <= 10 or L == 16:
            print("%2d    %9.6f   %9.6f   %9.6f   %9.6f" % (L, *values))
    print("Joint probability for k full readings")
    print(" L     k     online       batch")
    for k in (1, 2, 3, 4):
        for n in range(1, 14):
            sequential = online(n, k)
            exact = (n-2*k)/(n-k) if n > 2*k else 0.
            simultaneous = batch(n, k)
            assert abs(sequential-exact) < 1e-10
            assert simultaneous >= sequential - 1e-9
            if k == 1:
                assert abs(simultaneous - sequential) < 1e-9
            if (n, k) == (5, 2):
                assert abs(simultaneous - .4) < 1e-9
            if n in (2*k, 2*k+1, 3*k):
                print("%2d    %2d    %9.6f    %9.6f" %
                      (2*(n-1), k, sequential, simultaneous))
    print("Minimum reference size L=4k")
    print(" k     online       batch       ratio")
    for k in range(1, 11):
        assert abs(batch(2*k+1, k) - minimum_batch(k)) < 1e-9
    for k in (1, 2, 4, 10, 100, 1000):
        prob = minimum_batch(k)
        print("%4d    %.7f    %.7f    %.4f" % (k, 1/(k+1), prob, (k+1)*prob))
    print("Checked 68 single-use programs, 17 binary profiles and 62 batch programs.")


if __name__ == "__main__":
    main()
