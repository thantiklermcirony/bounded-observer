"""Exact variable-length comparisons. Independent R277 calculation.

Assumptions
-----------
Start with one unit vector e. For each of p controls x, the q_x maps K_xa
satisfy sum_a K_xa^* K_xa = I. There are m = sum_x q_x letters. Appending
(x,a) to a word u gives v_{u(x,a)} = K_xa v_u. A comparison gives the
unnormalized complex <v_u,v_w> including the relative phase of the branches.
Count real and imaginary parts separately and a squared norm once. This is
an exact scalar oracle, not a shot count. The finite reachable dimension d
is not given to the procedures. Infinite rank need not terminate.

Two-arm algorithm
-----------------
Start with the empty word and its known norm. Process each independent
basis word j in discovery order, for every control. Project its q outputs
on the current k-word basis. Of the qk complex inner products, omit j
(numbering from 0). Isometry gives j linear equations against the previous
output tuples of this control, whose coordinates are known. These tuples
are independent because the inputs are. Solve at a nonsingular minor.

The sum of squared residuals equals the known input norm squared minus
the sum of squared projection lengths. Zero certifies the entire tuple,
even in a larger unknown ambient space. Otherwise test the first remaining
output norm, free if it is the last. If independent, add the word, query
its overlaps with the remaining outputs and update. Previously resolved
columns extend by zero. Stopping yields every map on the reachable space
with its inner product, hence all future comparisons. No division by a
possibly zero history probability is used.

A new basis word of index i has length at most i. Extensions have length
at most d, and a norm query requires positive residual trace so k<d then.
Every comparison has total word length at most 2d-1. Start with md^2 complex
projection slots. The isometry equations save p*d*(d-1)/2. Each novel
output when k words are known needs only k projection slots, saving d-k.
Summing gives another d*(d-1)/2. Every dependent output specifically tested
for its norm while residual trace is positive also saves at least one
projection slot, paying for that test. Thus real cost is at most

    (2m-p-1)d^2 + (p+1)d + (d-1 if m>p else 0).

Lower bound for adaptive real scalars
-------------------------------------
At least (2m-p-1)d^2 + 2d real answers are needed in the worst case, even
if the next comparison is chosen using all previous answers. This argument
allows any continuous real response smooth on each rank stratum for a fixed query.
It excludes an oracle returning arbitrary discontinuous encodings.

Indeed the space of reachable-rank <=d laws is compact. Realize all of
them on C^d by padding unused directions and take the Gram image of the
compact product of complex isometry frames. The Gram entries through
length d suffice by the preceding algorithm. The exact-rank r stratum
is the open cyclic part of the product of frames C^r -> C^(q_x*r),
modulo simultaneous changes of basis fixing e. The U(r-1) action is
free by cyclicity. The coordinates are smooth locally by choosing r
independent word states including e, orthonormalizing, and using Gram
entries to read every compressed map. Thus distinct orbits give distinct
laws, and the rank-r dimension is

    D_r = (2m-p)r^2 - (r-1)^2.

The top stratum is nonempty (a cyclic shift suffices), and the lower
strata have codimension at least two. Against any strategy, fix answers
one by one at regular values on every surviving stratum, attained on the
top stratum. Such values exist by Sard's theorem whenever the next scalar
varies on a connected top component. Each cut then drops dimensions by
one. The common fiber stays compact because the Gram comparisons are
continuous on the compact union, including across ranks. If a scalar is
constant on a top component, spend that answer there without lowering
dimension. The remaining budget out of D_d cannot then isolate a point,
since subsequent smooth scalar cuts can each be chosen to lose at most
one dimension on a nonempty open patch. Otherwise after D_d-1 cuts all
lower strata are empty. The remaining nonempty compact smooth 1-manifold
without boundary contains a circle, on which the final continuous scalar
cannot be injective. This proves D_d+1. Smoothness of the strategy in its
previous answers is unnecessary. Continuity of each fixed response across
ranks is required. The result is sharp to leading order for fixed alphabet.

Pure returns
------------
If q_x=1 for all x, even the more restrictive <e,v_w> suffices with at
most p*d^2 complex queries of length <=2d-1. Keep two word bases of the
same k-space S, one forward and one adjoint, with lengths <=k-1. Choose
one generator U, saturate S by U, then switch. In this pass extend only
the previously unprocessed forward columns of U in breadth-first order.
For a candidate U^j f_i obtain its overlaps with S from k returns using
the original adjoint basis. Against an earlier added U^l f_h cancel
equal powers and use the already queried moment of order j-l, or the
known input Gram if j=l. Every lower power needed was traversed on that
same tower. Candidate norm is one. Append independent words only.

If the pass adds r dimensions, the enlarged space is invariant under U,
so the isometry is unitary there. It is the smallest such space containing
S. The span generated backward from S is the same, since in finite
dimension backward invariance under that unitary implies forward
invariance. It takes at most r backward layers to fill it. Choose the
extended adjoint basis in this known coordinate system. Each forward
column is processed once per generator. A candidate has length <=k+r
and the original adjoint words have length <=k-1, giving the stated bound.
For a single isometry only the d first positive moments are needed by
equal-power cancellation. The lower bound gives exactly 2d real scalars.

Sharp examples
--------------
With two outcomes shift forward on the path by outcome 0 until the last
site, then stay there by outcome 1 with phase +/-1. Isometry holds. A
phase first appears after d letters and cannot interfere with a word
shorter than d-1. A comparison at (d-1,d) distinguishes. For d>1 every
nonempty pure return is zero and even all isolated norms agree forever.

With two unitary controls swap disjoint alternating edges on the path.
Give the control idle at the far end a phase +/-1 there. Any interfering
pair traverses a closed path from the first site to the far end and back,
plus the phase step. The shortest total is 2d-1, achieved both by one
return and by splitting the trip at the phase step. Thus the two-arm
horizon d and total 2d-1 are both sharp. Extra controls may be identities
and unused outcomes zero. For the exceptional single isometry a signed
d-cycle hides the sign until the dth return, the sharp total there.

The numerical checks use floating point on selected examples only.
The exact tests above have no uniform finite-precision rank guarantee.
"""
import os
for key in ("OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "OMP_NUM_THREADS"):
    os.environ[key] = "1"

import numpy as np

TOL = 1.e-8


def pad(v, k):
    return np.pad(v, (0, k-len(v)))


def extend(G, q, norm):
    return np.block([[G, q[:, None]], [q.conj()[None, :], np.array([[norm]])]])


def pivots(A):
    # Independent columns by pivoted Gram-Schmidt.
    M, keep = A.copy(), []
    for _ in range(len(M)):
        j = int(np.argmax(np.linalg.norm(M, axis=0)))
        u = M[:, j]/np.linalg.norm(M[:, j])
        M -= np.outer(u, u.conj() @ M)
        keep.append(j)
    return keep


def two_arms(widths, ask):
    words, G, action = [()], np.ones((1, 1), complex), {}
    for j, b in enumerate(words):  # Newly appended words join the queue.
        for x, q in enumerate(widths):
            k = len(words)
            candidates = [b+((x, a),) for a in range(q)]
            A = np.array([[pad(action[i, x, a], k).conj() for a in range(q)]
                          for i in range(j)], complex).reshape(j, k*q)
            omit = pivots(A)
            vals = np.array([0 if t in omit else ask(words[t % k], candidates[t//k])
                             for t in range(k*q)], complex)
            if j:
                vals[omit] = np.linalg.solve(A[:, omit], G[:j, j]-A @ vals)
            H = list(vals.reshape(q, k))
            budget = G[j, j].real
            for a, w in enumerate(candidates):
                coord = np.linalg.solve(G, np.array(H[a:]).T)
                lengths = np.sum(np.array(H[a:]).conj().T*coord, axis=0).real
                residue = budget-lengths.sum()
                assert residue > -TOL
                if residue < TOL:
                    for r in range(a, q):
                        action[j, x, r] = coord[:, r-a]
                    break
                norm = ask(w, w).real if a < q-1 else budget
                budget -= norm
                assert norm >= lengths[0]-TOL
                if norm-lengths[0] < TOL:
                    action[j, x, a] = coord[:, 0]
                    continue
                words.append(w)
                G = extend(G, H[a], norm)
                action[j, x, a] = np.eye(len(words), dtype=complex)[-1]
                for r in range(a+1, q):
                    H[r] = np.append(H[r], ask(w, candidates[r]))
    return words, G, action


def pure_returns(p, ask):
    F, B, G, D, action = [()], [()], np.ones((1, 1), complex), np.eye(1), {}
    while True:
        x = next((x for x in range(p) if any((i, x, 0) not in action
                                             for i in range(len(F)))), None)
        if x is None:
            return F, G, action
        k, letter = len(F), ((x, 0),)
        queue = [(i, i, 1) for i in range(k) if (i, x, 0) not in action]
        towers, moments = [], {}
        for parent, i, j in queue:
            w = F[parent]+letter
            h = np.array([ask((), w+b) for b in B])
            base = np.linalg.solve(D.conj().T, h)
            moments[i, j] = base
            overlaps = [G[t, i] if l == j else moments[i, j-l][t] for t, l in towers]
            col = np.append(base, overlaps)
            coord = np.linalg.solve(G, col)
            residue = 1-np.vdot(col, coord).real
            assert residue > -TOL
            if residue > TOL:
                queue.append((len(F), i, j+1))
                towers.append((i, j))
                F.append(w)
                G = extend(G, col, 1.)
                coord = np.eye(len(F), dtype=complex)[-1]
            action[parent, x, 0] = coord
        s = len(F)
        if s == k:
            continue
        U = np.column_stack([pad(action[i, x, 0], s) for i in range(s)])
        D = power = np.pad(D, ((0, s-k), (0, 0)))
        for j in range(1, s-k+1):
            power = np.linalg.solve(U, power)
            for i in range(k):
                trial = np.column_stack([D, power[:, i]])
                if np.linalg.matrix_rank(trial, tol=TOL) > len(B):
                    B.append(letter*j+B[i])
                    D = trial
            if len(B) == s:
                break
        assert len(B) == s and max(map(len, B)) <= s-1


class Simulator:
    def __init__(self, controls):
        self.maps = controls
        self.ket = {(): np.eye(len(controls[0][0]), dtype=complex)[:, 0]}
        self.requests = []

    def state(self, w):
        if w not in self.ket:
            x, a = w[-1]
            self.ket[w] = self.maps[x][a] @ self.state(w[:-1])
        return self.ket[w]

    def ask(self, u, w):
        self.requests.append((len(u), len(w), 1 if u == w else 2))
        return np.vdot(self.state(u), self.state(w))


def random_maps(d, widths, rng):
    out = []
    for q in widths:
        z = rng.normal(size=(2, d*q, d))
        out.append(list(np.split(np.linalg.qr(z[0]+1j*z[1])[0], q)))
    return out


def terminal(d, sign):
    return [[np.eye(d, k=-1), np.diag([0.]*(d-1)+[sign])]]


def staggered(d, sign):
    pair = [np.eye(d), np.eye(d)]
    for j in range(d-1):
        pair[j % 2][[j, j+1]] = pair[j % 2][[j+1, j]]
    pair[(d-1) % 2][-1, -1] = sign
    return [[u] for u in pair]


def cycle(d, sign):
    U = np.eye(d, k=-1)
    U[0, -1] = sign
    return [[U]]


def indistinguishable(model, d):
    # Compare every pair strictly below the threshold and check attainment.
    arms = [Simulator(model(d, s)) for s in [1., -1.]]
    letters = [(x, a) for x, gate in enumerate(arms[0].maps) for a in range(len(gate))]
    limit = d if model is cycle else 2*d-1
    levels = [[()]]
    for _ in range(limit):
        levels.append([w+(l,) for w in levels[-1] for l in letters])
    states = [[np.stack([sim.state(w) for w in level]) for level in levels]
              for sim in arms]
    for i in range(limit+1):
        for j in range(limit+1-i):
            G, H = [V[i].conj() @ V[j].T for V in states]
            if i+j < limit or (i == 0 and model is terminal and d > 1):
                assert np.array_equal(G, H)
            if (i, j) == ((0, d) if model is cycle else (d-1, d)):
                assert np.max(abs(G-H)) == 2
            if model is staggered and (i, j) == (0, limit):
                assert np.max(abs(G-H)) == 2


def run(name, controls, d):
    widths = list(map(len, controls))
    m, p = sum(widths), len(widths)
    lo = (2*m-p-1)*d*d + 2*d
    hi = (2*m-p-1)*d*d + (p+1)*d + (d-1 if m > p else 0)
    costs = []
    for returns in ([False, True] if m == p else [False]):
        sim = Simulator(controls)
        B, G, M = pure_returns(p, sim.ask) if returns else two_arms(widths, sim.ask)
        assert len(B) == d
        basis = np.column_stack([sim.state(b) for b in B])
        np.testing.assert_allclose(G, basis.conj().T @ basis, atol=1.e-8)
        for x, gate in enumerate(controls):
            for a, K in enumerate(gate):
                T = np.column_stack([pad(M[i, x, a], d) for i in range(d)])
                np.testing.assert_allclose(K @ basis, basis @ T, atol=1.e-7)
        longest = max(max(u, v) for u, v, _ in sim.requests)
        total = max(u+v for u, v, _ in sim.requests)
        assert total <= (d if m == 1 else 2*d-1)
        if returns:
            assert all(u == 0 for u, _, _ in sim.requests)
            assert len(sim.requests) <= p*d*d
            costs.append(str(len(sim.requests)))
        else:
            real = sum(r for _, _, r in sim.requests)
            assert longest <= d and real <= hi
            costs.extend(map(str, [real, longest, total]))
    print(f"{name:13s} {d:2d} {lo:4d} {hi:4d} " + " ".join(s.rjust(4) for s in costs))


def main():
    rng = np.random.default_rng(277)
    for model in [cycle, terminal, staggered]:
        for d in range(1, 6):
            indistinguishable(model, d)
    print("Exhaustive shorter-pair and threshold checks passed for ranks 1 through 5.")
    print("lo and hi bound worst-case real queries. Last column counts complex returns.")
    print("model          d   lo   hi real  arm  sum  ret")
    for d in [1, 4, 7]:
        run("cycle", cycle(d, -1.), d)
        run("terminal", terminal(d, -1.), d)
        run("staggered", staggered(d, -1.), d)
        run("unitaries", random_maps(d, [1, 1, 1], rng), d)
        run("branching", random_maps(d, [3, 1, 2], rng), d)
    run("zero first", [[np.zeros((5, 5)), *terminal(5, -1.)[0]]], 5)
    run("dark sector", [[np.kron(u, np.eye(2))] for u, in staggered(5, -1.)], 5)
    print("All reconstructed transitions matched on every reachable basis vector.")


if __name__ == "__main__":
    main()
