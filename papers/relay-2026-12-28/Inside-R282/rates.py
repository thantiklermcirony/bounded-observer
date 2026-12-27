"""R282. One adaptive Gaussian instrument at the original absolute rates.

Input and detector
------------------
One unknown particle occupies three rails in the state (x,y,z). We
are allowed fresh empty modes, passive rotations, parity-preserving
Gaussian pairing rotations, individual occupation measurements and
classical feed-forward generated inside the device. A final energy
cutoff removes BB and full. Pairing and the cutoff require separate
physical justification. We make no assumption that these are passive,
autonomous or free in energy. All probabilities count every start.

Use the four-mode even basis (empty,AA,00,01,10,11,BB,full). The
middle columns are (00,01+10,11)/2, written as the matrix T below.
The desired AB map on an input matrix X is T (G entrywise X) T*.
Our convention is G_ij = <marker_j|marker_i>. The required empty
effect is diag(1,1,0)/4 and AA is absent. We assume a decomposition
G = sum_s v_s v_s* with unit diagonal and each v_s = (a,b,d) having
at least one zero entry. Existence of that decomposition is a separate
question. Here we implement every such decomposition at multiplier 1.

1. Physical implementation lemma for up to three rails
------------------------------------------------------
Let F_s map the one-particle input to the even four-mode space. Let J
be the symmetric Gaussian form, so F_s^T J F_s = 0 means every output
on a pure input satisfies empty*full - AA*BB + det(AB) = 0. If this
identity holds per branch and sum_s F_s* F_s <= I, a single adaptive
Gaussian instrument realizes all these Kraus maps. Outputs need only
be coherent within a branch. The branch labels are classical. Unused
input rails can be padded with zeros. This statement is specific to
one particle in at most three input rails and four even output modes.

First, two 8-by-k matrices of the same Hermitian Gram and zero
symmetric Gram can be related by a Gaussian output unitary when k<=3.
Restrict to the common nonzero singular directions and normalize them.
In a basis W with W^T J W = I, the real and imaginary columns times
sqrt(2) form two real orthonormal frames. Complete them with matching
orientation, possible since at most six of eight axes are occupied.
The required real special orthogonal matrix is Gaussian. As in R281
Inputs and phase.py, all 28 Majorana bilinears act as real skew
generators in these coordinates. Their trace Gram is 8 I since all
nontrivial products of two or four distinct Majoranas have zero trace
on even parity. This spans the full Lie algebra of SO(8). The replay
constructs that change of frame and checks the generators explicitly.

Next implement ANY two-outcome effect 0 <= E <= I on three rails.
Diagonalize it passively with eigenvalues l1 >= l2 >= l3. Add vacuum
rails 4,5 and measure the occupation of just one canonical mode

    d = sqrt(l1-l2) c1 + sqrt(l2-l3) c3* + sqrt(l3) c4*
        + sqrt(1-l1) c5.

The annihilation and creation supports are disjoint, and all squared
coefficients sum to one. Two passive rotations and one pairing rotation
therefore suffice. Compressing d* d to the input gives l2 I plus
(l1-l2)|1><1| minus (l2-l3)|3><3|. Thus yes and no have exactly the
requested effects. Projected states on the four remaining modes are
pure Gaussian or zero on every input. This follows by closure under
single occupation projection. Directly, the passive part leaves just one
particle. After the single pairing rotation, an occupied measured mode
leaves a vacuum amplitude plus a two-particle term with a common filled
orbital. An empty measured mode leaves a single particle. Flip the latter
parity with the measured orbital by an even product of two Majoranas.
This yields four even output modes for either outcome.

To select branch j, suppose the current unnormalized rail vector is
R x_in, starting with R=I. Its Gram R*R covers all remaining effects.
Set E = (F_j R^+)^* (F_j R^+) using the Moore-Penrose inverse. Then
E <= I and R* E R = F_j* F_j, including on a singular remainder.
Rotate the yes frame to F_j by the equal-Gram construction. Rotate
the no frame to an occupied anchor wedged with the three rails
sqrt(I-E) R x_in. The anchor can be set aside since its state is fixed.
Repeat on the no branch with this new R. Any final remainder is failure.
No step needs a classical label for x_in. This uses one copy.

2. Filling the actual rates
---------------------------
For each v_s use middle amplitude (a x,b y,b y,d z)/2 and AA=BB=0.
When b is nonzero, a d = 0. Set empty = full = b y/2.
When b is zero, set empty = a x/2 and full = -d z/2.
Each map obeys the symmetric identity on every superposition. Put
h=sum_{b=0}|a|^2 and j=sum_{b=0}|d|^2. Add an empty-only branch
sqrt(1-h) x/2. The combined effect is diag(1/2,1,(1+j)/4).
Two full-only branches absorb the remaining x and z weights, making
the precursor trace preserving. Only the final sharp cutoff removes
these high outputs. If wanted, a random total-number phase from the
three cube roots of unity erases cross-sector coherences without
changing any reported block or the all-start denominator.

No larger common multiplier eta is possible. On the y basis input
the AB block is a pure Bell ray of weight eta/2. Every refined branch
has that ray or zero AB, and AA vanishes. The sum of absolute AB
determinants is eta/4, so the Gaussian identity and Cauchy-Schwarz
require full weight at least eta/4 given empty weight eta/4. The total
is therefore at least eta. At unit multiplier there is no room for
an additional odd outcome on that input. Testing such outputs before
the cutoff or restricting the controls changes the operational problem.

3. A strict comparison with the R281 independent-draw construction
------------------------------------------------------------------
Consider the narrower rule of one random draw followed by a single
successful Kraus contraction, with any other outcomes untested failures.
The probabilities of the draws must sum to at least the sum of squared
operator norms of the subnormalized successful maps. For eta>0 write
their AB rows with the common factor sqrt(eta) pulled out. Necessarily
the columns are on the three prescribed rays by positivity, and the
Gaussian identity forces a b d = 0. Indeed the quadratic b^2 y^2-a d x z
cannot factor if all coefficients are nonzero. For b nonzero the
empty and full linear forms are both proportional to y. Those branches
alone cost at least eta in total squared norms by evaluating them on
the y input and using twice the geometric mean for empty and full.
All the required empty weight on x must come from b=0 branches.
Evaluating these on x costs at least eta (1+h)/4, counting their AB
weight too. Thus eta <= 4/(5+h) <= 4/5 for this narrower interface.

With all three marker off-diagonals 1/2, h must equal 1/2. The sum
of absolute off-diagonals above the diagonal equals 3/2, exhausting
half of tr G. Each nonzero two-entry vector must therefore have
equal entry magnitudes and no cancellation on its edge. The x,z edge
contributes exactly 1/2 to h. The resulting upper bound 8/11 is attained
by independent draws for the explicit three-edge maps plus the empty
filler, omitting the full-only completion. For G=I the 4/5 ceiling is
attained by the four vectors (+/-1/sqrt(2),1/2,0) and
(0,1/2,+/-1/sqrt(2)) plus the empty filler. This comparison does not
bound a more general multibranch instrument per draw.
"""

from itertools import combinations, product

import numpy as np


EVEN = np.array([0, 3, 5, 9, 6, 10, 12, 15])
I3 = np.eye(3, dtype=complex)
I8 = np.eye(8, dtype=complex)
J = np.fliplr(np.diag([1, -1, 1, -1, -1, 1, -1, 1]))
W = (I8+J)/2 + 1j*(I8-J)/2
T = np.array([[1, 0, 0], [0, 1, 0], [0, 1, 0], [0, 0, 1]])/2
ANCHOR = I8[:, 1:4]


def adj(a):
    return a.conj().T


def check(actual, target, tol=3e-9):
    np.testing.assert_allclose(actual, target, atol=tol, rtol=tol)


def annihilation(n, j):
    c = np.zeros((1 << n, 1 << n))
    for m in range(1 << n):
        if (m >> j) & 1:
            c[m ^ (1 << j), m] = (-1)**((m % (1 << j)).bit_count())
    return c


def check_lie_algebra():
    check(W.T @ J @ W, I8)
    gamma = []
    for j in range(4):
        c = annihilation(4, j)
        gamma += [c+c.T, 1j*(c.T-c)]
    skew = []
    for g, h in combinations(gamma, 2):
        l = (g @ h)[np.ix_(EVEN, EVEN)]
        k = adj(W) @ l @ W
        check(k.imag, 0.)
        check(k + k.T, 0.)
        skew.append(k.real.ravel())
    check(np.array(skew) @ np.array(skew).T, 8*np.eye(28))


def complete_frame(v):
    z = adj(W) @ v
    a = np.column_stack((z.real, z.imag))*np.sqrt(2.)
    check(a.T @ a, np.eye(a.shape[1]))
    extra = np.linalg.qr(a, mode="complete")[0][:, a.shape[1]:]
    assert extra.shape[1] >= 2
    o = np.column_stack((a, extra))
    if np.linalg.det(o) < 0:
        o[:, -1] *= -1
    check(np.linalg.det(o), 1.)
    return o


def align(src, dst):
    """One output rotation on the entire surviving frame, with kernels allowed."""
    check(src.T @ J @ src, 0.)
    check(dst.T @ J @ dst, 0.)
    check(adj(src) @ src, adj(dst) @ dst)
    left, s, vh = np.linalg.svd(src, full_matrices=False)
    keep = s > 1e-10
    if not any(keep):
        check(dst, 0.)
        return I8
    src_basis = left[:, keep]
    dst_basis = dst @ adj(vh[keep]) / s[keep]
    u = W @ complete_frame(dst_basis) @ complete_frame(src_basis).T @ adj(W)
    check(adj(u) @ u, I8)
    check(u.T @ J @ u, J)
    check(u @ src, dst)
    return u


def pulse(generator, cosine, sine):
    # generator^3 = -generator on the full Fock space
    return np.eye(len(generator)) + sine*generator + (1-cosine)*(generator @ generator)


def passive(a, b, x, y):
    length = np.hypot(x, y)
    if length == 0:
        return np.eye(len(a))
    k = a.T @ b
    return pulse(k-k.T, x/length, y/length)


C = [annihilation(5, j) for j in range(5)]
N0 = C[0].T @ C[0]
FLIP = (C[0]+C[0].T) @ (C[1]+C[1].T)
SINGLE = np.eye(32)[:, [1, 2, 4]]


def binary(effect):
    """Run the physical five-mode split. Return both four-mode columns and no root."""
    eig, vec = np.linalg.eigh(effect)
    assert min(eig) >= -1e-10 and max(eig) <= 1+1e-10
    v = vec[:, ::-1]
    e = eig[::-1].copy()
    # Numerical endpoints only. Test instances have separated active values.
    e[e < 1e-12] = 0.
    e[e > 1-1e-12] = 1.
    l1, l2, l3 = e
    a, b, d, f = np.sqrt([l1-l2, l2-l3, l3, 1-l1])
    c0, _, c2, c3, c4 = C
    pre = passive(c0, c4, a, f) @ passive(c2, c3, b, d)
    k = c0.T @ c2.T
    u = pulse(k-k.T, np.sqrt(1-l2), np.sqrt(l2)) @ pre
    check(u.T @ u, np.eye(32))
    check(u.T @ c0 @ u, a*c0+b*c2.T+d*c3.T+f*c4)
    state = u @ SINGLE @ adj(v)
    yes = (N0 @ state)[2*EVEN+1]
    no = (FLIP @ (np.eye(32)-N0) @ state)[2*EVEN+1]
    check(adj(yes) @ yes, effect)
    check(adj(no) @ no, I3-effect)
    check(yes.T @ J @ yes, 0.)
    check(no.T @ J @ no, 0.)
    return yes, no, (v*np.sqrt(1-e)) @ adj(v)


def instrument(maps):
    """Construct rather than postulate a binary Gaussian decision tree."""
    remainder = I3.copy()
    realized = []
    for target in maps:
        local = target @ np.linalg.pinv(remainder, rcond=1e-10)
        check(local @ remainder, target)
        yes, no, root = binary(adj(local) @ local)
        win = yes @ remainder
        realized.append(align(win, target) @ win)
        lose = no @ remainder
        next_frame = ANCHOR @ root @ remainder
        anchored = align(lose, next_frame) @ lose
        remainder = adj(ANCHOR) @ anchored
    check(sum(adj(m) @ m for m in realized) + adj(remainder) @ remainder, I3)
    return realized, remainder


def maps_for(rows):
    """Rows are the v_s without complex conjugation."""
    check(np.sum(abs(rows)**2, axis=0), np.ones(3))
    maps = []
    for a, b, d in rows:
        assert a*b*d == 0
        m = np.zeros((8, 3), complex)
        m[2:6] = T * np.array([a, b, d])
        if b != 0:
            m[0, 1] = m[7, 1] = b/2
        else:
            m[0, 0], m[7, 2] = a/2, -d/2
        maps.append(m)
    h, _, j = np.sum(abs(rows[rows[:, 1] == 0])**2, axis=0)
    # Compute the complementary sum directly to avoid subtractive cancellation.
    rest = np.sum(abs(rows[rows[:, 1] != 0, 0])**2)
    check(rest, 1-h)
    maps.append(np.outer(I8[0], I3[0])*np.sqrt(rest)/2)
    check(sum(adj(m) @ m for m in maps), np.diag([.5, 1., (1+j)/4]))
    norm_price = sum(np.linalg.norm(m, 2)**2 for m in maps)
    maps.append(np.outer(I8[7], I3[0])*np.sqrt(.5))
    maps.append(np.outer(I8[7], I3[2])*np.sqrt((3-j)/4))
    return maps, norm_price


def replay(rows):
    g = rows.T @ rows.conj()
    maps, price = maps_for(rows)
    actual, remaining = instrument(maps)
    check(remaining, 0.)
    for i, j in product(range(3), repeat=2):
        x = np.outer(I3[i], I3[j])
        out = sum(m @ x @ adj(m) for m in actual)
        check(out[2:6, 2:6], T @ (g*x) @ T.T)
        check(out[0, 0], (x[0, 0]+x[1, 1])/4)
        check(out[1, 1], 0.)
        check(out[6, 6], 0.)
        check(out[7, 7], (.5*x[0, 0]+.25*x[1, 1]+.75*x[2, 2]))
        check(np.trace(out), np.trace(x))
    return price


def generic(rng):
    """A noncommuting, nonscalar family, independent of the marker construction."""
    tall = rng.normal(size=(12, 3)) + 1j*rng.normal(size=(12, 3))
    iso = np.linalg.qr(tall)[0]
    maps = []
    for block in np.split(iso, 4):
        o = np.linalg.qr(rng.normal(size=(8, 8)))[0]
        if np.linalg.det(o) < 0:
            o[:, 0] *= -1
        maps.append(W @ o @ adj(W) @ ANCHOR @ block)
    a, b = [adj(m) @ m for m in maps[:2]]
    assert np.linalg.norm(a @ b-b @ a) > 1e-6
    actual, remainder = instrument(maps)
    check(remainder, 0.)
    for m, n in zip(actual, maps):
        check(m, n)


def main():
    rng = np.random.default_rng(282)
    check_lie_algebra()
    for eig in ([0., 0., 0.], [1., 1., 1.], [1., .5, 0.], [.8, .8, .8], [1., 1., 0.]):
        binary(np.diag(eig))
    print("28 Gaussian generators and five binary endpoints or degeneracies checked.")
    triangle = np.array([[1., 1., 0.], [1., 0., 1.], [0., 1., 1.]])/np.sqrt(2.)
    price = replay(triangle)
    check(price, 11/8)
    print("Equal off-diagonals 1/2, independent multiplier %.8f, adaptive multiplier 1." %
          (1/price))
    t = 1/np.sqrt(2.)
    balanced = np.array([[t, .5, 0.], [-t, .5, 0.], [0., .5, t], [0., .5, -t]])
    check(balanced.T @ balanced, I3)
    price = replay(balanced)
    check(price, 5/4)
    print("Identity markers, independent multiplier %.8f, adaptive multiplier 1." % (1/price))
    replay(np.eye(3))
    for omitted in range(3):
        pair = np.ones(3, complex)
        pair[omitted] = 0.
        replay(np.vstack((pair, I3[omitted])))
    for _ in range(48):
        rows = rng.normal(size=(6, 3)) + 1j*rng.normal(size=(6, 3))
        rows[np.arange(6), np.arange(6) % 3] = 0.
        rows /= np.linalg.norm(rows, axis=0)
        replay(rows)
    print("54 marker decompositions, nine complex input matrix units each, original rates verified.")
    for _ in range(12):
        generic(rng)
    print("12 additional trace-preserving trees with noncommuting input effects verified.")


if __name__ == "__main__":
    main()
