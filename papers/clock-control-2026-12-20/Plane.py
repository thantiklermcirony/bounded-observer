"""First electric response to a conserved impulse. See Pulse.md.

Run python -B Plane.py beside Order.py and Shift.py, with assertions on.
Kernels sample at the given offset. A monomial X^r acting on a point
pulse is therefore located at axial site -r. All arithmetic is exact.
"""
from collections import defaultdict
from fractions import Fraction as Q
from Order import A, I, Z, bump, c, neg, response
from Shift import combine

gamma = -Q(1, 24)
spatial = (1, 0, 0, 0)
bare = {ij: response(spatial, A, *ij) for ij in c.sym}
source_site = c.parity(2, 3)


def clean(row):
    return {k: a for k, a in row.items() if a}


def diff(row, i):
    out = defaultdict(int)
    for (z, j, k), a in row.items():
        for s in (-1, 1):
            out[c.add(z, i, s), j, k] += a*A[i]*s
    return clean(out)


def identities():
    # Check the signs on every step coefficient before summing any planes.
    F = c.loop(1, 2, 1, 3)
    E = c.loop(0, 2, 0, 3)
    assert bare[2, 3] == {k: -a for k, a in F.items()}
    assert response((0, 1, 0, 0), A, 2, 3) == {k: -a for k, a in E.items()}
    rhs = defaultdict(int)
    for i, j, r, s, sign in ((1, 1, 2, 3, 1), (1, 3, 2, 1, -1),
                              (2, 1, 1, 3, -1), (2, 3, 1, 1, 1)):
        for k, a in diff(diff(c.loop(0, r, 0, s), i), j).items():
            rhs[k] += sign*a
    assert clean(rhs) == diff(diff(F, 0), 0)
    print("Two complementary signs and the double curvature identity checked.")


def apply(rows, field):
    out = defaultdict(int)
    for (i, j), row in rows.items():
        for (z, b, d), a in row.items():
            for (x, r, s), m in field.items():
                if (r, s) == (b, d):
                    y = bump(x, neg(z))
                    assert c.blank(Z, y) == c.parity(i, j)
                    out[y, i, j] += a*m
    return clean(out)


def check_source(J):
    assert J and all(x[0] == 0 and i*j != 0 for x, i, j in J)
    div = defaultdict(int)
    for (x, i, j), a in J.items():
        for b, d in {(i, j), (j, i)}:
            for s in (-1, 1):
                div[c.add(x, b, -s), d] += s*A[b]*a
    assert not any(div.values())
    plane = defaultdict(int)
    for (x, i, j), a in J.items():
        if (i, j) == (2, 3):
            plane[x[1]//2] += a
    return clean(plane)


def pulse():
    J = apply(bare, {(source_site, 2, 3): 1})
    D = {-1: 1, 0: -2, 1: 1}
    assert check_source(J) == D
    print("Bare source:", len(J), "nonzero symmetric entries, zero divergence.")
    # Temporal gauge is only a cross-check. At the first update h(1)=-E(0)/4.
    for g in (Q(0), gamma, Q(1, 16)):
        lead = defaultdict(Q)
        for (z, i, j), m in combine(g)[2, 3].items():
            if z[0] == 2:
                lead[z[1]//2, i, j] -= Q(m, 4)
        b = g/4
        assert clean(lead) == clean({(0, 2, 3): b-1, (1, 2, 3): -2*b, (2, 2, 3): b})
    print("Plane equation: [-1 + (gamma/4)(X-1)^2] E = (X+X^-1-2) delta.")
    # Change the source. Choose compact E = (tr J)I/2 - J and construct
    # the filtered first slice J' = J + (gamma/4) T H(E), T spatial only.
    electric = defaultdict(Q)
    for (x, i, j), m in J.items():
        electric[x, i, j] -= m
        if i == j:
            for k in I:
                if k:
                    electric[x, k, k] += Q(m, 2)
    electric = clean(electric)
    filtered = defaultdict(Q, J)
    for (x, i, j), m in apply(bare, electric).items():
        filtered[bump(x, (0, -2, -2, -2)), i, j] += gamma*m/4
    h = {(c.add(x, 0, 2), i, j): -m/4 for (x, i, j), m in electric.items()}
    got = apply(combine(gamma), h)
    assert clean(filtered) == {k: m for k, m in got.items() if k[0][0] <= 0}
    assert check_source(clean(filtered)) != D
    print("Filtered source: compact first electric slice, different conserved input.")


def tail():
    # Series for -96/X + 96^2 / [X (97-2X+X^2)] about X=0.
    coeff = [1, 2]
    for _ in range(127):
        coeff.append(2*coeff[-1]-97*coeff[-2])
    E = {1-n: Q(96**2*a, 97**(n+1)) for n, a in enumerate(coeff)}
    E[1] -= 96
    for n, a in enumerate(coeff):
        assert a % 97 == pow(2, n, 97) and E[1-n] != 0
    for m in range(min(E), 3):
        assert 97*E.get(m, 0)-2*E.get(m+1, 0)+E.get(m+2, 0) == (
            -96 if abs(m) == 1 else 192 if m == 0 else 0)
    print("First four planes at sites 1, 0, -1, -2:", *(E[m] for m in range(1, -3, -1)))
    print("129 nonzero tail entries checked against the recurrence and residues modulo 97.")


def ring(N, g):
    # Solve the two periodic boundary conditions for E[0], E[1] using
    # affine triples representing u*E[0]+v*E[1]+w throughout the recurrence.
    b = g/4
    D = [-2, 1] + [0]*(N-3) + [1]
    seq = [(1, 0, 0), (0, 1, 0)]
    for m in range(N):
        seq.append(tuple(2*y+(1/b-1)*x+(D[m]/b if j == 2 else 0)
                         for j, (x, y) in enumerate(zip(seq[-2], seq[-1]))))
    a, c1, f = seq[N]
    d, e, h = seq[N+1]
    a -= 1
    e -= 1
    det = a*e-c1*d
    assert det
    E = [(u*(c1*h-e*f)+v1*(d*f-a*h))/det + w for u, v1, w in seq]
    assert E[-2:] == E[:2]
    assert all((b-1)*E[m]-2*b*E[m+1]+b*E[m+2] == D[m] for m in range(N))
    # For L=-1+b(X-1)^2, L G=delta where G=b X E-delta.
    # Two adjacent zero G entries propagate to the impulse from both
    # sides. At b=1 the recurrence is first order after a single shift.
    G = [b*E[m+1]-int(m == 0) for m in range(N)]
    assert all((b-1)*G[m]-2*b*G[(m+1)%N]+b*G[(m+2)%N] == int(m == 0)
               for m in range(N))
    assert all(G[m] or G[m-1] for m in range(N))
    count = sum(bool(x) for x in E[:N])
    assert count >= (N+1)//2-1
    if g == gamma:
        assert count == N
    return count


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions.")
    identities()
    pulse()
    tail()
    for g in (gamma, Q(1, 16), Q(4)):
        counts = {N: ring(N, g) for N in range(3, 97)}
        print("gamma", g, "ring lengths 3 through 96 passed. Nonzero planes for 15, 32, 63, 96:",
              *(counts[N] for N in (15, 32, 63, 96)))
    print("gamma 4 tests a degenerate recurrence only. Wave stability is not assumed here.")
