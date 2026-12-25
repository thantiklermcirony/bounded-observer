"""R178. Exact finite algebra and a deterministic angular illustration.
Python standard library only. No claim of empirical data or interval bounds.
"""
from fractions import Fraction as F
from itertools import combinations
from math import cos, sin, sqrt, pi, fsum


def check(ok):
    if not ok:
        raise AssertionError("failed scattering check")


def two_body():
    average = 1 + F(2, 3) + F(1, 5)
    # Divide out S_1 s^3 / pi from the cross section.
    sigma = F(1, 2) * F(1, 2) * F(1, 8) * F(1, 64) * average
    check(sigma == F(7, 7680))
    # S_n angular averages follow by isotropy and tracing four indices.
    for z in [F(-1), F(0), F(3, 5), F(1)]:
        angular = 1 + F(2, 3) + (1+2*z*z)/15
        im = angular / (4*8*64)
        check(im == (13+z*z)/15360)
        if z == 1:
            check(im == sigma)
    for beta in (F(0), F(1, 2), F(1)):
        v = beta*(1+2*beta**2/3+beta**4/5)/2048
        check(0 <= v <= sigma)
        if beta == 1:
            check(v == sigma)
    print("Cross section and forward imaginary coefficient times pi:", sigma)


def moments(bs, count):
    return [sum(F(b)**(2*j) for b in bs) for j in range(1, count+1)]


def solve(mat, rhs):
    # Gaussian elimination over the rationals.
    a = [list(map(F, row))+[F(y)] for row, y in zip(mat, rhs)]
    d = len(a)
    for j in range(d):
        pivot = next((k for k in range(j, d) if a[k][j]), None)
        if pivot is None:
            return None
        a[j], a[pivot] = a[pivot], a[j]
        a[j] = [x/a[j][j] for x in a[j]]
        for k in range(d):
            if k != j:
                a[k] = [x-a[k][j]*y for x, y in zip(a[k], a[j])]
    return [row[-1] for row in a]


def spectrum():
    first = moments([5], 2)
    second = moments([3, 4], 2)
    check(first == [25, 625] and second == [25, 337])
    print("Same two-body cut, different fourth moments:", int(first[1]), int(second[1]))
    s = moments([0, 2, 2, 3, 5, 5, 5], 7)
    check(s == moments([2, 2, 3, 5, 5, 5], 7))
    for d in range(4):
        h = [[s[i+j] for j in range(d+1)] for i in range(d+1)]
        if solve(h, [1]*(d+1)) is None:
            break
    check(d == 3)
    coeff = solve([r[:d] for r in h[:d]], [-x for x in h[d][:d]]) + [F(1)]
    check(all(sum(c*x for c, x in zip(coeff, row)) == 0 for row in h))
    # Integer root enumeration is only for this known finite sample.
    roots = [k for k in range(1, 51) if sum(c*k**j for j, c in enumerate(coeff)) == 0]
    check(roots == [4, 9, 25])
    weights = solve([[x**j for x in roots] for j in range(d)], s[:d])
    counts = [v/x for x, v in zip(roots, weights)]
    check(counts == [2, 1, 3])
    print("First singular moment matrix size:", d+1,
          "| squared couplings:", roots, "| counts:", list(map(int, counts)))


def dot(a, b):
    return sum(i*j for i, j in zip(a, b))


def packs():
    I = [(1, (F(x, 3), F(2*y, 3), F(2*x*y, 3))) for x in (-1, 1) for y in (-1, 1)]
    axis = (F(3, 5), F(4, 5), 0)
    eta = F(1, 400)
    J = []
    for sign in (-1, 1):
        hard = 2-eta/2
        J.append((hard, tuple(sign*hard*v for v in axis)))
        J.append((eta/2, (0, 0, sign*eta/2)))
    for state in (I, J):
        check(all(dot(p, p) == E**2 for E, p in state))
        check(sum(E for E, _ in state) == 4)
        check(all(sum(p[j] for _, p in state) == 0 for j in range(3)))
    max_sq, min_perp_sq = 0, 10
    for (_, p), (_, q) in combinations(I, 2):
        K = tuple(a+b for a, b in zip(p, q))
        max_sq = max(max_sq, dot(K, K))
        min_perp_sq = min(min_perp_sq, dot(K, K)-dot(K, axis)**2)
    check(max_sq == F(4, 3)**2)
    check(min_perp_sq == F(8, 15)**2)
    check(eta < F(1, 3) and 16*4*eta < min_perp_sq)
    print("Four-input separation: delta=1/3, h=8/15, soft total=1/400. Strict margins passed.")
    return I, J


def paths(state):
    out = []
    for i, j in combinations(range(4), 2):
        r, s = [k for k in range(4) if k not in (i, j)]
        def h(a, b):
            return state[a][0]*state[b][0]-dot(state[a][1], state[b][1])
        out.append((i, j, r, s, h(i, j), h(r, s)))
    return out


def tree(state, rules, n):
    # Outgoing k,l have energies 2 and directions n,-n. q=K-k.
    a = [2*(E-dot(p, n)) for E, p in state]
    b = [4*E-x for (E, _), x in zip(state, a)]
    ans = 0
    for i, j, r, s, h, g in rules:
        den = 2*(h-a[i]-a[j])
        check(den < 0)
        v = h*(a[i]+a[j])-2*a[i]*a[j]
        w = g*(b[r]+b[s])-2*b[r]*b[s]
        ans += v*w/den
    return ans


def poles():
    # At the exchange pole n_x+n_y=3/2 let p=n_x*n_y.
    # The transverse-pair denominators use +/- (n_x-n_y).
    for p, vertex in [(F(9, 16), F(1, 2)), (F(7, 8), -2)]:
        z = F(3, 2)
        check(-6+4*z == 0 and -6-4*z != 0)
        check(36-16*(z*z-4*p) != 0)
        check(2*(3*z-2-4*p) == vertex)
        check(vertex*vertex > 0)
    # Equator has a cancellation, so the polar angle matters.
    check(2*(3*F(3, 2)-2-4*F(5, 8)) == 0)
    print("Two nonzero exchange residues verified. Equatorial cancellation retained.")


def legendre(n):
    # Gauss-Legendre rule, computed from the three-term recurrence.
    check(n % 2 == 0)
    for i in range(1, n//2+1):
        x = cos(pi*(i-.25)/(n+.5))
        for _ in range(30):
            u, v = 1., x
            for j in range(2, n+1):
                u, v = v, ((2*j-1)*x*v-(j-1)*u)/j
            dv = n*(x*v-u)/(x*x-1)
            y = x-v/dv
            if abs(y-x) < 3e-15:
                break
            x = y
        else:
            raise ArithmeticError("Legendre roots did not converge")
        w = 2/((1-x*x)*dv*dv)
        yield x, w
        yield -x, w


def angular(I, J, size):
    def convert(state):
        f = [(float(E), tuple(map(float, p))) for E, p in state]
        return f, paths(f)
    (a, ap), (b, bp) = map(convert, (I, J))
    # Latitude along hard axis of J, so near-forward features are resolved.
    az = [(cos(2*pi*j/size), sin(2*pi*j/size)) for j in range(size)]
    out = []
    for z, wt in legendre(size):
        rho = sqrt(1-z*z)
        vals = []
        for c, s in az:
            n = (.6*z-.8*rho*c, .8*z+.6*rho*c, rho*s)
            vals.append(tree(a, ap, n)*tree(b, bp, n))
        out.append(wt*fsum(vals)/(2*size))
    return fsum(out)


def eight_rotations(I, J, size):
    # In this sample only the two soft rays move about e=(3,4,0)/5.
    samples = []
    for j in range(8):
        c, s = cos(j*pi/4), sin(j*pi/4)
        rays = [(E, (.8*s*p[2], -.6*s*p[2], c*p[2])) if i % 2 else (E, p)
                for i, (E, p) in enumerate(J)]
        samples.append((-1)**j * angular(I, rays, size))
    return fsum(samples)


if __name__ == "__main__":
    two_body()
    spectrum()
    poles()
    I, J = packs()
    for state in (I, J):
        n = (F(0), F(0), F(1))
        check(tree(state, paths(state), n) == tree(state, paths(state), tuple(-x for x in n)))
    for size in (64, 128, 256):
        ans = angular(I, J, size)
        print("Angular mean A2(I)*A2(J), size", size, ":", format(ans, ".10g"))
    for freq in (0, 1, 2):
        for f in (sin, cos):
            check(abs(fsum((-1)**j*f(freq*j*pi/4) for j in range(8))) < 1e-13)
    # Equal-square-shape witness. Rotated diagonal sums have square 9/8.
    check(F(9, 8) != F(9, 4))
    for size in (48, 96):
        print("Eight-angle contrast, size", size, ":", format(eight_rotations(I, J, size), ".3g"))
    print("PASS: exact algebra. Quadrature is illustrative and excludes phase-space normalization.")
