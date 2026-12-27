"""R281. Exact quartic angle cost of the five R280 counts and middle block.

Model and result
----------------
Use exactly four spinless fermion modes in order A0 A1 B0 B1, even
parity. A branch starts Gaussian, permits arbitrary even Gaussian
unitaries (including pairing), and pays |theta| in radians for a pulse
exp(i theta n_f n_g) on two orthogonal modes, using principal angles.
Allow classical mixtures, no heralding, hidden modes, or correlated
quantum memory. A mixed Gaussian start can be refined into pure Gaussian
starts by diagonalizing the independent quasiparticle occupations. Both
the maximum branch cost and the mean cost below count the *sum* of
absolute angles within a branch.

Data are a for AA, b for BB, c for vacuum, d for full occupation, and a
positive four-by-four AB block R in row order. All have a common scale
T = a+b+c+d+tr R > 0. Divide by T for the prescribed four-mode ensemble.
For R=XX*, take the decreasing singular values s of X^T (Y tensor Y) X
where Y is Pauli Y. Put K=max(0,2 max(s)-sum(s))/2. Then

    h = 2 max(0, K - sqrt(a b) - sqrt(c d)) / T
    minimum worst cost = minimum mean cost = 2 asin(h).

One fixed product of two occupied orbitals, one fixed cross-pair phase
and a mixture of at most eight Gaussian output rotations suffice. Multiple
pulses do not reduce either cost. A bound on just the largest single
pulse with unlimited repetitions would be vacuous by subdivision.

This is a state synthesis result conditional on the specified model.
For subnormalized records the answer is for the normalized ensemble
only. It supplies no interaction estimate before an unknown selection,
no evidence that a particular pulse occurred and no claim of priority.

Primary ingredients
-------------------
Wootters, two-qubit spin flip and equalization by real rotations, Eqs.
(12)-(18), (23). https://arxiv.org/abs/quant-ph/9709029
Uhlmann, convex roofs for conjugations.
https://arxiv.org/abs/quant-ph/9909060
Oszmaniec, Gutt and Kus, four-mode fermionic concurrence, Gaussian
fidelity and Spin(8) orbits, Eqs. (4)-(6), (11)-(12).
https://arxiv.org/abs/1406.1577
Hebenstreit, Jozsa, Kraus, Strelchuk and Yoganathan, controlled-phase
normal form for pure four-mode states, supplementary Lemmas 4-5.
https://arxiv.org/abs/1905.08584
We combine those ingredients with a block completion and an angle budget.

1. Reduction to fixed data
--------------------------
Independently rotate the total occupations of A and B by the three cube
roots of unity and average. These free operations erase just the unseen
cross-sector blocks, giving D = diag(c,a,R,b,d). Any attainable completion
therefore yields D at unchanged cost and D itself is a completion. Use
coordinates x=(w,u,M00,M01,M10,M11,v,z) in this basis. The invariant is

    q(x) = x^T J x = 2(w z - u v + det M),   C(x)=|q(x)| / ||x||^2.

Here J is symmetric unitary, with the signs fixed by creation order.
The AB restriction is minus Y tensor Y. The 28 Majorana bilinears on
the even sector are anti-Hermitian and obey L^T J + J L = 0. Indeed J
is the restriction of the ordered product of the four real Majoranas
a_j+a_j^*. Its action complements occupations with sign
(-1)^(sum_j j n_j) for zero-based j. This product anticommutes with
the real Majoranas and commutes with the imaginary ones, so combining
it with complex conjugation negates every Majorana and preserves each
bilinear. Their trace inner products are 8 times identity,
since nontrivial products of two or four different Majoranas have zero
trace on even parity. In a unitary basis O with O^T J O = I they thus
span all real skew eight-by-eight matrices. Exponentiation gives SO(8).

In those coordinates rephase a unit vector so q=C is real nonnegative.
Its real and imaginary parts are orthogonal with squared lengths (1+C)/2
and (1-C)/2. Real rotations act transitively on such ordered frames,
including a zero imaginary part. Thus C alone labels pure rays up to a
Gaussian rotation. The vacuum has C=0, precisely the Gaussian orbit.

2. Pure cost
------------
The Fubini-Study distance to that orbit is asin(C)/2. A Gaussian vector
in the real frame has the form (e+i f)/sqrt(2) for orthonormal e,f.
Maximizing the real overlap after a phase choice aligns e and f with
the real and imaginary parts, giving squared overlap (1+sqrt(1-C^2))/2.
For Z_f=1-2 n_f the paid pulse equals, up to free phases,
exp(i theta Z_f Z_g / 4). This involution-generated rotation moves any
ray through distance at most |theta|/4 since its overlap magnitude is
at least cos(theta/4). The triangle inequality and invariance under free
rotations give total cost >= 2 asin(C). In particular a single pulse
on a Gaussian gives C <= |sin(theta/2)|.

For equality, put one particle in each pair in its balanced orbital.
The middle matrix is all ones divided by two. Phase A1 and B1 jointly,
changing only M11 to exp(i theta)/2. This has C=|sin(theta/2)|. Rotate
to the desired ray by the orbit result. For any larger prescribed single
angle up to pi, vary one input orbital from balanced to localized to
obtain every lower C as well.

3. An optimal ensemble with constant pure concurrence
-----------------------------------------------------
Write D=LL*. The singular values of L^T J L are the four s above plus
sqrt(ab) twice and sqrt(cd) twice, padding zeros. Takagi rotation of the
columns makes this symmetric matrix diagonal with entries lambda_i >= 0.
Every other ensemble of D follows from a support factor by a coisometry
of its columns (apply the left inverse on the support). Thus the sum of
absolute q over the subnormalized ensemble is at least

    max(0, 2 max(lambda) - sum(lambda)) = T h

by the triangle inequality and unit row norms. The paired side values
can never dominate alone. If h=0, close a polygon with side lengths
lambda_i. Multiply the columns by half-angle phases and mix by a real
normalized Hadamard of size eight. Each diagonal q is zero.

If h>0, multiply all but the largest column by i, giving columns V with
real signed diagonal q and sum T h. The real symmetric matrix
V^T J V - h Re(V* V) is traceless. Orthogonal rotations make its diagonal
zero. Mix two opposite diagonal signs until one vanishes, then keep that
column fixed and repeat on the traceless remainder. Each resulting
nonzero column has q = h times its squared norm. All rotations preserve
D. Thus the same phase on every branch suffices. Conversely the mean
of 2 asin(C) is at least 2 asin(h) by convexity and monotonicity, and
the worst branch costs at least the mean.

4. Stationarity changes the physical question
---------------------------------------------
D commutes with the R280 free energy H=N_A+3 N_B, so stationarity of
the final mixture alone does not change the answer. The synthesis can
use coherent intermediate states at different energies. If every free
branch starts in a Gaussian energy eigenstate and every operation must
commute with H, the positive unequal doublet energies exclude pairing
and inter-doublet mixing by the quadratic generators. Assume preparation
of the required eigenstate populations is available independently.
Restrict each pair phase to energy modes, allowing a cross-pair choice.
Only the AB sector needs payment. Its Gaussian pure inputs are products
and local rotations are free. With r=tr R>0 the minimum maximum is then
2 asin(2 K/r), and the minimum mean is r/T times that value. For r=0
both vanish. The same pure bound follows from the four-mode argument.
Balanced cross-pair phasing attains it by two-qubit Schmidt equivalence,
and Step 3 on the four-dimensional AB block gives constant 2 K/r.
If only same-doublet phases are allowed they act trivially on AB.
Starting from vacuum alone with strictly energy-preserving operations
cannot even supply the excited populations. A different choice of
reservoir, fixed-energy degeneracy or intermediate access needs a new
analysis. This script makes no extrapolation to such cases.
"""
import os
for key in ("OMP_NUM_THREADS", "MKL_NUM_THREADS", "OPENBLAS_NUM_THREADS"):
    os.environ[key] = "1"

from itertools import combinations
import numpy as np


def close(a, b, tol=2.e-9):
    np.testing.assert_allclose(a, b, rtol=0, atol=tol)


def star(x):
    return x.conj().T


J = np.diag([1., -1.]*2+[-1., 1.]*2)[:, ::-1]
Y = np.array([[0, -1j], [1j, 0]])
close(J[2:6, 2:6], -np.kron(Y, Y), 0.)
O = np.zeros((8, 8), complex)
for j in range(4):
    a, b = np.eye(8)[j], J[j]
    O[:, 2*j] = (a+b)/np.sqrt(2)
    O[:, 2*j+1] = 1j*(a-b)/np.sqrt(2)


def generators():
    close(star(O)@O, np.eye(8))
    close(O.T@J@O, np.eye(8))
    parity = [0, 3, 5, 9, 6, 10, 12, 15]
    gamma = []
    for bit in [1, 2, 4, 8]:
        a = np.zeros((16, 16))
        for i in range(16):
            if i & bit:
                a[i-bit, i] = (-1)**(i & (bit-1)).bit_count()
        gamma.extend([a+a.T, -1j*(a-a.T)])
    flip = gamma[0]@gamma[2]@gamma[4]@gamma[6]
    close(flip[np.ix_(parity, parity)], J, 0.)
    rows = []
    for g, h in combinations(gamma, 2):
        L = (g@h)[np.ix_(parity, parity)]
        close(star(L), -L, 0.)
        close(L.T@J+J@L, 0., 0.)
        close((star(O)@L@O).imag, 0.)
        rows.append(L.ravel())
    A = np.array(rows)
    close(A@star(A), 8*np.eye(28), 0.)


def factor(R):
    close(R, star(R))
    e, v = np.linalg.eigh(R)
    assert min(e) >= -1.e-12
    return v*np.sqrt(np.where(e > 2.e-14, e, 0.))


def cost(a, R, b, c, d):
    """Return h, minimum angle, and strict branch-stationary worst/mean."""
    assert min(a, b, c, d) >= 0
    r = np.trace(R).real
    T = a+b+c+d+r
    assert T > 0
    X = factor(R/T)
    s = np.linalg.svd(X.T@np.kron(Y, Y)@X, compute_uv=False)
    twoK = max(0., 2*s[0]-s.sum())
    h = max(0., twoK-2*(np.sqrt(a*b)+np.sqrt(c*d))/T)
    strict = twoK*T/r if r > 0 else 0.
    def angle(x):
        assert x <= 1+1.e-10
        return 2*np.arcsin(1. if x > 1-1.e-13 else x)
    return h, angle(h), angle(strict), (r/T)*angle(strict)


def takagi(B):
    # B v = lambda conjugate(v) on positive eigenvectors of the real lift.
    n = len(B)
    D = np.block([[B.real, -B.imag], [-B.imag, -B.real]])
    ev, w = np.linalg.eigh(D)
    good = np.flatnonzero(ev > 5.e-14)[::-1]
    V = w[:n, good]+1j*w[n:, good]
    Q = np.linalg.qr(V, mode="complete")[0]
    V = np.column_stack([V, Q[:, len(good):]])
    s = np.pad(ev[good], (0, n-len(good)))
    close(star(V)@V, np.eye(n))
    close(V.T@B@V, np.diag(s))
    return V, s


def polygon(s, target=0.):
    # Recover unit complex directions whose weighted sum is a given length.
    a, tail = s[0], s[1:]
    if len(tail) == 0 or a < 1.e-13:
        return np.ones(len(s), complex)
    if target < 1.e-13:
        return np.r_[-1., polygon(tail, a)]
    low = max(abs(target-a), 2*tail[0]-tail.sum())
    high = min(target+a, tail.sum())
    assert low <= high+2.e-12
    r = (low+high)/2
    if r < 1.e-13:
        return np.r_[1., polygon(tail, 0.)]
    cosine = (target**2+a*a-r*r)/(2*target*a)
    first = np.exp(1j*np.arccos(np.clip(cosine, -1, 1)))
    return np.r_[first, (target-a*first)/r*polygon(tail, r)]


def zero_diagonal(H):
    Q = np.eye(len(H))
    todo = list(range(len(H)))
    while len(todo) > 1:
        d = np.diag(H)
        i, j = max(todo, key=d.__getitem__), min(todo, key=d.__getitem__)
        a, b, c = d[i], H[i, j], d[j]
        if a <= 1.e-13 or c >= -1.e-13:
            break
        z = np.sqrt(b*b-a*c)
        t = (b+z)/(-c) if b >= 0 else a/(z-b)
        U = np.eye(len(H))
        U[np.ix_([i, j], [i, j])] = np.array([[1., -t], [t, 1.]])/np.hypot(1., t)
        H, Q = U.T@H@U, Q@U
        todo.remove(i)
    close(np.diag(H), 0.)
    return Q


def flat(D, form):
    """A column ensemble. Norms squared are the preparation probabilities."""
    T = np.trace(D).real
    if T == 0:
        return np.zeros_like(D), 0.
    X = factor(D/T)
    Q, s = takagi(X.T@form@X)
    excess = 2*s[0]-s.sum()
    h = max(0., excess)
    V = X@Q
    if excess > 0:
        V[:, 1:] *= 1j
        V = V@zero_diagonal((V.T@form@V-h*star(V)@V).real)
    else:
        phases = polygon(s)
        close(s@phases, 0.)
        H = np.ones((1, 1))
        while len(H) < len(s):
            H = np.kron(H, np.array([[1., 1.], [1., -1.]])/np.sqrt(2))
        V = (V*np.sqrt(phases))@H
    close(V@star(V), D/T)
    close(np.diag(V.T@form@V), h*np.sum(abs(V)**2, axis=0))
    return V*np.sqrt(T), h


def frame(x):
    # Fix a ray representative. Complete the ordered pair to a proper frame.
    y = star(O)@x
    q = y@y
    if abs(q) > 1.e-12:
        y *= np.exp(-.5j*np.angle(q))
    A = np.column_stack([y.real, y.imag])
    U, r = np.linalg.qr(A, mode="complete")
    U[:, :2] *= np.where(np.diag(r) >= 0., 1., -1.)
    U[:, -1] *= np.sign(np.linalg.det(U))
    return U


def synthesize(data):
    a, R, b, c, d = data
    h, angle, strict, _ = cost(*data)
    D = np.diag([c, a, 0., 0., 0., 0., b, d]).astype(complex)
    D[2:6, 2:6] = R
    V, full = flat(D, J)
    close(full, h)
    _, local = flat(R, J[2:6, 2:6])
    close(np.sin(strict/2), local)
    # One common input and one physical number-pair pulse.
    source = np.zeros(8, complex)
    source[2:6] = .5
    close(source@J@source, 0.)
    source[[5, 7]] *= np.exp(1j*angle)
    close(abs(source@J@source), h)
    F = frame(source)
    out = np.zeros_like(D)
    for col in V.T:
        w = np.vdot(col, col).real
        if w < 1.e-13*np.trace(D).real:
            continue
        target = col/np.sqrt(w)
        R0 = frame(target)@F.T
        close(np.linalg.det(R0), 1.)
        U = O@R0@star(O)
        close(star(U)@U, np.eye(8))
        close(U.T@J@U, J)
        got = U@source
        close(abs(np.vdot(got, target)), 1., 1.e-7)
        out += w*np.outer(got, got.conj())
    close(out, D, 1.e-7*max(1., np.trace(D).real))
    return h, angle, strict


def sequences(rng):
    # Test cumulative and per-step angle inequalities on coherent circuits.
    def distance(y):
        return .5*np.arcsin(min(1., abs(y@J@y)))
    for _ in range(100):
        x = np.eye(8, dtype=complex)[0]
        paid = 0.
        for _ in range(5):
            Q = np.linalg.qr(rng.normal(size=(8, 8)))[0]
            Q[:, -1] *= np.sign(np.linalg.det(Q))
            before = distance(x)
            x = O@Q@star(O)@x
            close(distance(x), before)
            theta = rng.uniform(-.7, .7)
            x[[5, 7]] *= np.exp(1j*theta)
            paid += abs(theta)
            assert 4*abs(distance(x)-before) <= abs(theta)+1.e-10
            assert 4*distance(x) <= paid+1.e-10
    print("100 five-pulse circuits obeyed the stepwise and cumulative angle bounds.")


def main():
    generators()
    print("28 independent quadratic generators preserve the signed form.")
    m = np.array([1., 0., 0., 1.])/np.sqrt(2)
    bell = np.outer(m, m)
    fixed = [
        ("Bell", (0., bell, 0., 0., 0.), 1.),
        ("paired", (0., bell/2, 0., .25, .25), 0.),
        ("ceiling", (.3, bell*.5, 0., .2, 0.), .5),
        ("two budgets", (.04, .84*bell, .04, .04, .04), .68),
        ("zero AB", (.3, np.zeros((4, 4)), .2, .4, .1), 0.),
        ("degenerate", (0., np.eye(4)/4, 0., 0., 0.), 0.)]
    print("case               residual     worst=mean     strict max    strict mean")
    for label, data, answer in fixed:
        h, angle, strict = synthesize(data)
        close(h, answer)
        print(f"{label:15s} {h:12.8f} {angle:14.8f} {strict:14.8f} {cost(*data)[3]:14.8f}")
    rng = np.random.default_rng(281)
    count = positive = 0
    for rank in range(1, 5):
        for _ in range(30):
            X = rng.normal(size=(4, rank))+1j*rng.normal(size=(4, rank))
            X /= np.linalg.norm(X)
            R = X@star(X)
            for scale in [0., .025, .4]:
                a, b, c, d = scale*rng.random(4)
                h, angle, strict = synthesize((a, R, b, c, d))
                assert angle <= strict+1.e-9
                positive += int(h > 1.e-10)
                count += 1
    print(f"{count} random ensembles reconstructed with one common pulse each. "
          f"{positive} positive costs.")
    sequences(rng)


if __name__ == "__main__":
    main()
