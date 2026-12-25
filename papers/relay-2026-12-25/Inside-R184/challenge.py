"""R184 Challenge. Standard library. Exact probabilities and a numerical gate replay."""
from fractions import Fraction as F
from math import comb, cos, fsum, pi, sin, sqrt
from cmath import exp

# Shell |a,2-a>, three labels a. Bit order C, B, L, Q in each block.
C, B, L, Q = 1, 2, 4, 8
DIM = 3*16
N = 9
W = [exp(-2j*pi*a/3) for a in range(3)]
NORMAL = [1/sqrt(3) for _ in W]


def initial():
    # Q,C Bell pair, B in +, L in 0, shell input v_1 as in Main section 4.
    return [W[i//16]/sqrt(12) if not i&L and bool(i&C) == bool(i&Q) else 0j
            for i in range(DIM)]


def pulse(v, target):
    z = v.copy()
    for mask in range(16):
        if bool(mask&B) == target:
            weight = sum(x.conjugate()*v[mask+16*a] for a, x in enumerate(NORMAL))
            for a, x in enumerate(NORMAL):
                z[mask+16*a] -= 2*x*weight
    return z


def gate(v, number, adj=False):
    if number in (1, 4):
        return pulse(v, number == 4)
    if number in (2, 3, 6):
        control = {2: 0, 3: C, 6: B}[number]
        exponent = (-1 if number == 6 else 1)*(-1 if adj else 1)
        return [x*W[i//16]**exponent if not control or i&control else x
                for i, x in enumerate(v)]
    if number in (5, 7):
        bit = B if number == 5 else C
        return [(v[i ^ bit] + (-x if i&bit else x))/sqrt(2)
                for i, x in enumerate(v)]
    if number == 8:
        return [v[i ^ L] if i&C else x for i, x in enumerate(v)]
    assert number == 9
    return [-x if i&B and i&C else x for i, x in enumerate(v)]


def run(scenario):
    paths = [initial()]
    if scenario == "quantum bypass":
        # B is + initially. Prepend H_B to make it zero before copying C to B.
        v = gate(initial(), 5)
        paths = [[v[i ^ B] if i&C else x for i, x in enumerate(v)]]
        start = 7
    else:
        start = 1
    for j in range(start, N+1):
        if j == 6 and scenario == "no undo":
            continue
        paths = [gate(v, j) for v in paths]
        if j == 3:
            if scenario in ("classical program", "dephase A"):
                block = (lambda i: i&C) if scenario == "classical program" else (lambda i: i//16)
                paths = [[x if block(i) == k else 0j for i, x in enumerate(v)]
                         for v in paths for k in sorted({block(i) for i in range(DIM)})]
            if scenario == "wrong phase":
                paths = [[-x if i&C else x for i, x in enumerate(v)] for v in paths]
    return paths


def scores(paths):
    total = bell = zz = xx = 0
    for v in paths:
        for i, x in enumerate(v):
            total += abs(x)**2
            if not i&(B|Q):
                bell += abs(x + v[i ^ (B|Q)])**2/2
            zz += abs(x)**2*(1 if bool(i&Q) == bool(i&B) else -1)
            xx += (x.conjugate()*v[i ^ (B|Q)]).real
    assert abs(total-1) < 1e-12
    return bell, zz, xx, .5+(zz+xx)/4, .5+(zz+xx)/(4*sqrt(2))


def marker_check():
    # Check the rotating-frame Schrodinger equation at interior times.
    history = [initial()]
    for j in range(1, N+1):
        history.append(gate(history[-1], j))
    for x in (.15, .4, .8, 1.3):
        c, s = cos(x), sin(x)
        amp = [sqrt(comb(N, j))*c**(N-j)*(1j*s)**j for j in range(N+1)]
        assert abs(fsum(abs(y)**2 for y in amp)-1) < 1e-12
        for j in range(N+1):
            derivative = amp[j]*(j*c/s - (N-j)*s/c)
            lhs = [1j*derivative*y for y in history[j]]
            rhs = [0j]*DIM
            for k in (j-1, j+1):
                if k < 0 or k > N:
                    continue
                edge = max(k, j)
                v = gate(history[k], edge, adj=(k > j))
                factor = -sqrt(edge*(N+1-edge))*amp[k]
                rhs = [a + factor*b for a, b in zip(rhs, v)]
            assert max(abs(a-b) for a, b in zip(lhs, rhs)) < 1e-12
    print("All ten marker blocks satisfy the numerical wave equation at four times.")


def tail(n, k, p):
    return sum(comb(n, j)*p**j*(1-p)**(n-j) for j in range(k, n+1))


def exact_checks():
    print("Exact rational checks. Displayed decimals rounded to six places.")
    assert F(7071, 5000)**2 < 2
    overlap = F(99, 100)**2
    endpoint = 1 - F(N, 50**2)
    pass_four = endpoint*overlap
    pass_bell = endpoint*(F(1, 2) + F(7071, 5000)*(2*overlap-1)/4)
    assert pass_four > F(976, 1000)
    assert pass_bell > F(836, 1000)
    for title, n, k, p in [("Four inputs", 32, 31, F(976, 1000)),
                            ("Bell game", 400, 322, F(836, 1000))]:
        null = tail(n, k, F(3, 4))
        power = tail(n, k, p)
        assert null < F(1, 100)
        print(f"  {title}  threshold {k}/{n}, null tail {float(null):.6f}, "
              f"power at {float(p):.3f} = {float(power):.6f}")
    wins = [sum((a[x] ^ b[y]) == x*y for x in (0, 1) for y in (0, 1))
            for a in [(0,0), (0,1), (1,0), (1,1)]
            for b in [(0,0), (0,1), (1,0), (1,1)]]
    assert max(wins) == 3
    print("  All 16 deterministic local strategies have at most three wins per four settings.")


def position_test():
    # Independent example. Recover suffix conjugations despite channel phases.
    n = 3
    def tab(fn):
        return [[fn(i, j) for j in range(n)] for i in range(n)]

    def mul(a, b):
        return tab(lambda i, j: sum(a[i][k]*b[k][j] for k in range(n)))

    def scale(c, a):
        return tab(lambda i, j: c*a[i][j])

    def adj(a):
        return tab(lambda i, j: a[j][i].conjugate())

    def trace(a):
        return sum(a[i][i] for i in range(n))

    def norm_diff(a, b):
        return sqrt(sum(abs(x-y)**2 for ra, rb in zip(a, b)
                        for x, y in zip(ra, rb))/n)

    def dist(a, b):
        overlap = trace(mul(a, adj(b)))
        return norm_diff(a, scale(overlap/abs(overlap), b))

    identity = tab(lambda i, j: int(i == j))
    first = tab(lambda i, j: exp(1j*pi*i/n) if i == j else 0)
    second = tab(lambda i, j: int(i == j)+(1j-1)/n)
    probes = [identity, first, second]
    left = tab(lambda i, j: exp(2j*pi*i*j/n)/sqrt(n))
    right = tab(lambda i, j: int(i == j)-2/n)

    def study(a, b):
        return [scale(exp(0.31j*(j+1)), mul(a, mul(x, b)))
                for j, x in enumerate(probes)]

    ref = study(left, right)
    for x, result in zip(probes, ref):
        relative = mul(result, adj(ref[0]))
        fixed = scale(trace(x)/trace(relative), relative)
        assert norm_diff(fixed, mul(left, mul(x, adj(left)))) < 1e-12
    for angle in (pi, .001):
        z = tab(lambda i, j: (exp(1j*angle) if i == 0 else 1)*int(i == j))
        alt = study(mul(left, z), mul(adj(z), right))
        errors = [dist(a, b) for a, b in zip(ref, alt)]
        assert max(errors[:2]) < 1e-12 and errors[2] > .0005
        eps = max(errors)
        u, v = (2*eps*(1+n/abs(trace(x))) for x in (first, second))
        h = u/(2*sin(pi/(2*n)))
        assert dist(z, identity) <= sqrt(2*h*h+n/2*(v+2*h)**2)
    print("Interior probes: one leaves a nontrivial ambiguity, two fix both conjugations.")


def numerical_checks():
    print("Numerical d=2 energy shell. Bell overlap, ZZ, XX, four-input pass, Bell win.")
    for scenario in ("ideal", "classical program", "dephase A", "no undo",
                     "wrong phase", "quantum bypass"):
        vals = scores(run(scenario))
        if scenario in ("ideal", "quantum bypass"):
            assert abs(vals[0]-1) < 1e-12
        if scenario in ("classical program", "no undo"):
            assert abs(vals[3]-.75) < 1e-12
        if scenario == "dephase A":
            assert vals[0] < .5+1e-12
        if scenario == "wrong phase":
            assert vals[0] < 1e-12
        print(f"  {scenario:18}", *(f"{v if abs(v)>1e-12 else 0:.6f}" for v in vals))
    marker_check()
    position_test()


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions required")
    exact_checks()
    numerical_checks()
    print("PASS. No experimental counts are used.")
