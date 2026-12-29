"""Synthetic checks for R386 Jumps.md. Python standard library only.

This checks the constants, routing and a toy spin experiment. It does not
simulate the large antiferromagnet or establish experimental feasibility.
"""

from math import ceil, cos, exp, hypot, isclose, log, pi, sin, sqrt
from random import Random

S = 512
a = S * (S + 1)
s = 0.0018
g = 1_000_000
r = 64 ** (-0.25)
d_min = 64 ** 0.25


def constants():
    assert d_min / (1 + d_min ** -3) > 0.957 * d_min > 2.70
    assert 12 / 95.7 < 0.13
    assert 3 / d_min < 6 - 3 * log(2)
    tail = 2 * d_min ** 3 * exp(-(6 - 3 * log(2)) * d_min)
    assert tail < 0.000694 and 3 * tail < 0.00208
    # The second moment correction divided by D² decreases above D_min.
    assert 144 + 4 * (12 / d_min + 2 / d_min**2) * tail < 12.01**2
    assert 12.01 / 95.7 < 0.126
    assert 1 + 1.5 / 270 < 1.006
    gamma = sum(exp(-270 * (x - 1 - log(x))) for x in (0.85, 1.15 * 270 / 271))
    assert gamma < 0.108 and gamma + 3 * tail < 0.12
    print(f"Three-wave tail bound {3 * tail:.8f}, delay tail bound {gamma:.8f}")
    print(f"Good history probability lower bound (rounded) {1 - gamma - 3 * tail:.8f}")
    kappa = 0.1 * sqrt(2) * (2 * pi) ** 1.5 * (12 * a) ** 0.25
    tau = 2.62 / (4 * sqrt(10 * a))
    assert 50 < kappa < 94 and 0.0004 < tau < 0.000405
    assert 2 * sqrt(2 * S * 94 * exp(-60)) < 2e-8
    assert 16 * 94 * sqrt(0.000405 * r) < 18
    for contrast, q, lower_time, padding in (
        (0.009, 5e-8, 9e-8, 1.4e9),
        (0.007, 4e-8, 7e-8, 1.8e9),
    ):
        assert 2e-8 + 18 * sqrt(q) + 48128 * q < contrast
        assert contrast / (2 * S * 94) > lower_time
        assert padding * lower_time > 121

    def residual(A, weak):
        y = 0.25 if weak else r
        spread = s * sqrt(231 * y) * (A + 0.13)
        energy = s * sqrt(13 * a / 30000) * y**0.75 * (A + 0.26)**1.5
        if weak:
            signal = 0.05 * sin(s * S * A)
        else:
            signal = 0.98 * 0.99 * S * s * A / (2 * hypot(8.61, S * s * 1.28))
        return signal - spread - energy

    assert 1.28 * S * s < 1.18 < pi
    assert 1 - (1.28 * s / 16) ** 2 / 6 > 0.99
    for weak, lower in ((True, (0.012582, 0.013961)), (False, (0.014670, 0.026084))):
        endpoints = tuple(residual(A, weak) for A in (0.72, 1.28))
        assert all(x > y for x, y in zip(endpoints, lower))
        for j in range(1001):
            A = 0.72 + 0.56 * j / 1000
            assert residual(A, weak) >= min(endpoints) - 1e-13
        print("Weak" if weak else "Strong", "endpoint margins", *(f"{x:.9f}" for x in endpoints))

    fast = sqrt(0.88) * 0.01258
    slow = 1.258 * s / sqrt(8)
    assert fast - 0.000801 > 0.0109 and slow < 0.000801
    p, u, n = 0.000139, 6.42e-7, 60000
    assert fast**2 > p and 0.000801**2 < u
    miss = (1 + n * p / (1 - p)) * exp(-n * p)
    alarm = (n * u) ** 2 / 2
    assert miss < 0.0023 and alarm < 0.00075
    print(f"Square root probability bounds (rounded), fast lower {fast:.8f}, slow upper {slow:.8f}")
    print(f"60,000 independent trials, upper bounds (rounded), miss {miss:.8f}, false alarm {alarm:.8f}")


def tree(M):
    k = 1
    while k ** 3 < M:
        k += 1
    parent, children = [-1], [[] for _ in range(M)]
    depth = [0]
    for j in range(1, M):
        i = j - (k * k if j >= k * k else k if j >= k else 1)
        parent.append(i)
        children[i].append(j)
        depth.append(1 + depth[i])
        p = (i % k, i // k % k, i // (k * k))
        q = (j % k, j // k % k, j // (k * k))
        assert 0 <= i < j and sum(abs(x - y) for x, y in zip(p, q)) == 1
    assert max(map(len, children)) <= 3 and max(depth) <= 3 * (k - 1)
    return parent, children


def route(B, L):
    ell, K = ceil(B), ceil(100 * B)
    assert ell <= L
    extra = K - 2 * (ell - 1)
    q, u = divmod(extra, ell)
    pads = [q + (i < u) for i in range(ell)]
    assert 0 <= min(pads) <= max(pads) <= 100
    assert sum(pads) + 2 * (ell - 1) == K
    return K


def control_history(parent, children, W, rng):
    """Times in units of 1/g. Each enabled edge transition has rate one."""
    M = len(parent)
    active, stop, returned = [0.0] * M, [W] * M, [0.0] * M
    for j in range(1, M):
        i = parent[j]
        active[j] = active[i] + rng.expovariate(1)
        stop[j] = max(active[j], stop[i]) + rng.expovariate(1)
    for j in range(M - 1, -1, -1):
        ready = max([stop[j]] + [returned[c] for c in children[j]])
        returned[j] = ready + rng.expovariate(1) if j else ready
    assert all(active[j] <= stop[j] <= returned[j] for j in range(M))
    return active, stop, returned


def examples():
    count = 0
    for L in range(4, 132, 2):
        N = L ** 3
        for rho in (1, sqrt(L * r), L * r):
            D = (rho * N) ** 0.25
            for m in (ceil(rho * L**2), ceil(D**3), N):
                M = min(m, ceil(D**3))
                B = rho * N / M
                R = max(D, rho * N / m)
                t0 = 100 * B / g
                assert rho * L**2 <= M <= m <= N
                assert 0.957 * D < B <= R <= L + 1e-10
                assert M <= 2 * D**3
                assert 4 * t0 <= 0.0004 * R + 1e-12
                assert isclose(18 / N * M * t0, s * rho)
                route(B, L)
                count += 1
    for M in range(1, 514):
        tree(M)
    print(f"Routing checks: {count} parameter choices, 513 compact trees")

    rng = Random(386)
    for L, rho in ((4, 1), (6, 6 * r), (12, 1)):
        N = L ** 3
        D = (rho * N) ** 0.25
        M = ceil(D**3)
        B = rho * N / M
        K = route(B, L)
        parent, children = tree(M)
        total = total_area = 0.0
        for _ in range(128):
            W = sum(rng.expovariate(1) for _ in range(K))
            active, stop, done = control_history(parent, children, W, rng)
            A = sum(t - v for t, v in zip(stop, active)) / (M * 100 * B)
            total_area += A
            total += done[0] / (100 * B)
            assert 0 < max(stop) <= done[0]
        print(f"128 synthetic histories, L={L}, M={M}, mean A={total_area/128:.5f}, "
              f"mean completion/t0={total/128:.5f}")


def toy(W, seed):
    """Full state vector on six data qubits and a toy medium, with irregular jumps.

    Toy field H = 0.4 X, sensors couple through Z. Direct circuit evolution
    is compared to the two conditional 2x2 spin evolutions. This is a gate
    identity test separate from the R384 field estimates.
    """
    M = 6
    parent, children = tree(M)
    active, stop, done = control_history(parent, children, W, Random(seed))
    if W == 0.001:
        assert W < min(active[1:])
    events = [(active[j], "start", j) for j in range(M)]
    events += [(stop[j], "stop", j) for j in range(M)]
    events += [(done[j], "return", j) for j in range(1, M)]
    states = {0: (1 / sqrt(2), 0j), 1: (1 / sqrt(2), 0j)}
    branches = [(1, 0j), (1, 0j)]
    on = set()
    last = 0.0

    def evolve(v, z, t):
        r0 = hypot(0.4, z)
        u, w = cos(r0 * t), -1j * sin(r0 * t) / r0
        return (u * v[0] + w * (z * v[0] + 0.4 * v[1]),
                u * v[1] + w * (0.4 * v[0] - z * v[1]))

    for now, event, j in sorted(events):
        dt, last = now - last, now
        z = 0.19 * len(on)
        branches = [evolve(v, sign * z, dt) for v, sign in zip(branches, (-1, 1))]
        for label, v in states.items():
            full_z = -0.19 * sum(1 - 2 * ((label >> k) & 1) for k in on)
            states[label] = evolve(v, full_z, dt)
        if event == "start":
            on.add(j)
        elif event == "stop":
            on.remove(j)
        if j and event != "stop":
            states = {label ^ (((label >> parent[j]) & 1) << j): v
                      for label, v in states.items()}
    assert set(states) == {0, 1} and not on
    p = sum(abs(z - y) ** 2 for z, y in zip(states[0], states[1])) / 2
    q = sum(abs(z - y) ** 2 for z, y in zip(*branches)) / 4
    assert isclose(p, q, abs_tol=1e-12)
    # Apply identical partial dephasing to the two-word block at each gate.
    overlap = sum(z.conjugate() * y for z, y in zip(states[0], states[1]))
    for eta in (0, 0.7, 0.99, 1):
        coh = overlap
        for _ in range(2 * (M - 1)):
            coh *= eta
        prob = 0.5 - coh.real
        assert isclose(prob, 0.5 + (p - 0.5) * eta ** (2 * (M - 1)), abs_tol=1e-12)
        if eta == 0:
            assert prob == 0.5
    return p


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions.")
    constants()
    examples()
    print("Toy conditional and direct probabilities agree, including a premature stop.")
    for W in (0.001, 1.0, 8.0):
        print(f"Toy stop time {W:.3f}, negative probability {toy(W, 386):.8f}, "
              "fully leaked probability 0.50000000")
    print("Synthetic examples only. No physical observations or full spin simulation.")
