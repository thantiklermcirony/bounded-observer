"""R278. A shared carrier, an outside record and the order of operations.

X is an isometry from the source into B D R H. The newest qubit B is
separate from accessible A = D R. H is inaccessible. P is the Bell
projector Phi+ on B D. A mirror qubit on A has anticommuting Hermitian
unitaries N_X,N_Z. Its Bell projector Q on B and this algebra is
    (I + X_B N_X)(I + Z_B N_Z)/4.
Subscripts distinguish the Pauli X_B from the source map X. Assume on
every unit code vector psi that ||P psi|| >= cos(a), ||Q psi|| >= cos(b)
for 0 <= a,b <= pi/2. Put delta = max(0, pi/2 - 2a - 2b).

FIRST RESULT. A later Bell test, with an exact mirror on skip.

Suppose X is fixed and Q X = X. Write P_i for the four early Bell
projectors, F_i = X* P_i X, Y = [P_0 X ... P_3 X] and K = Y* Q Y.
This is the full Gram of the late yes amplitudes with early labels
kept. Skip is the sum of these input columns before the late test.
Since X X* <= Q <= I, the universal constraints are
    [F_i F_j]_(ij) <= K <= diag(F_i).
They are EXACTLY sufficient as an existence result for a true qubit
mirror. For any positive F_i summing to I there is ONE fixed X with
that early data, and for every K in this interval one mirror algebra
on the same A giving K. The late test needs no access to an early
pointer. This claims no such freedom for an arbitrary preassigned X.

Factor F_i = W_i* W_i with each W_i onto R_i of dimension rank(F_i).
Let R be their direct sum, W the vertical stack of W_i, S the block
diagonal of W_i. W is isometric, S is onto, and T = W W* is a projector.
The interval is S* T S <= K <= S* S. K kills ker S by positivity.
Hence M = (S^+)* K S^+ satisfies T <= M <= I and S* M S = K.
Here S^+ is the right Moore-Penrose inverse. Use A = D tensor R and
trivial H, or an excluded spectator in a fixed state. Let C on A apply
Pauli sigma_i to D in sector R_i, where (I tensor sigma_i)Phi labels
the early outcome i. Choose X = C (Phi tensor W). Then
    P_i X = C (Phi tensor the i-th sector of W), Y = C (Phi tensor S).
Identities on B are implicit. Define the accessible unitary
    U = I_D tensor sqrt(M) + i Z_D tensor sqrt(I-M).
Its square-root factors commute. Conjugate the entire D algebra by
C U. The resulting Bell test Q = C U P U* C* fixes X, since M W = W.
Compression of U to Phi gives sqrt(M) by the zero mean of Z_D, so
Y* Q Y = S* M S = K. The no Gram is diag(F_i)-K. Skip and the coherent
cross terms follow by summation, and an external reference just tensors
each map with its identity. The endpoints include M=T and M=I.

With a tolerance e on ||(I-Q)X||, replace the lower bound on K by
    K >= 0,   J* K J >= (1-e^2) I,   J v = (v,v,v,v).
These are necessary since X=Y J, and sufficient since every K between
zero and diag(F_i) still gives a positive contraction M and a unitary U.
The skip check follows by summation without using M W = W. At e=0,
W* M W = I forces M W = W and hence recovers the original lower bound.

If the mirror is confined to D alone, exact skip forces X to be the
fixed rotated Bell vector tensored with an isometry on spectators.
Consequently F_i = p_i I and K_ij = p_i p_j I. A controlled flag in A
is a substantive change in access. The constructed flag is part of the
preparation and is distinct from the outside measurement pointer.

SECOND RESULT. Moving a mirror action across an early measurement.

What is tested. V coherently records either the binary P test or the
four Bell labels in orthogonal pointer states. A choice bit controls
skip versus V. A later unitary L acts on A, identically on both
choices and without touching the pointer. N = N_Z. We ask whether L
can represent N AS IF N HAD PRECEDED the reader on both branches.
Let e0 = ||(L-N)X|| and e1 = ||((L tensor I_pointer)V - V N) X||.
The error on coherent choices, including external references, is
max(e0,e1), since the error map is block diagonal. Norms of maps are
operator norms. There is no assumption of reversed time in a real
experiment. A genuine later action is always allowed and may give a
different joint history. Discarding the pointer changes the question.

Bounds. The following inequalities are sharp over the specified class,
including examples with arbitrary source dimension. They bound a single
mirror generator. They do not assert simultaneous saturation for all axes.

1. Commutation with an early Pauli. For every unit code vector,
       ||[N,X_D] psi|| >= 2 sin(delta).
   Indeed Z_B N and X_B X_D are reflections moving psi through real
   sphere angles at most 2b and 2a. Their anticommutator is
   Z_B X_B [N,X_D], with expectation at least 2 cos(2a+2b) when
   delta > 0. Even a relative sign can matter with coherent skip.

2. For either pointer, any recovery that preserves its label weights
   has e1 >= 2 sin(delta/2). For delta > 0 put g = a + 2b. N psi lies
   within angle 2b of Z_B psi. The latter has P component at most sin(a)
   since Z_B P Z_B is orthogonal to P. Thus ||P N psi|| <= sin(g).
   The pass probability difference between the two orders is at least
   cos(a)^2 - sin(g)^2 = cos(2b) sin(delta). The two unit vectors of
   pass/fail amplitudes have angle at least delta. Cauchy-Schwarz on
   each pointer sector gives the stated amplitude bound, even for
   recovery controlled by the recorded label. The bound is also the
   sharp minimum possible max(e0,e1) over the model class and late L.

3. For a pointer-blind common L and the binary test, if e0 <= u <= 2,
       e1^2 >= 2 - 2 cos(delta) cos(max(0, delta - 2 asin(u/2))).
   In particular exact skip forces e1 >= sqrt(2) sin(delta). Taking
   L=N then gives ||[N,P] psi|| >= sin(delta) on every code vector.
   To prove it, take S = 2P-I. The squared error on psi is the mean of
   ||L psi-N psi||^2 and ||L S psi-S N psi||^2 by a pointer basis change.
   The source vectors psi,S psi have angle <= 2a. The targets N psi,
   S N psi have angle >= pi-2g. If x is the first alignment angle the
   second is >= 2 delta-x. For x <= delta this gives the bound by
   summing cosines. For larger x use item 2. The reasoning uses real
   sphere angles, with inner product Re <v,w>, and is pointwise.

4. Exact skip forces the same sqrt(2) sin(delta) for four labels. In
   the Fourier basis of the pointer, the squared error is the mean of
   ||L S_i psi - S_i N psi||^2 for S_i = I, X_B X_D, Z_B Z_D and the
   product of the last two. For the two stabilizers anticommuting with
   Z_B the source angle is <= 2a and the target angle >= pi-2g.
   Each of these two terms is >= 4 sin(delta)^2. The two other terms
   are nonnegative. Only the endpoints of item 3 are claimed here.

Sharp family. Use a flag qubit R. In its X basis write
    psi = cos(a) Phi+ |+> + sin(a) Phi- |->,
    N_X = X_D X_R,  N = cos(t) Z_D X_R + sin(t) Z_R,  t = 2(a+b).
Take a+b <= pi/4. These are exact qubit generators. Bell probabilities
are cos(a)^2 and cos(b)^2. N psi = cos(g) Phi- |+> + sin(g) Phi+ |->.
Choose L by replacing t with t+x, 0 <= x <= delta. Directly e0 is
2 sin(x/2) and e1^2 = 2 - 2 sin(t) sin(t+x) for both pointers.
The choices x=0 and x=delta attain the exact-skip and minimax bounds.
The Pauli commutator also attains item 1. For a+b > pi/4 reduce the
angles to sum to pi/4, consistent with the lower bounds on success.
Tensor an arbitrary source through untouched registers for the same
construction on a whole code. Every unit input then gives the same
errors, including inputs entangled with an external reference.

Strictly the same D. If the mirror acts on D alone, its three Pauli
generators N_i are a rotated traceless Pauli frame. Then P N_i P = 0.
Writing p = ||P psi||^2, p_i = ||P N_i psi||^2, the four projectors
P, N_i P N_i are mutually orthogonal and sum to I. Consequently
    ||[N_i,P] psi||^2 = p + p_i,   mean_i (p+p_i) = (1+2p)/3.
For L=N_i and a four-label measurement all four diagonal blocks of N_i
vanish, giving e1 = sqrt(2) on EVERY input, independent of p. An exact
Bell pair with N_i on D and arbitrary logical spectators simultaneously
passes the skip and ordinary early Bell check with certainty. Applying
N_i afterwards keeps the pointer truthful about the earlier moment.
The obstruction is to moving that action across the record.
"""

from math import cos, pi, sin, sqrt

import numpy as np


def tensor(*parts):
    result = np.array([1.])
    for part in parts:
        result = np.kron(result, part)
    return result


def adj(a):
    return a.conj().T


def op(a):
    return np.linalg.norm(a, 2)


def projector(v):
    return np.outer(v, v.conj())


def check(a, b):
    np.testing.assert_allclose(a, b, atol=2e-12, rtol=2e-12)


def psqrt(a):
    eig, u = np.linalg.eigh((a + adj(a)) / 2)
    assert min(eig) > -1e-11
    # Numerical null space in the deliberately singular finite examples.
    return (u * np.sqrt(np.where(eig < 1e-12, 0., eig))) @ adj(u)


I = np.eye(2)
X = np.array([[0., 1.], [1., 0.]])
Z = np.diag([1., -1.])
Y = 1j * X @ Z
eye = np.eye(8)
xb, zb = tensor(X, I, I), tensor(Z, I, I)
xd, zd = tensor(I, X, I), tensor(I, Z, I)
xr, zr = tensor(I, I, X), tensor(I, I, Z)
plus, minus = np.array([1., 1.]) / sqrt(2), np.array([1., -1.]) / sqrt(2)
phi = np.array([1., 0., 0., 1.]) / sqrt(2)
bells = [tensor(projector(tensor(I, m) @ phi), I) for m in (I, X, Y, Z)]
P = bells[0]


def interval_examples():
    """Choose arbitrary admissible interior Grams first, then recover a mirror."""
    rng = np.random.default_rng(27801)
    d = 3
    ranks = [3, 2, 2, 1]
    r = sum(ranks)

    def unitary(n):
        a = rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n))
        return np.linalg.qr(a)[0]

    w = unitary(r)[:, :d]
    t = w @ adj(w)
    s = np.zeros((r, 4 * d), complex)
    c = np.zeros((2 * r, 2 * r), complex)
    labels, effects = [], []
    start = 0
    for j, (rank, m) in enumerate(zip(ranks, (I, X, Y, Z))):
        rows = slice(start, start + rank)
        start += rank
        s[rows, j * d:(j + 1) * d] = w[rows]
        c += tensor(m, np.diag(np.eye(r)[rows].sum(axis=0)))
        labels.append(tensor(projector(tensor(I, m) @ phi), np.eye(r)))
        effects.append(adj(w[rows]) @ w[rows])
    assert op(effects[0] @ effects[1] - effects[1] @ effects[0]) > 1e-3
    check(sum(effects), np.eye(d))
    check(adj(c) @ c, np.eye(2 * r))
    code = tensor(I, c) @ tensor(phi[:, None], w)
    check(adj(code) @ code, np.eye(d))
    columns = np.hstack([p @ code for p in labels])
    check(columns, tensor(I, c) @ tensor(phi[:, None], s))
    low = np.block([[fi @ fj for fj in effects] for fi in effects])
    high = adj(columns) @ columns
    check(low, adj(s) @ t @ s)
    check(high, adj(s) @ s)
    gap = psqrt(high - low)
    candidates = [low, high]
    for _ in range(12):
        u = unitary(4 * d)
        contraction = (u * np.linspace(.05, .95, 4 * d)) @ adj(u)
        candidates.append(low + gap @ contraction @ gap)
    sinv = np.linalg.pinv(s)
    candidates.extend([.9 * low, .7 * high])
    print("One fixed code, ranks 3 2 2 1, two endpoints, 12 interiors and two relaxed tests")
    for j, target in enumerate(candidates):
        m = adj(sinv) @ target @ sinv
        check(adj(s) @ m @ s, target)
        if j < 14:
            check(m @ w, w)
        u = tensor(I, psqrt(m)) + 1j * tensor(Z, psqrt(np.eye(r) - m))
        rotation = c @ u
        check(adj(rotation) @ rotation, np.eye(2 * r))
        nx = tensor(I, rotation @ tensor(X, np.eye(r)) @ adj(rotation))
        nz = tensor(I, rotation @ tensor(Z, np.eye(r)) @ adj(rotation))
        q = ((np.eye(4 * r) + tensor(X, np.eye(2 * r)) @ nx)
             @ (np.eye(4 * r) + tensor(Z, np.eye(2 * r)) @ nz)) / 4
        check(q @ q, q)
        if j < 14:
            check(q @ code, code)
        else:
            check(op(code - q @ code)**2, (.1, .3)[j - 14])
        joint = np.hstack((code, columns))
        yes = q @ joint
        no = joint - yes
        add_skip = np.hstack((np.vstack([np.eye(d)] * 4), np.eye(4 * d)))
        check(adj(yes) @ yes, adj(add_skip) @ target @ add_skip)
        check(adj(no) @ no, adj(add_skip) @ (high - target) @ add_skip)
        if j < 3:
            print("  %-8s  late yes weight for mixed source %.7f" %
                  (("lower", "upper", "interior")[j], np.trace(target).real / d))


def record_error(code, n, late, labels):
    """Stack the coherent pointer sectors, keeping the amplitudes."""
    v = np.vstack(labels)
    after = np.kron(np.eye(len(labels)), late)
    return (after @ v - v @ n) @ code


def sharp_case(a, b, fraction):
    t = 2 * (a + b)
    delta = pi / 2 - t
    assert delta >= -1e-14
    x = fraction * delta
    psi = cos(a) * tensor(phi, plus) + sin(a) * zb @ tensor(phi, minus)
    code = psi[:, None]
    nx = xd @ xr
    n = cos(t) * zd @ xr + sin(t) * zr
    late = cos(t + x) * zd @ xr + sin(t + x) * zr
    check(n @ n, eye)
    check(nx @ n + n @ nx, np.zeros_like(n))
    q = (eye + xb @ nx) @ (eye + zb @ n) / 4
    check(q @ q, q)
    check(op(P @ code), cos(a))
    check(op(q @ code), cos(b))
    check(op(P @ n @ code), sin(a + 2 * b))
    check(op((n @ xd - xd @ n) @ code), 2 * sin(delta))
    check(op((n @ P - P @ n) @ code), sin(delta))
    skip = (late - n) @ code
    check(op(skip), 2 * sin(x / 2))
    errors = []
    for labels in ([P, eye - P], bells):
        measured = record_error(code, n, late, labels)
        check(op(measured)**2, 2 - 2 * sin(t) * sin(t + x))
        # Store the choice coherently and carry a two-dimensional logical input.
        padding = np.zeros((len(measured) - len(skip), 1))
        joint = np.column_stack((np.vstack((skip, padding, np.zeros_like(measured))),
                                 np.vstack((np.zeros_like(measured), measured))))
        check(op(np.kron(joint, I)), max(op(skip), op(measured)))
        errors.append(op(measured))
    if fraction == 1:
        check(max(op(skip), *errors), 2 * sin(delta / 2))
    return op(skip), *errors


def strict_carrier():
    """A single decoded qubit. No reliance on a particular input."""
    direction = (X + Y + Z) / sqrt(3)
    angle = .35
    u = cos(angle) * I - 1j * sin(angle) * direction
    code = tensor(tensor(I, u) @ phi, minus)[:, None]
    p = op(P @ code)**2
    for m in (X, Y, Z):
        n = tensor(I, u @ m @ adj(u), I)
        check(op((n @ P - P @ n) @ code)**2, (1 + 2 * p) / 3)
        error = record_error(eye, n, n, bells)
        check(adj(error) @ error, 2 * eye)
    exact = tensor(phi, plus)[:, None]
    check(op(P @ exact), 1.)
    check(op(P @ zd @ exact), 0.)
    print("D alone, four labels, all inputs, exact mirror order error %.7f" % sqrt(2))


def rotated_tests():
    """Test inequalities on complex codes with nonoptimal recoveries."""
    rng = np.random.default_rng(278)
    base = np.column_stack((tensor(phi, plus), tensor(phi, minus)))

    def rotation(scale):
        r = rng.normal(size=(4, 4)) + 1j * rng.normal(size=(4, 4))
        _, u = np.linalg.eigh(r + adj(r))
        return tensor(I, (u * np.exp(1j * scale * rng.uniform(-1, 1, 4))) @ adj(u))

    def worst_angle(project, code):
        v = np.linalg.svd(project @ code, compute_uv=False)[-1]
        return np.arccos(np.clip(v, 0, 1))

    count = 0
    for _ in range(80):
        w, r = rotation(.3), rotation(.24)
        code = w @ base
        n = r @ zd @ adj(r)
        q = r @ P @ adj(r)
        a, b = worst_angle(P, code), worst_angle(q, code)
        delta = max(0., pi / 2 - 2 * (a + b))
        count += int(delta > 0)
        for test, scale in ((xd, 2), (P, 1)):
            values = np.linalg.svd((n @ test - test @ n) @ code, compute_uv=False)
            assert values[-1] >= scale * sin(delta) - 1e-10
        for late in (n, rotation(.4) @ n, rotation(2.)):
            skip = op((late - n) @ code)
            angle = 2 * np.arcsin(min(1., skip / 2))
            err = op(record_error(code, n, late, [P, eye - P]))
            assert err**2 >= 2 - 2 * cos(delta) * cos(max(0., delta - angle)) - 1e-10
            full = op(record_error(code, n, late, bells))
            assert full >= 2 * sin(delta / 2) - 1e-10
            if late is n:
                assert full >= sqrt(2) * sin(delta) - 1e-10
    assert count > 60
    print("Complex two-column codes with positive bounds %d of 80" % count)


if __name__ == "__main__":
    interval_examples()
    print("Angles in radians. Errors are amplitude norms")
    print("     a       b    fraction      skip       binary     four labels")
    for alpha, beta in ((0., 0.), (.15, .05), (.1, .25), (pi/8, pi/8)):
        for fraction in (0., .5, 1.):
            print("%7.4f %7.4f %8.1f     %.7f   %.7f   %.7f" %
                  (alpha, beta, fraction, *sharp_case(alpha, beta, fraction)))
    strict_carrier()
    rotated_tests()
