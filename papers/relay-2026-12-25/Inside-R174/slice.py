"""Exact finite checks for the scalar-curvature constraint, in a normal frame.

Run with Python 3.10+ and assertions enabled. Only the standard library is used.
The rank calculations are algebraic. They assume the local jets are available.
"""
from fractions import Fraction as Q
from itertools import combinations_with_replacement, product

AXES = range(3)
PAIRS = list(combinations_with_replacement(AXES, 2))
SLOTS = range(6)
I = [int(i == j) for i, j in PAIRS]
WEIGHTS = [2-t for t in I]  # off-diagonal entries appear twice in contraction


def slot(i, j):
    return PAIRS.index((min(i, j), max(i, j)))


def dot(u, v):
    return sum(x*y for x, y in zip(u, v, strict=True))


def add(u, v, scale=1):
    return [x+scale*y for x, y in zip(u, v, strict=True)]


def unit(n, i):
    return [int(i == j) for j in range(n)]


def matrix_vector(m, v):
    return [dot(row, v) for row in m]


def reduce_rows(rows):
    """Return nonzero RREF rows and their pivots over the rationals."""
    m = [list(map(Q, row)) for row in rows]
    pivots = []
    for col in range(len(m[0])):
        top = len(pivots)
        rest = next((i for i in range(top, len(m)) if m[i][col]), None)
        if rest is None:
            continue
        m[top], m[rest] = m[rest], m[top]
        m[top] = [x/m[top][col] for x in m[top]]
        for i, row in enumerate(m):
            if i != top and row[col]:
                m[i] = add(row, m[top], -row[col])
        pivots.append(col)
    return m[:len(pivots)], pivots


def kernel(rows):
    m, pivots = reduce_rows(rows)
    ans = []
    for j in range(len(rows[0])):
        if j not in pivots:
            v = unit(len(rows[0]), j)
            for i, pivot in enumerate(pivots):
                v[pivot] = -m[i][j]
            assert not any(matrix_vector(rows, v))
            ans.append(v)
    return ans


def rank(rows):
    return len(reduce_rows(rows)[0])


def trace_map(u):
    return add(u, I, -dot(I, u))


def jet_rows(jets, dim):
    """Columns represent an unrestricted 6 x dim derivative of A.

    A jet is flattened in derivative-major order, so the (i,r) slot
    is the i-th derivative of the r-th independent input component.
    """
    return [[sum(v[i*dim+r] for i in AXES if slot(i, j) == out)
             for out in SLOTS for r in range(dim)]
            for v in jets for j in AXES]


def tensor_checks():
    trace = [trace_map(unit(6, i)) for i in SLOTS]
    assert rank(trace) == 6
    assert matrix_vector(trace, I) == [-2*x for x in I]
    for e in [unit(6, i) for i in SLOTS]:
        a = trace_map(e)
        assert add(a, I, -Q(dot(I, a), 2)) == e
    print("Trace map: rank 6, trace eigenvalue -2, inverse checked on all slots.")

    # D_j = sum_i partial_i u^{ij}. Fifteen independent jet differences.
    div = [[int(slot(i, j) == s) for i in AXES for s in SLOTS] for j in AXES]
    free = kernel(div)
    assert rank(div) == 3 and len(free) == 15
    u_rows = jet_rows(free, 6)
    ident = [int(i == j) for i in SLOTS for j in SLOTS]
    assert len(u_rows) == 45 and rank(u_rows) == 35
    assert kernel(u_rows) == [ident]
    print("Fixed divergence: 15 free directions in 18 first derivatives.")
    print("A_u: rank 35 of 36, kernel spanned by the six-slot identity.")

    # With an actual scalar f, A_u = trace_map @ diag(1/weights) @ Hess(f).
    # Test the 21-dimensional symmetric ordinary coordinate Hessian directly.
    columns = []
    for left, right in combinations_with_replacement(SLOTS, 2):
        h = [[Q(int((min(i, j), max(i, j)) == (left, right)), WEIGHTS[i])
              for j in SLOTS] for i in SLOTS]
        cols = [trace_map(col) for col in zip(*h)]
        columns.append([cols[j][i] for i in SLOTS for j in SLOTS])
    scalar_rows = [[dot(row, col) for col in columns] for row in u_rows]
    assert rank(scalar_rows) == 20
    hessian = [WEIGHTS[i]*int(i == j)-Q(I[i]*I[j], 2)
               for i, j in combinations_with_replacement(SLOTS, 2)]
    assert [dot(row, hessian) for row in zip(*columns)] == ident
    print("Independent f_uu Hessian: rank 20 of 21, inverse trace form survives.")

    # If A_u = a Id, equality of mixed u derivatives of each A component
    # says delta_os partial_r a - delta_or partial_s a = 0.
    integrability = [[int(out == s and x == r)-int(out == r and x == s)
                      for x in SLOTS]
                     for out, r, s in product(SLOTS, repeat=3) if r < s]
    assert rank(integrability) == 6
    print("Mixed u derivatives: rank 6 of 6 for the u gradient of a.")

    # For each matter field, partial_i k_j is a symmetric scalar Hessian.
    hessians = [[int(slot(i, j) == s) for i in AXES for j in AXES] for s in SLOTS]
    k_rows = jet_rows(hessians, 3)
    q_rows = jet_rows([unit(3, i) for i in AXES], 1)
    assert rank(k_rows) == 18 and rank(q_rows) == 6
    print("Per scalar: A_k rank 18 of 18, A_q rank 6 of 6.")
    rates = [[1, 0, 0, 0]]+[[1]+[2*x for x in unit(3, i)] for i in AXES]
    assert rank(rates) == 4 and kernel(rates[:3]) == [[0, 0, 0, 1]]
    print("Pointwise lapse rows: rank 4, first three leave one current component.")
    return free


def quad(u):
    return sum(w*x*x for w, x in zip(WEIGHTS, u))-Q(dot(I, u)**2, 2)


def partials(fun, u):
    """Exact centered differences for polynomials of degree at most two."""
    return [Q(fun(add(u, unit(len(u), i)))-fun(add(u, unit(len(u), i), -1)), 2)
            for i in range(len(u))]


def a_tensor(f, u, phi, q, k):
    g = partials(lambda v: f(v, phi, q, k), u)
    return trace_map([x/w for x, w in zip(g, WEIGHTS)])


def current(f, u, phi, q, k, du):
    # A is at most quadratic along each tested line, f quadratic in q and k.
    div = [0]*3
    for i in AXES:
        ap = a_tensor(f, add(u, du[i]), phi+k[i], q, k)
        am = a_tensor(f, add(u, du[i], -1), phi-k[i], q, k)
        div = add(div, [(ap[slot(i, j)]-am[slot(i, j)])/2 for j in AXES])
    fq = partials(lambda v: f(u, phi, v[0], k), [q])[0]
    fk = partials(lambda v: f(u, phi, q, v), k)
    return add(div, fk, fq)

def shift_checks(free):
    a = Q(-6)
    gamma = -a/2

    def b(x):
        return 2*x*x-x+3

    def bp(x):
        return 4*x-1

    def matter(phi, q, k):
        return -(q*q+gamma*dot(k, k))/2-phi**4

    def mixed(u, phi, q, k):
        m = matter(phi, q+2*bp(phi)/a, k)-3*b(phi)**2/(4*a)
        return a*quad(u)/2-b(phi)*dot(I, u)/2+m

    def zero(u, phi, q, k):
        return -phi*dot(I, u)/2+q-dot(k, k)/Q(2)

    def opposite(u, phi, q, k):
        return quad(u)+(q*q-dot(k, k))/Q(2)

    def broken(u, phi, q, k):
        return mixed(u, phi, q, k)+dot(k, k)/Q(2)

    def running(u, phi, q, k):
        return mixed(u, phi, q, k)+phi*quad(u)/2

    u = list(map(Q, [2, -1, 4, 3, 1, -2]))
    k = [Q(2, 3), Q(-2), Q(1, 5)]
    count = 0
    for phi, q in product([Q(0), Q(2, 5), Q(-3)], [Q(1), Q(-5, 4)]):
        c, cp, cpp = b(phi)/a, bp(phi)/a, 4/a
        shifted_u, shifted_q = add(u, I, c), q+2*cp
        assert mixed(u, phi, q, k) == a*quad(shifted_u)/2+matter(phi, shifted_q, k)
        assert a_tensor(mixed, u, phi, q, k) == [a*x for x in shifted_u]
        assert a_tensor(zero, u, phi, q, k) == [phi*x for x in I]
        assert a_tensor(opposite, u, phi, q, k) == [2*x for x in u]

        # Differential of the translation of canonical momenta at h=I,
        # derived from the generator 2 sqrt(det h) c(phi).
        # Rows are weighted to pair with independent entries of the metric.
        jac = []
        for i in range(7):
            v = unit(7, i)
            dh, dphi = v[:-1], v[-1]
            tr = dot(dh, I)
            dpi = [c*(Q(tr, 2)*e-x)+cp*dphi*e for e, x in zip(I, dh)]
            dp = cp*tr+2*cpp*dphi
            jac.append([w*x for x, w in zip(dpi, WEIGHTS)]+[dp])
        assert jac == [list(row) for row in zip(*jac)]

        # One particular solution of div u=q*k/2 plus the complete kernel basis.
        for jet in [[Q(0)]*18]+free:
            du = [list(map(Q, jet[6*i:6*i+6])) for i in AXES]
            for j in AXES:
                du[0][slot(0, j)] += q*k[j]/2
            div = [sum(du[i][slot(i, j)] for i in AXES) for j in AXES]
            assert div == [q*x/2 for x in k]
            assert add(div, k, cp) == [shifted_q*x/2 for x in k]
            for valid in [mixed, zero, opposite]:
                assert current(valid, u, phi, q, k, du) == [0, 0, 0]
            assert current(broken, u, phi, q, k, du) == [-shifted_q*x for x in k]
            assert shifted_q != 0
            # Vary u by the identity at fixed first jet, compensating the
            # scalar constraint by curvature. The phi-dependent prefactor
            # adds a term u^{ij} partial_i phi to J, visible in the difference.
            if not any(jet):
                before = current(running, u, phi, q, k, du)
                after = current(running, add(u, I), phi, q, k, du)
                assert add(after, before, -1) == k
            count += 1
    print("Shift a=-6, b=2 phi^2-phi+3: square, canonical Jacobian and momentum agree.")
    print(f"On {count} jets per model, J vanishes for the shift and both exceptions.")
    print("Exceptions: a=0 with b=phi, and a=2 with signed gradient energy.")
    print(f"Adding |k|^2/2 to the mixed model breaks J on all {count} jets.")
    print("Adding phi to a gives delta J=k when u increases by the identity.")


def nonlinear():
    # m = -sqrt(P), gamma=1. Differentiate the quadratic factors exactly.
    def p(q, k):
        return (1+q*q)*(1+dot(k, k))

    q = Q(3, 4)
    k = [Q(0), Q(4, 3), Q(0)]
    m = Q(-25, 12)
    assert m*m == p(q, k)
    mq = partials(lambda v: p(v[0], k), [q])[0]/(2*m)
    mk = [x/(2*m) for x in partials(lambda v: p(q, v), k)]
    assert [mq*x for x in mk] == [q*x for x in k]
    # At k=0 the mixed Hessian vanishes. Use 2 m m_ii=P_ii-2(m_i)^2.
    m0 = Q(-5, 4)
    assert m0*m0 == p(q, [0]*3)
    mqq = (1-(q/m0)**2)/m0
    mkk = (1+q*q)/m0
    assert mqq*mkk == Q(16, 25)
    print(f"Nonlinear flux holds at nonzero q,k. At q=3/4, k=0, speed^2={mqq*mkk} "
          "versus gamma=1.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions must be enabled.")
    shift_checks(tensor_checks())
    nonlinear()
