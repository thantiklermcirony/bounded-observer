"""R279. Keeping the Bell state costs more than writing its label.

Scope and result
----------------
B,D have charges 0,1 each. The initial reference has charges 0,...,L,
is independent of BD and any spectator, and may be consumed. Optimize
its state. Allow all total-charge-preserving operations, neutral classical
records, arbitrary stationary helpers and discarded outputs. A helper
may start in a fixed excited state. No bound on work or time is imposed.
Equivalently allow covariant instruments on BD and the reference. Indeed
a covariant CP map has Kraus operators of definite charge shift, obtained
by diagonalizing its Choi matrix in charge-difference blocks. Store the
opposite shifts in orthogonal environment labels, with a common charge
offset supplied in a sharp state. Trace preservation makes the stacked
map isometric. Extend it to a unitary separately in each total sector.

The target returns a CLASSICAL outcome i and the subnormalized state
P_i rho P_i on BD for the four standard Bell projectors. Discarded
systems, including the spent reference, are not tested. Minimize half
the diamond norm of the difference of these channels, including the
outcome. This tests all inputs, including entangled ones. Put

    N = floor(L/2)+1,     e(n) = (1-cos(pi/(n+1)))/2.

The optimal label error is e(N). The optimal instrument error D obeys

    e(N) < D <= e(N-1),       D ~ pi^2/(4 N^2).

An exact variational formula for D follows below. At N=1 the value is
(1+sqrt(8))/6. No coherent superposition of outcome registers, rotated
Bell basis, postselection, return requirement or restricted input code
is being evaluated. Reading a label on one known state is a different
task. For the label theorem see Navascues and Popescu, Eqs. 27-34,
https://arxiv.org/pdf/1211.2101#page=15 and the earlier R100 Reference.
The following proof and numerical checks make no priority claim.

Reduction and compactness
-------------------------
Exactly the same optimum holds for the logical qubit |0>=|00>, |1>=|11>
of gap two with its X measurement. Restrict a proposed Bell device to
that input space. Merge each odd label into either sign and project the
quantum output onto the even space, replacing leakage by |00>. Both
postprocessings are covariant and leave the ideal restricted channel
unchanged. Trace distance contracts, including on spectator extensions.
Conversely measure parity, measure the degenerate odd sector exactly,
and use the logical protocol on the even sector. The ideal instrument
already kills every cross-parity term. On any input the error is at most
the normalized even-input error times the even probability. The same
reasoning works for labels. A fixed rank-one poststate allows exact
measure-and-reprepare on its own outcome, also on entangled inputs.

In the logical problem the allowed effective instruments form a compact
set by continuity from finite battery states and finite covariant Choi
matrices with the trace constraint. They are convex too. Purify a mixed
reference in a neutral helper and write its pure state as sum_n a_n w_n
with a_n >= 0 and w_n a unit vector of charge n. A charge-preserving
isometry sends each occupied bare |n> to w_n. To mix several protocols,
put their weighted amplitudes sqrt(probability)*a_n into orthogonal
neutral flag slots within each charge. Start the bare level with the
length of this vector, split it isometrically and condition the device
on the flag. Thus even a correlated choice of preparation and device
uses only one ladder. Extra neutral dimensions can be internal to the
covariant processor. In particular an infimum is attained.

Why the gap is strict
---------------------
Separate even and odd reference charges into chains with spacing two.
Use indices j in one chain and set missing a_j to zero. In sector j
write x=|0,w_j>, y=|1,w_(j-1)>. The two sign inputs there have amplitudes
(a_j x +/- a_(j-1) y)/sqrt(2). If E is the plus effect, the difference
of the two plus probabilities is a sum of

    2 a_j a_(j-1) Re <x|E|y> <= a_j a_(j-1).

This uses ||2E-I|| <= 1. The sum of the right sides is bounded by the
largest eigenvalue cos(pi/(N+1)) of the length-N path with off-diagonal
entries 1/2. Therefore the equal-prior error is at least e(N). Equality
requires sine amplitudes on every occupied chain, all of maximal length,
and Re <x|E|y>=1/2 in every interior sector. For N=1 there are no such
interior conditions. The sine profile on one chain, measuring x +/- y
in the interior and using fair coins at the ends, induces the effects
(I +/- cos(pi/(N+1)) X)/2. This is ideal sign readout with a classical
flip of probability e(N), attaining that half-diamond error.

Suppose now the instrument attains this same error. Use as input the
normalized maximally entangled state in the sign basis with an untouched
reference qubit. Measure whether the classical sign and reference sign
agree. The mismatch probability reaches the entire trace-distance budget.
In detail, for the Hermitian difference actual minus ideal, the mismatch
projection captures the whole positive part and annihilates the negative
part. This follows by resolving the difference into its positive and
negative parts and using positivity. All blocks between match and mismatch
are zero and the actual matched block is dominated by the ideal one.

Let V_+ be the plus-branch dilation with total charge preserved, and u,v
its two output vectors on the +,- inputs with the same initial reference.
The preceding paragraph implies

    u = |+> tensor g,    Tr_waste |v><u| = 0.

Indeed the ideal plus matched block has rank one. Also u is nonzero,
since an error strictly below one is required on the plus input. For an
interior equality sector, (2E-I)y=x and (2E-I)x=y by equality in
Cauchy-Schwarz, so V_+ x=V_+ y. Consequently v_j=h_j u_j, with

    h_j=(a_j-a_(j-1))/(a_j+a_(j-1)).

At either outer endpoint only one input exists. The relation still
holds with h_0=1, h_N=-1 for ANY endpoint action, even a zero plus
branch. The ratios decrease strictly along the chain since the positive
sine amplitudes are strictly log-concave there. This includes N=1.
Decompose g by waste charge within each chain, subtracting the initial
helper offset. A nonzero g_j needs both total sectors j and j+1 because
u is a product with |+>. Thus it can occur only for 0 <= j < N on an
occupied chain. With logical Z,

    <u|Z tensor I|v> = sum_chains sum_j ||g_j||^2 (h_j-h_(j+1))/2 > 0.

This contradicts the zero cross block. The proof allows arbitrary
degeneracy of the discarded spaces. Compactness makes the inequality
strict for the optimum.

Upper bound. For N>=2 use a length-(N-1) sine state with amplitudes b_j
and separately a logical |+> to reprepare the reported sign via Z.
Their product occupies only N total levels. Start level 2j with amplitude
sqrt((b_j^2+b_(j-1)^2)/2) and split into the normalized product component
at that charge. Read the sign with the shorter reference. Conditional
preparation is a channel on the labels, so its error is at most e(N-1).
N=1 uses the trivial upper bound one.

Exact finite formula
--------------------
Let z run from 0 to 1 and p be a probability vector indexed -1,...,N.
For j=0,...,N-1 put

    A_j = z p_j + (1-z) p_(j-1),  B_j = z p_j + (1-z) p_(j+1),
    H(z,p) = sum_j (sqrt(A_j)+sqrt(B_j))^2 / 4.

Then

    D = max_z [1/2 + sqrt(z(1-z)) - max_p H(z,p)].

The inner problem maximizes a concave homogeneous function on a simplex.
No minimax exchange between z and p is needed.

Proof. Symmetrize an optimal instrument by conjugating input and output
by X and by Z, flipping the reported sign for Z. Z preserves charge.
For X reflect the battery spectrum n -> L-n and conjugate the processor
on input and output by charge reversals. This produces another covariant
processor, as it inverts the time parameter at both ends. No physical
free X on the signal is required. Averaging with the entrywise conjugate
is also allowed. Use convexity as proved above. There is a real Pauli-
covariant optimum. For a Pauli-covariant difference of channels the
normalized maximally entangled input witnesses the diamond norm. Indeed
for its normalized Choi difference J, Tr_out |J| is scalar by Pauli
invariance. A pure input is (I tensor C)|Phi> with Tr C* C=2. Resolving
J into positive and negative parts bounds the output trace norm by
Tr[(I tensor C* C)|J|]=Tr|J|. A two-dimensional spectator suffices by
Schmidt decomposition.

Scale the plus Choi block by two to a density rho. Z symmetry makes
the two errors equal, so D is the minimum trace distance of rho from
|++><++|. The difference ideal minus rho has precisely one positive
eigenvalue, by the strict bound and the rank-one target. This is the
trace distance. Its top eigenvector can be taken real, in the even
eigenspace of X tensor X, since the odd block is nonpositive. At the
minimizer rho*, write v for this eigenvector. Along every line from
rho* to another feasible rho the one-sided derivative of the simple
top eigenvalue is <v|rho*-rho|v> >= 0. Thus rho* maximizes <v|rho|v>.
Conversely any unit v gives a lower bound by testing |v><v|. It remains
to evaluate this support for

    v = (x |00> + y |01> + y |10> + x |11>)/sqrt(2),  x^2+y^2=1,

in output, spectator order. The support depends only on their squares.
Taking x,y nonnegative maximizes the target expectation for fixed
z=x^2. For this test it suffices to impose Z symmetry at processor
level. One may always average the processor with its Z conjugate on the
same battery first. Subsequent X and real symmetrizations leave this
test unchanged.

In each charge chain the plus dilation on input bit i and level j has
column norm 1/sqrt(2), by Z symmetry and completeness. Multiply each
column by sqrt(2). The two output components of this unit column have
waste charges indexed by j+i and j+i-1, respectively. Otherwise the
columns may be chosen independently. Undo the scaling for plus and
use the same columns with signs (-1)^(input+output) for minus. Cross
terms for different bits cancel in the sum over signs. For equal bits
and different j the charges already make the columns orthogonal. These
columns together define a charge-preserving isometry. The lowest waste
index -1 can use a fixed helper offset of two physical charge units.

The square root of <v|rho|v> is the largest overlap of the purified
scaled plus block with v tensor a unit waste vector. Let p_j be that
vector's weights by waste charge. Maximizing each unit column's overlap
by Cauchy-Schwarz gives sqrt(A_j) for input 0 and sqrt(B_j) for input 1.
The total overlap is sum_j a_j(sqrt(A_j)+sqrt(B_j))/2, including the two
factors 1/sqrt(2) from the normalized Choi input and v. Maximizing over
the normalized battery amplitudes and squaring gives H. Zero projections
allow arbitrary unit columns. An optimum needs only one longest charge
chain. Different chain residues give orthogonal waste charges after
contracting v, hence a weighted average of single-chain scores. Shorter
chains embed by zero padding. This proves the formula.

For N=1 the inner maximum is max(z,(1-z)/2), giving the stated value
at z=1/3. The numerical section compares a test-vector lower bound
with a constructed channel upper bound. Newton search proposes witnesses
only. It is neither a proof of convergence nor interval arithmetic.
"""

import numpy as np


def sine(n):
    return np.sqrt(2 / (n + 1)) * np.sin(np.pi * np.arange(1, n + 1) / (n + 1))


def label_error(n):
    return (1 - np.cos(np.pi / (n + 1))) / 2


def parity():
    """Test both reductions on matrix units and contract a leaked Bell output."""
    I = np.eye(4)
    even, odd = I[:, [0, 3]], I[:, [1, 2]]
    signs = np.array([[1., 1.], [1., -1.]])/np.sqrt(2)
    P = np.array([np.outer(u, u) for u in signs])
    bell = np.concatenate([U @ P @ U.T for U in (even, odd)])
    reset = np.array([even.T, np.outer([1, 0], I[1]), np.outer([1, 0], I[2])])
    assert np.allclose(sum(k.T@k for k in reset), I)
    charge_diff = np.subtract.outer([0, 2], [0, 1, 1, 2])
    assert all(len(set(charge_diff[k != 0])) == 1 for k in reset)
    for a in I:
        for b in I:
            X = np.outer(a, b)
            via_parity = np.concatenate([U @ (P @ (U.T @ X @ U) @ P) @ U.T
                                         for U in (even, odd)])
            assert np.allclose(via_parity, bell @ X @ bell)
    # Input half of a normalized entangled pair. Flags 2,3 merge into 0,1.
    # Include random maps as stress tests for the postprocessing itself.
    def outputs(columns):
        v = (columns @ even).reshape(4, 8)/np.sqrt(2)
        return v[:, :, None]*v.conj()[:, None, :]

    def reduce(blocks):
        merged = blocks[:2] + blocks[2:]
        return sum(np.kron(k, np.eye(2)) @ merged @ np.kron(k.T, np.eye(2)) for k in reset)

    ideal = outputs(bell)
    v = P.reshape(2, 4)/np.sqrt(2)
    assert np.allclose(reduce(ideal), v[:, :, None]*v[:, None, :])
    rng = np.random.default_rng(1279)
    for _ in range(12):
        U = np.linalg.qr(rng.normal(size=(16, 4)) + 1j*rng.normal(size=(16, 4)))[0]
        diff = outputs(U.reshape(4, 4, 4)) - ideal
        assert np.sum(abs(np.linalg.eigvalsh(reduce(diff)))) <= np.sum(abs(np.linalg.eigvalsh(diff))) + 1e-12


def endpoints():
    """Check both parities, arbitrary endpoint coins and strict decrease."""
    rng = np.random.default_rng(279)
    cases = 0
    for L in range(24):
        n = L // 2 + 1
        path = (np.eye(L + 1, k=2) + np.eye(L + 1, k=-2)) / 2
        assert abs(np.linalg.eigvalsh(path)[-1] - (1 - 2 * label_error(n))) < 1e-12
        amp = sine(n)
        r, s = np.r_[amp, 0.], np.r_[0., amp]
        h = (r - s) / (r + s)
        assert h[0] == 1 and h[-1] == -1 and np.all(np.diff(h) < 0)
        for left, right in [(0, 0), (0, 1), (1, 0), (1, 1), (.5, .5), rng.random(2)]:
            # At each endpoint any common phase cancels from both amplitudes.
            c0 = np.full(n + 1, 1 / np.sqrt(2))
            c1 = c0.copy()
            c0[0], c1[-1] = np.sqrt(left), np.sqrt(right)
            u = (r*c0 + s*c1) / np.sqrt(2)
            v = (r*c0 - s*c1) / np.sqrt(2)
            assert np.max(abs(v - h*u)) < 1e-13
            assert abs((1 - u@u + v@v)/2 - label_error(n)) < 1e-13
            # Balanced coins also attain equal worst-input label error.
            if left == right == .5:
                assert abs(v@v - label_error(n)) < 1e-13
            cases += 1
        # Each extremal charge block needs exact equality, also for complex columns.
        for _ in range(20):
            U = np.linalg.qr(rng.normal(size=(2, 2)) + 1j*rng.normal(size=(2, 2)))[0]
            E = (U * rng.random(2)) @ U.conj().T
            assert E[0, 1].real <= .5 + 1e-14
        # Use an arbitrary product success state to test the contradiction identity.
        g = rng.normal(size=n) + 1j*rng.normal(size=n)
        g /= np.linalg.norm(g)
        good = np.stack((g, g)) / np.sqrt(2)
        bad = good * np.stack((h[:-1], h[1:]))
        cross = bad @ good.conj().T
        expected = abs(g)**2 @ (-np.diff(h)) / 2
        assert expected > 0 and abs(cross[0, 0] - cross[1, 1] - expected) < 1e-13
        if n > 1:
            b = sine(n - 1)
            q = (np.r_[b, 0.]**2 + np.r_[0., b]**2) / 2
            assert abs(q.sum() - 1) < 1e-13
            assert abs((1 - b[1:]@b[:-1])/2 - label_error(n-1)) < 1e-13
    return cases


def gradient(z, p):
    """A tangent majorant of H and the z derivative of target minus H."""
    a = z*p[1:-1] + (1-z)*p[:-2]
    b = z*p[1:-1] + (1-z)*p[2:]
    assert min(min(a), min(b)) > 0
    ga, gb = (1 + np.sqrt(b/a))/4, (1 + np.sqrt(a/b))/4
    g = np.zeros_like(p)
    g[1:-1] = z*(ga + gb)
    g[:-2] += (1-z)*ga
    g[2:] += (1-z)*gb
    dz = ga@(p[1:-1] - p[:-2]) + gb@(p[1:-1] - p[2:])
    return g, (1-2*z)/(2*np.sqrt(z*(1-z))) - dz


def propose(n):
    """Seek symmetric stationary points. Check unused endpoint inequalities later."""
    pad = int(n >= 4)
    k = (n+3)//2 - pad

    def unpack(w):
        a = np.pad(w[1:], (pad, 0))
        return w[0], np.r_[a, a[(n+2)//2-1::-1]]

    def equations(w):
        z, p = unpack(w)
        g, dz = gradient(z, p)
        return np.r_[dz, p.sum()-1, g[pad+1:pad+k]-g[pad]]

    w = np.r_[max(.22, .5 - 1.55/n**1.65), sine(n+2-2*pad)[:k]**2]
    steps = 1.e-6*np.eye(len(w))
    for _ in range(40):
        r = equations(w)
        if np.max(abs(r)) < 1.e-13:
            break
        jac = np.column_stack([(equations(w+d)-equations(w-d))/2.e-6 for d in steps])
        delta = np.linalg.solve(jac, r)
        for j in range(40):
            trial = w - 2.**(-j)*delta
            if min(trial) > 0 and trial[0] < 1 and np.linalg.norm(equations(trial)) < np.linalg.norm(r):
                w = trial
                break
        else:
            raise ArithmeticError("witness search stalled")
    z, p = unpack(w)
    return z, p/p.sum()


def construct(z, p):
    """Build both physical branches and their Choi blocks from charge columns."""
    n = len(p)-2
    x, y = np.sqrt(z), np.sqrt(1-z)
    a = np.sqrt(z*p[1:-1] + (1-z)*p[:-2])
    b = np.sqrt(z*p[1:-1] + (1-z)*p[2:])
    battery = (a+b)/np.linalg.norm(a+b)
    # Indices are sign, output bit, waste offset by one, battery site, input bit.
    V = np.zeros((2, 2, n+2, n, 2))
    j = np.arange(n)
    V[0, 0, j+1, j, 0] = x*np.sqrt(p[1:-1])/a
    V[0, 1, j,   j, 0] = y*np.sqrt(p[:-2])/a
    V[0, 0, j+2, j, 1] = y*np.sqrt(p[2:])/b
    V[0, 1, j+1, j, 1] = x*np.sqrt(p[1:-1])/b
    Z = np.diag([1., -1.])
    V[1] = V[0]*np.diag(Z)[:, None, None, None]*np.diag(Z)
    V /= np.sqrt(2)
    _, out, waste, site, inp = np.nonzero(V)
    assert np.all(out + waste == site + inp + 1)
    A = V.reshape(-1, 2*n)
    assert np.linalg.norm(A.T@A - np.eye(2*n)) < 1.e-12
    # Contract the battery, leaving normalized Choi vectors, one per sign and waste.
    vec = np.einsum('sotji,j->stoi', V, battery).reshape(2, n+2, 4)/np.sqrt(2)
    J = vec.transpose(0, 2, 1) @ vec
    X = np.array([[0., 1.], [1., 0.]])
    assert np.linalg.norm(np.kron(X, X) @ J @ np.kron(X, X) - J) < 1.e-12
    assert np.linalg.norm(np.kron(Z, Z) @ J[0] @ np.kron(Z, Z) - J[1]) < 1.e-12
    return J


def check(n):
    z, p = propose(n)
    J = construct(z, p)
    # Concavity and homogeneity give H(z,p') <= gradient(z,p) . p' <= max g.
    g, _ = gradient(z, p)
    v = np.sqrt([z, 1-z, 1-z, z])/np.sqrt(2)
    assert abs(2*v@J[0]@v - g@p) < 1.e-12
    lower = .5 + np.sqrt(z*(1-z)) - max(g)
    signs = np.array([[1., 1.], [1., -1.]])/np.sqrt(2)
    target = np.stack([np.kron(s, s) for s in signs])
    dif = J - target[:, :, None]*target[:, None, :]/2
    upper = np.sum(abs(np.linalg.eigvalsh(dif)))/2
    assert abs(upper-lower) < 2.e-11
    assert label_error(n) < lower and upper <= label_error(n-1) + 1.e-12
    if n == 1:
        assert abs(upper - (1+np.sqrt(8))/6) < 1.e-12
    return lower, upper


if __name__ == "__main__":
    parity()
    print("Parity identities, charge shifts and leakage contraction checked")
    print("Charge endpoints and coins checked", endpoints())
    print("N    label error   witness lower  device upper   split upper")
    for count in range(1, 11):
        low, high = check(count)
        print(f"{count:2}  {label_error(count):13.10f}  {low:13.10f}  {high:13.10f}  {label_error(count-1):13.10f}")
    print("Floating-point agreement only. N = floor(L/2)+1 for levels 0,...,L.")
