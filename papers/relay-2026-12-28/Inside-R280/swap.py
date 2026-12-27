"""R280. Two-copy purity of spinless fermionic radiation by passive mixing.

Register and assumptions
------------------------
Use a common set of m modes for each radiation register. Pad missing modes
by vacuum. Order all creation operators of copy A before those of B. The
target S is the ordinary swap of the two occupation strings in this tensor
convention. Tr[S(rho tensor sigma)] = Tr(rho sigma). In particular identical,
independently prepared copies give purity. A general correlated pair gives
the expectation of S, which need not be the purity of either marginal.

Assume matched copies with matching mode energies, a diagonal free energy
and tunable passive mixing of each pair of matched modes. Every operation
below conserves total particle number and that energy. There is no mixing
of different frequencies. The detectors read each output occupation and
may destroy the samples. Timed controls, calibration and access to both
copies are assumptions. A label with no specified fermionic encoding is
not automatically a mode. Only the designated radiation state is compared.

The signs and the correction
----------------------------
For each mode together with its twin, apply

    R_phi = [[1, z], [1, -z]] / sqrt(2),    z = exp(-i phi).

Count total population N and population n_minus of the second output
ports. The score (-1)^n_minus measures the second quantization F_phi
of R_phi^* diag(1,-1) R_phi = [[0,z],[conj(z),0]]. On strings x,y
with populations r,s this acts by

    F_phi |x,y> = (-1)^(rs) exp(i phi (r-s)) |y,x>.

The sign comes from reordering the r and s creation operators. Consequently

    S = 1_{N odd} F_0 + cos(pi N/2) F_(pi/2).

For odd N one of r,s is even and the sign is positive. For even N the
second coefficient gives the exponent rs+(r-s)/2+(r+s)/2 = rs+r,
which is even. This is an operator identity, including off-diagonal
number blocks. The terms are measured on separate ensembles unless
total parity was already known. Add the two unconditional sample means.
A randomized equal allocation can instead score twice the chosen term.
Do not renormalize by the fraction retained after a parity cut.

1. Both copies of known fixed parity p. Use (-1)^(p+n_minus) at phi=0.
   Coherences between different counts of that parity cause no problem.
2. Each state commutes with parity, even if both parities occur. The odd-N
   term has zero expectation, because it would require a parity-changing
   coherence in both copies. Only phi=pi/2 is needed. Score odd totals
   zero and even totals (-1)^(N/2+n_minus).
3. For states commuting with number one may instead use that same score
   at phi=0. Only r=s contributes. Applying the latter rule to arbitrary
   same-parity coherences inserts an unwanted (-1)^((r-s)/2). A pure
   equal superposition differing by two particles can then read zero.
4. In the formal tensor convention allowing coherences between even and
   odd counts, the two-setting identity still works. For an ordinary
   isolated fermion register the parity superselection condition rules
   these coherences out. One must specify any reference and the actual
   joint input before using the formal result. Reordering modes past
   hidden fermionic registers can introduce signs. For independent
   parity-even density operators, regrouping the radiation modes gives
   the ordinary product of their marginals since the graded signs cancel.

What a number reference changes
-------------------------------
Let P_r project onto r particles. Every single-copy effect allowed by
number-preserving rotations and occupation detectors commutes with number
(also with number-invariant ancillary states). It cannot see P_r rho P_s
for r!=s. An initially fixed total particle number of radiation plus a
traced body already implies a number-block-diagonal radiation state.
Fixed energy alone need not. If a common unknown phase acts on the two
copies, the total-number twirl leaves every result here unchanged. Two
independent uniform phase twirls erase the cross terms and give only the
purity of sum_r P_r rho P_r. An uncontrolled relative phase can give an
intermediate overlap. The passive interferometer supplies no missing
coherence. For example copies with relative phase theta give the weights
below multiplied by exp(i theta (r-s)) up to conjugation.

Resolving the contributions
---------------------------
For identical copies set W_rs = ||P_r rho P_s||_HS^2. These nonnegative
weights are symmetric. Their sum is purity and their diagonal sum is the
number-dephased purity. A phase scan records

    c_N(phi) = E[1_{total=N} (-1)^n_minus]
             = sum_{r+s=N} (-1)^(rs) exp(i phi (r-s)) W_rs.

Hence k=floor(m/2)+1 phases distinct in (0,pi/2) suffice for all W_rs.
Pair r with s. The even-N terms are polynomials in cos(2 phi), with
degrees |r-s|/2. For odd N divide by cos(phi) to get polynomials of
degrees (|r-s|-1)/2. Each has nonzero leading coefficient by the cosine
recurrence. They have distinct degrees at most k-1 in a fixed N bin,
so evaluation at k distinct points is injective. This count concerns
the resolved weights. It is unnecessary for the sum alone.

Limit of a single bounded score on the unrestricted input space
---------------------------------------------------------------
For m>=2 one cannot measure S as a sharp binary test with just passive
rotations, independent ancillary modes and adaptive readings of individual
occupations. On fixed signal number the first measured mode f pulls back
to c I + n_h where h is its signal component and n_h=a_h^* a_h. An exact
binary test forces every prefix effect to commute with S, by positivity
and refinement of its two spectral projections. On the one-particle sector
this forces a nonzero h to belong to the plus or minus copy plane, so it
is proportional to (u,+/-u). Then n_h commutes with F_0, but on two
particles fails to commute with (-1)^(rs). Acting on u and an orthogonal
v both in A it transfers u to B with nonzero amplitude, reversing that
sign. Thus n_h fails to commute with S there. Every first measured mode
must therefore be ancillary. Applying the same argument after it leaves
the entire record independent of the signals.

Even if only identical copies are tested, a score bounded by one in
absolute value and unbiased for every density operator would have to
measure S sharply. Its Hermitian expectation operator M is a contraction.
Polarization on positive matrices gives (M+SMS)/2=S, since products of
Hermitian matrices span the tensor space. On either swap eigenspace this
saturates the contraction bound, forcing M=S. This obstruction concerns
all input states, including formal parity coherences. It does not preclude
the one-setting parity-preserving estimator above, unbounded scores,
nonlinear tomography, or a supplied nondemolition total-parity flag.

The test below implements individual two-mode Fock rotations with explicit
spectator signs. It compares them with independently built string-swap
matrices and with density blocks, including positive-energy examples.
"""
import os
for key in ("OMP_NUM_THREADS", "MKL_NUM_THREADS", "OPENBLAS_NUM_THREADS"):
    os.environ[key] = "1"

import numpy as np


def close(a, b):
    np.testing.assert_allclose(a, b, atol=2.e-11, rtol=0)


def counts(m):
    n = np.array([x.bit_count() for x in range(1 << m)])
    r, s = np.repeat(n, len(n)), np.tile(n, len(n))
    return n, r+s, (-1.)**s


def mix(inputs, m, phi):
    # The row index is the bit string A0 ... A(m-1) B0 ... B(m-1).
    # The columns can be coherent amplitudes with a spectator reference.
    q = inputs.astype(complex, copy=True)
    z = np.exp(-1j*phi)
    for j in range(m):
        a, b = 1 << (2*m-1-j), 1 << (m-1-j)
        rest = np.array([w for w in range(1 << (2*m)) if not w & (a | b)])
        between = (a-1) ^ (2*b-1)
        sign = np.array([(-1)**int(w & between).bit_count() for w in rest])[:, None]
        u, v = q[rest | a], q[rest | b]
        q[rest | a] = (u+z*sign*v)/np.sqrt(2)
        q[rest | b] = (sign*u-z*v)/np.sqrt(2)
        q[rest | a | b] *= -z  # two occupied modes acquire det(R_phi)
    return q


def test_operator(m):
    n, total, minus = counts(m)
    d = len(n)
    identity = np.eye(d*d)
    swap = identity.reshape(d, d, -1).transpose(1, 0, 2).reshape(d*d, d*d)
    M = np.zeros_like(swap, dtype=complex)
    for phi, weight in [(0., total % 2), (np.pi/2, np.cos(np.pi*total/2))]:
        U = mix(identity, m, phi)
        close(U.conj().T @ U, identity)
        M += U.conj().T @ ((weight*minus)[:, None]*U)
    close(M, swap)


def bins(A, B, m, phi):
    # A A* and B B* are the two mixed input states.
    probs = np.sum(abs(mix(np.kron(A, B), m, phi))**2, axis=1)
    close(probs.sum(), 1.)
    _, total, minus = counts(m)
    return np.bincount(total, weights=probs*minus, minlength=2*m+1)


def estimate(A, B, m):
    plain = bins(A, B, m, 0.)
    shifted = bins(A, B, m, np.pi/2)
    even = (-1.)**np.arange(m+1)
    a, b = plain[1::2].sum(), even @ shifted[::2]
    exact = np.linalg.norm(A.conj().T @ B)**2
    close(a+b, exact)
    return a, b, even @ plain[::2], plain.sum()


def scan(A, m):
    k = m//2+1
    phi = (np.arange(k)+.5)*np.pi/(2*k)
    data = np.array([bins(A, A, m, angle) for angle in phi])
    W = np.zeros((m+1, m+1))
    for N, values in enumerate(data.T):
        pairs = [(r, N-r) for r in range(max(0, N-m), N//2+1)]
        M = np.column_stack([(-1)**(r*s)*(1 if r == s else 2)*np.cos((r-s)*phi)
                             for r, s in pairs])
        weights, _, rank, _ = np.linalg.lstsq(M, values, rcond=None)
        assert rank == len(pairs)
        for (r, s), w in zip(pairs, weights):
            W[r, s] = W[s, r] = w
    rho = A @ A.conj().T
    n, _, _ = counts(m)
    expected = np.array([[np.linalg.norm(rho[n == r][:, n == s])**2
                          for r in range(m+1)] for s in range(m+1)])
    close(W, expected)
    return W


def random_tests():
    rng = np.random.default_rng(280)
    for m in range(1, 6):
        n, _, _ = counts(m)
        for parity in [False, True]:
            def sample():
                A = rng.normal(size=(len(n), 6))+1j*rng.normal(size=(len(n), 6))
                if parity:
                    A *= n[:, None] % 2 == np.arange(6) % 2
                return A/np.linalg.norm(A)
            for _ in range(5):
                A, B = sample(), sample()
                a, b, _, _ = estimate(A, B, m)
                if parity:
                    close(a, 0.)
                W = scan(A, m)
                close(W.sum(), np.linalg.norm(A.conj().T @ A)**2)
    print("50 mixed-state overlaps and 50 phase scans matched direct density blocks.")


def energy_example():
    # Five mode energies (1,1,1,2,3). Every listed history has energy 3.
    m = 5
    def column(bits):
        assert sum(e*int(x) for e, x in zip([1,1,1,2,3], bits)) == 3
        return np.eye(32)[:, [int(bits, 2)]]
    one, two, three = map(column, ["00001", "10010", "11100"])
    odd = (one+three)/np.sqrt(2)
    dephased = np.column_stack([one, three])/np.sqrt(2)
    mixed = np.column_stack([np.sqrt(.7)*odd, np.sqrt(.3)*two])
    formal = (one+two)/np.sqrt(2)
    print("Energy 3. Bare exchange, old number rule, odd term, even term, purity, block purity.")
    for name, A, target in [
            ("odd coherent", odd, [-1., 0., 0., 1., 1., .5]),
            ("dephased", dephased, [-.5, .5, 0., .5, .5, .5]),
            ("parity mixture", mixed, [-.4, .09, 0., .58, .58, .335]),
            ("formal odd gap", formal, [.5, .5, .5, .5, 1., .5])]:
        a, b, old, bare = estimate(A, A, m)
        row = np.array([bare, old, a, b, a+b, np.trace(scan(A, m))])
        close(row, target)
        print(f"{name:15s} " + " ".join(f"{x:6.3f}" if abs(x) > 1.e-12 else " 0.000"
                                        for x in row))
    out_of_phase = (one-three)/np.sqrt(2)
    a, b, _, _ = estimate(odd, out_of_phase, m)
    close(a+b, 0.)
    print("Opposite relative phases give zero overlap despite unit individual purities.")


if __name__ == "__main__":
    for modes in range(1, 5):
        test_operator(modes)
    print("Full two-setting swap operator matched for one through four modes per copy.")
    random_tests()
    energy_example()
