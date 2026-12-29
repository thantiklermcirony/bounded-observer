"""R403. Fixed ticks, retry instructions and a capped comparison.

Requires NumPy. Small matrix examples check implementation of the quantum
protocol and illustrate the classical inequality. Fraction arithmetic
certifies the score, resource and confidence bounds separately.
"""
from fractions import Fraction as Q
from math import factorial, pi, sqrt

import numpy as np


STATES = 16
ETA = Q(1, 6000)
HORIZON = 60000
CAP = 32
TRIALS = 640
THRESHOLD = Q(37, 100)
P_FLIP = {"F": Q(1, 2), "G": Q(3, 8)}


def exact_bounds():
    # The integer recurrence is 3^n times the signature c_n.
    integers = [1, -1]
    for n in range(2, 161):
        integers.append(-2*integers[-1]-9*integers[-2])
    assert all((a+1) % 3 == 0 for a in integers[1:])
    c = [Q(a, 3**n) for n, a in enumerate(integers)]
    assert all(abs(a) < 1 for a in c[1:])
    peak = max(c[1:STATES+1])
    assert c.index(peak) == 10 and peak == Q(57113, 59049)
    # Nonnegative square-root candidate, proved by squaring exactly.
    root = Q(241, 243)
    assert root > 0 and root**2 == (1+peak)/2
    g = 1-root
    q = 1-ETA
    D = q**(-STATES)-1
    classical_uncut = D/(D+g)
    # q^(-60) >= 1 + 60/5999 by the binomial expansion. Retain the
    # additional factor q corresponding to continuation at the last stop.
    block = 60
    assert HORIZON % block == 0
    assert q**(-block) > 1+block*(1/q-1)
    tail_upper = q/(1+block*(1/q-1))**(HORIZON//block)
    assert tail_upper < Q(1, 20000)
    classical_upper = classical_uncut+tail_upper
    survival = (1-(1-P_FLIP["F"])**CAP)*(1-(1-P_FLIP["G"])**CAP)
    a = 1-survival
    quantum_lower = Q(1, 2)-tail_upper-a*q/ETA
    assert classical_upper < Q(246, 1000)
    assert quantum_lower > Q(498, 1000)

    # Cross-check using an infinite *capped-round* series. cos(2 theta)
    # equals -7/9 and r includes survival. Omitting the tail can lower
    # this exact mean by at most the same rational geometric tail bound.
    r = q*survival
    two_theta = 2*c[1]**2-1
    assert two_theta == Q(-7, 9)
    discounted = ETA/2*(1/(1-r)+(1-r*two_theta)/(1-2*r*two_theta+r**2))
    assert discounted-tail_upper > quantum_lower

    margin = Q(124, 1000)
    assert THRESHOLD-classical_upper > margin
    assert quantum_lower-THRESHOLD > margin
    # The exponential dominates the degree-eight Taylor sum at x>0.
    x = TRIALS*margin**2/2
    lower_exp = sum(x**k/factorial(k) for k in range(9))
    assert x > 0 and 1/lower_exp < Q(8, 1000)
    worst = HORIZON*2*CAP
    uncapped_cost = q/ETA*(1/P_FLIP["F"]+1/P_FLIP["G"])
    assert worst == 3840000 and uncapped_cost < 28000
    assert CAP < 2**6 and HORIZON < 2**16
    print(f"Exact 16-state peak c_10 = {peak}, half-angle cosine {root}, gap {g}.")
    print("Rational tail < 1/20000, classical upper < 0.246, quantum lower > 0.498.")
    print("640 trials at threshold 0.37, each specified one-sided error < 0.008.")
    print(f"Attempts per trial, maximum {worst}, ideal mean at most {uncapped_cost}.")
    return c, survival, discounted, tail_upper


def near(x, y, tol=2e-11):
    np.testing.assert_allclose(x, y, rtol=0., atol=tol)


def adj(a):
    return a.conj().T


def instrument():
    # Compute four-tick amplitudes from the physical generator and projectors.
    # Each input and output sector of the first qubit has a two-dimensional
    # space for the unobserved second qubit.
    I = np.eye(2, dtype=complex)
    X = np.array([[0., 1.], [1., 0.]])
    Y = np.array([[0., -1j], [1j, 0.]])
    Z = np.diag([1., -1.])
    A = np.kron(Z, I)
    B = np.kron(I, Z)
    H = (np.kron(X, I)+np.kron(Z, X))/sqrt(2)
    I4 = np.eye(4, dtype=complex)
    near(H@H, I4)
    energies, vectors = np.linalg.eigh(H)
    U = [(vectors*np.exp(-1j*energies*n*pi/4))@adj(vectors) for n in range(5)]
    near(U[1], (I4-1j*H)/sqrt(2))
    near(U[4], -I4)
    for n, unitary in enumerate(U):
        # Columns and rows enumerate the initial and final sign pairs.
        p = np.cos(n*pi/4)**2
        expected = np.array([[p if i == j else (1-p)/2 if i ^ j in (1, 2) else 0.
                              for j in range(4)] for i in range(4)])
        near(abs(unitary)**2, expected)
    isometry = {1: I4[:, :2], -1: I4[:, 2:]}
    # In the physical basis the plane coordinates y,e correspond to Z,-rY.
    D = adj(U[2])@A@U[2]
    gamma_e = sqrt(2)*adj(U[1])@A@U[1]-(A+D)/sqrt(2)
    for r, V in isometry.items():
        near(adj(V)@B@V, Z)
        near(adj(V)@B@D@gamma_e@V, -r*Y)
    signals = {r: np.array([Z, -r*Y]) for r in (1, -1)}
    flip_axis = {"F": np.array([1., 0.]), "G": np.array([1., sqrt(2)])/sqrt(3)}
    channels = {}
    for label, mid in (("F", 2), ("G", 1)):
        u = flip_axis[label]
        reflection = I-2*np.outer(u, u)
        h = np.cos(mid*pi/4)**2
        p = float(P_FLIP[label])
        for r in (1, -1):
            for flip in (False, True):
                end = -r if flip else r
                channel = np.zeros((4, 4), dtype=complex)
                for m in (1, -1):
                    # Operator identity checks for arbitrary hidden states.
                    # The intermediate answer is summed incoherently.
                    mid_proj = (I4+m*A)/2
                    k = adj(isometry[end])@U[4-mid]@mid_proj@U[mid]@isometry[r]
                    prob = p/2 if flip else ((1+m*r*h)/2)**2
                    near(adj(k)@k, prob*I)
                    transform = reflection if flip else I
                    for j in (0, 1):
                        expected = sum(transform[j, i]*signals[r][i] for i in (0, 1))
                        near(adj(k)@signals[end][j]@k, prob*expected)
                    # Row-major vectorization of rho -> k rho k^dagger.
                    channel += np.kron(k, k.conj())
                channels[label, r, flip] = channel
                if not flip:
                    near(channel, (1-p)*I4)
    print("Two-qubit propagator, complete-read law and 16 Kraus branch checks passed.")
    return channels, signals


def capped_instruction(channels, label, r):
    success = channels[label, r, True]
    fail = channels[label, r, False]
    fail_path = np.eye(4, dtype=complex)
    total = np.zeros((4, 4), dtype=complex)
    p = float(P_FLIP[label])
    for j in range(CAP):
        branch = success@fail_path
        near(branch/(1-p)**j, success)
        total += branch
        fail_path = fail@fail_path
    near(fail_path/(1-p)**CAP, np.eye(4))
    near(total, (1-(1-p)**CAP)*success/p)
    return total


def round_check(channels, signals, c, survival, discounted, tail_upper):
    R = np.array([[-1., -2*sqrt(2)], [2*sqrt(2), -1.]])/3
    # Rows of observables acting on row-major vectorized density matrices.
    for r in (1, -1):
        read = np.array([a.T.ravel() for a in signals[r]])
        for first, second, rotation in (("F", "G", R), ("G", "F", R.T)):
            step = capped_instruction(channels, second, -r) @ capped_instruction(
                channels, first, r)
            near(read@step, float(survival)*rotation@read)
            near(np.eye(2).ravel()@step, float(survival)*np.eye(2).ravel())
        if r == 1:
            forward = capped_instruction(channels, "G", -r)@capped_instruction(
                channels, "F", r)
            initial = np.zeros((4, 2), dtype=complex)
            initial[0, 0] = initial[-1, 1] = 1
            sign_read = read[0]
    # Repeated matrix evolution with aborts kept as lost probability mass.
    # Check both initial B signs. The identical observable transformation
    # for each initial A sector was checked above in both directions.
    state = initial
    observed = np.empty((HORIZON+1, 2))
    for n in range(HORIZON+1):
        observed[n] = (sign_read@state).real * (1, -1)
        state = forward@state
    signature = np.empty(HORIZON+1)
    signature[:2] = [1., -1/3]
    for n in range(2, HORIZON+1):
        signature[n] = -2*signature[n-1]/3-signature[n-2]
    near(signature[:len(c)], np.array([float(v) for v in c]))
    n = np.arange(HORIZON+1)
    expected = signature*float(survival)**n
    near(observed[:, 0], expected, 5e-9)
    near(observed[:, 1], expected, 5e-9)
    scores = (float(ETA)*float(1-ETA)**n*signature)@observed
    r = float((1-ETA)*survival)
    z = (-1+2j*sqrt(2))/3

    def series(t):
        return (1-t**(HORIZON+1))/(1-t)

    finite = float(ETA)/2*(series(r)+series(r*z*z).real)
    near(scores, np.full(2, finite), 5e-9)
    assert float(discounted-tail_upper) < finite < float(discounted)
    print("Capped retry paths, forward and reverse rotations, both initial A signs passed.")
    print(f"All {HORIZON+1} stopping times, both initial B signs. Capped mean {finite:.8f}.")


def classical_examples(c, tail_upper):
    # These examples exercise the resolvent calculation independently of
    # the proof for arbitrary substochastic P.
    rng = np.random.default_rng(40316)
    z = (-1+2j*sqrt(2))/3
    eta = float(ETA)
    factor = (1-eta)/z
    count = 0
    for k in range(1, STATES+1):
        gap = 1-sqrt((1+float(max(c[1:k+1])))/2)
        D = float((1-ETA)**(-k)-1)
        bound = D/(D+gap)
        for j in range(12):
            P = rng.dirichlet(np.ones(k), k)
            if j % 3 == 0:
                P = np.roll(np.eye(k), 1, axis=1)
            elif j % 3 == 1:
                P *= rng.uniform(.6, 1., size=(k, 1))
            mu = rng.dirichlet(np.ones(k))
            b = rng.choice([-1., 1.], size=k)
            V = np.linalg.solve(np.eye(k)-factor*P, eta*b)
            finite = V-factor**(HORIZON+1)*(np.linalg.matrix_power(P, HORIZON+1)@V)
            assert np.max(abs(V)) <= bound+1e-11
            assert (mu@finite).real <= bound+float(tail_upper)+1e-11
            count += 1
    print(f"{count} classical examples passed, including cycles and missing row mass.")


if __name__ == "__main__":
    coefficients, keep, mean_with_retries, tail = exact_bounds()
    physical_channels, axes = instrument()
    round_check(physical_channels, axes, coefficients, keep, mean_with_retries, tail)
    classical_examples(coefficients, tail)
