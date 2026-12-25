"""Exact preparation-span and word checks. Synthetic integer matrices only."""
from collections import defaultdict
from itertools import product, permutations
from math import gcd, isqrt


def combo(*terms):
    scalars = tuple(c for c, _ in terms)
    return tuple(sum(c * x for c, x in zip(scalars, row))
                 for row in zip(*(v for _, v in terms)))


def power(A, k, v):
    for _ in range(k):
        v = A(v)
    return v


def basis(columns):
    """Fraction-free echelon basis of the rational span."""
    rows = {}
    for v in columns:
        for p, u in sorted(rows.items()):
            if v[p]:
                v = combo((u[p], v), (-v[p], u))
                g = gcd(*v)
                if g > 1:
                    v = tuple(x // g for x in v)
        p = next((i for i, x in enumerate(v) if x), None)
        if p is not None:
            rows[p] = v
    return list(rows.values())


def closure(columns, actions):
    # The span after one variable duration equals the span under every
    # nonnegative power of its generator. Several actions give joint closure.
    v = basis(columns)
    while True:
        larger = basis(v + [A(x) for x in v for A in actions])
        if len(larger) == len(v):
            return v
        v = larger


def ranks(seed, actions):
    v = [seed]
    result = []
    for A in actions:
        v = closure(v, [A])
        result.append(len(v))
    return result


def system(scales):
    d = len(scales)
    n = 2 ** (d + 1)
    radius = isqrt(1 + sum(k*k for k in scales))
    assert radius**2 == 1 + sum(k*k for k in scales)
    seed = tuple(int(i % n == 0) for i in range(2*n))

    def toggle(j):
        bit = 1 << j
        signs = [(-1)**((i % bit).bit_count()) for i in range(2*n)]
        return lambda v: tuple(signs[i]*v[i ^ bit] for i in range(2*n))

    mass, *axes = [toggle(j) for j in range(d+1)]

    def rest(v):
        offset = tuple(2*radius*x if i >= n else 0 for i, x in enumerate(v))
        return combo((1, offset), (1, mass(v)),
                     *((-k, A(v)) for k, A in zip(scales, axes)))

    def shifted(A, k):
        return lambda v: combo((1, rest(v)), (k, A(v)))

    standard = [rest] + [shifted(A, 2*k) for k, A in zip(scales, axes)]
    half = shifted(axes[0], scales[0])
    return seed, axes, standard, half


def check_words(seed, B, X, F, scale):
    # Validate both reconstructions on the same vectors, including the
    # nonzero correction when X is not perpendicular to the shift.
    r, alpha = -2*scale, 2*scale
    def U(a, b):
        return power(B, a, X(power(B, b, seed)))

    def R(a, b):
        return X(U(a, b))

    def coeff(n, k, v):
        # [t^k] (B+tX)^n v
        row = [v] + [(0,)*len(v)]*k
        for _ in range(n):
            row = [B(row[0])] + [combo((1, B(row[j])), (1, X(row[j-1])))
                                for j in range(1, k+1)]
        return row[k]

    def correction(j, a, b):
        # Expand only X F^(a-1-j) R_(j,b) in the known lower-index rows.
        state = {(1, j, b): 1}  # U at stage zero, R at stage one
        for _ in range(a-1-j):
            nxt = defaultdict(int)
            for (stage, k, h), weight in state.items():
                assert k < a
                nxt[1-stage, k, h] += alpha*weight
                if stage == 0:
                    nxt[0, k+1, h] += weight
                else:
                    nxt[1, k, h+1] += weight
                    nxt[0, k, h] += weight*r
                    nxt[0, 0, h+k] -= weight*r
            state = nxt
        assert all(k < a for _, k, _ in state)
        answer = combo(*((c, (U if s else R)(k, h)) for (s,k,h),c in state.items()))
        assert answer == X(power(F, a-1-j, R(j,b)))
        return answer

    count = 0
    for a, b in product(range(5), repeat=2):
        v = power(B, b, seed)
        assert B(R(a, b)) == combo((1, R(a, b+1)), (r, U(a, b)), (-r, U(0, a+b)))
        assert coeff(a+1, 1, v) == combo((1, U(a, b)), (1, coeff(a, 1, B(v))))
        from_variable = combo((1, coeff(a+2, 2, v)), (-1, coeff(a+1, 2, B(v))))
        assert from_variable == combo((1, R(a,b)),
            *((1, power(B, a-j, R(j,b))) for j in range(a)))
        from_fixed = combo((1, power(F, a+2, v)), (-1, power(F, a+1, B(v))),
                           (-1, B(power(F, a+1, v))), (1, B(power(F, a, B(v)))))
        assert from_fixed == combo((alpha**2, R(a,b)),
            *((alpha**3, correction(j,a,b)) for j in range(a)))
        count += a
    print("25 exponent pairs. Both reconstructions and", count, "fixed-order corrections passed.")


def example(scales):
    d = len(scales)
    seed, axes, controls, half = system(scales)
    B, F, *others = controls
    n = len(seed)
    assert len(closure([seed], controls)) == n
    fixed = ranks(seed, [B, F, B] + others)
    variable = ranks(seed, [B, half] + others)
    assert fixed[-1] == variable[-1] == n
    print("d =", d, "reachable dimension", n)
    print("  Fixed holds    ", fixed)
    print("  One half label ", variable)
    if d <= 3:
        vals = [ranks(seed, order)[-1] for order in permutations(controls)]
        assert max(vals) < n
        print("  All", len(vals), "orders using each reference once. Ranks", sorted(set(vals)))
    if d == 2:
        check_words(seed, B, axes[0], F, scales[0])


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions.")
    for scales in [(2, 2), (1, 1, 1), (1, 1, 2, 3)]:
        example(scales)
    print("PASS. These are spans over varying durations, not ranks of a single vector.")
