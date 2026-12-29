"""R402. Finite synthetic checks for Route.md. No experimental data."""
from fractions import Fraction
from math import comb, log, pi, sqrt
import numpy as np
from scipy.linalg import block_diag, eigh

I = np.eye(2)
X = np.array([[0., 1.], [1., 0.]])
Z = np.diag([1., -1.])
Y = 1j*X@Z
T = pi/2
TOL = 2e-9


def near(a, b, atol=TOL):
    np.testing.assert_allclose(a, b, atol=atol, rtol=0.)


def tensor(*args):
    v = np.ones((1, 1))
    for a in args:
        v = np.kron(v, a)
    return v


def dot(a, b):
    return np.vdot(a, b).real/len(a)


def norm(a):
    return sqrt(dot(a, a))


def comm(a, b):
    return a@b-b@a


def influence(x, b):
    return norm(comm(x, b))**2/4


class Evolution:
    def __init__(self, h):
        near(h, h.conj().T)
        self.e, self.v = eigh(h)
        self.h = h

    def move(self, a, t):
        u = (self.v*np.exp(-1j*t*self.e))@self.v.conj().T
        return u.conj().T@a@u

    def measure(self, a):
        # All tested nonzero gaps are integers. Group before testing weights.
        p = abs(self.v.conj().T@a@self.v)**2/len(a)
        mu = {}
        for i, j in zip(*np.where(p > 1e-16)):
            w = self.e[i]-self.e[j]
            near(w, round(w))
            mu[round(w)] = mu.get(round(w), 0.)+p[i, j]
        near(sum(mu.values()), 1.)
        return mu


def convolution(a, b):
    c = {}
    for u, p in a.items():
        for v, q in b.items():
            c[u+v] = c.get(u+v, 0)+p*q
    return c


def match(a, b):
    assert set(a) == set(b)
    for w in a:
        near(a[w], b[w])


def bases(mu):
    """Positive Lanczos coefficients for multiplication by i*frequency."""
    freq = np.array(sorted(mu))
    state = np.sqrt([mu[k] for k in freq])
    last = np.zeros_like(state)
    coeff = []
    basis = []
    for j in range(len(mu)):
        basis.append(state)
        tail = 1j*freq*state+(coeff[-1]*last if j else 0)
        if j+1 < len(mu):
            b = np.linalg.norm(tail)
            assert b > 0
            coeff.append(b)
            last, state = state, tail/b
        else:
            near(tail, 0)
    q = np.array(basis)
    near(q @ q.conj().T, np.eye(len(q)))
    return coeff


def frame(n, compact):
    if not compact:
        p = [tensor(*([Z]*j+[X]+[I]*(n-1-j))) for j in range(n)]
        return p, tensor(*([I]*(n-1)+[Y])), tensor(*([I]*(n-1)+[X]))
    # Saturate the dimension divisor. Use a single control qubit and n
    # Clifford vectors on floor(n/2) qubits, attaching Z to the last one.
    k = n//2
    q = [tensor(*([Z]*j+[op]+[I]*(k-1-j))) for j in range(k) for op in (X, Y)]
    if n % 2:
        q.append(tensor(*([Z]*k)))
    return ([tensor(Z if i == n-1 else I, a) for i, a in enumerate(q)],
            tensor(X, np.eye(2**k)), tensor(Z, np.eye(2**k)))


def preparation(x, z, target):
    c, g = .42, .67
    ident = np.eye(len(x))
    f = z@target
    near(x@z, -z@x)
    near(f@x, x@f)
    rho = (ident+c*x)@(ident+g*f)/len(x)
    near(rho, rho.conj().T)
    vals = np.linalg.eigvalsh(rho)
    assert min(vals) > 0
    near(np.trace(rho), 1)
    near(np.trace(rho@x), c)
    near(np.trace(rho@f), g)
    near(np.trace(rho@z), 0)
    deficit = log(len(x))+vals@np.log(vals)
    near(deficit, sum(((1+u)*log(1+u)+(1-u)*log(1-u))/2 for u in (c, g)))
    return rho, g

def robust(motion, x, b, basis, tick, minimal):
    """Section 6. The timing error and an optional control tilt are independent."""
    target = motion.move(b, tick)
    quality = influence(x, target)
    assert quality <= 1+TOL
    eta = sqrt(max(0., 1-quality))
    assert abs(dot(x, motion.move(x, tick))) <= eta+TOL
    if minimal:
        last = basis[-1] if dot(basis[-1], target) >= 0 else -basis[-1]
        assert norm(target-last) <= sqrt(max(0., 2-2*sqrt(quality)))+TOL
    for t in np.linspace(-2., 2., 19):
        cur = motion.move(b, tick+t)
        q = influence(x, cur)
        residual = norm(cur-sum(dot(a, cur)*a for a in basis[:-1]))
        assert sqrt(q) <= residual+TOL
        bound = sqrt(quality*q)+eta*sqrt(max(0., 1-q))
        assert abs(dot(x, motion.move(x, t))) <= bound+TOL
        assert bound <= residual+eta+TOL
        if minimal:
            near(sqrt(q), residual*sqrt(influence(last, x)))
            assert abs(sqrt(q)-abs(dot(cur, target))) <= (
                1-sqrt(quality)+sqrt(max(0., 2-2*sqrt(quality)))+TOL)


def check(mu, compact=True, extra=False):
    coeff = bases(mu)
    d = len(coeff)
    p, x, z = frame(d+1, compact)
    if compact:
        assert len(x) == 2**(1+(d+1)//2)
    aux = {0: 1.}
    if extra:
        # A genuinely moving spectator with a nonzero stationary component.
        aux = {-2: .25, 0: .5, 2: .25}
        p = [tensor(a, I) for a in p]
        x = tensor(x, (X+Z)/sqrt(2))
        z = tensor(z, I)
    size = len(x)
    assert size % (2**(1+(d+1)//2)) == 0
    h = sum(.5j*v*p[i]@p[i+1] for i, v in enumerate(coeff))
    if extra:
        h += tensor(np.eye(size//2), Z)
    motion = Evolution(h)
    ident = np.eye(size)
    b = p[0]
    near(comm(x, b), 0)
    near(comm(z, b), 0)
    near(comm(z, h), 0)
    match(motion.measure(b), mu)
    target = motion.move(b, T)
    near(abs(dot(p[-1], target)), 1.)
    near(influence(x, target), 1.)
    rho, g = preparation(x, z, target)
    # Recover the frame from matrix derivatives without using the spectrum.
    a, basis = b, []
    for j in range(d+1):
        if j < d:
            near(comm(x, a), 0)
            near(dot(a, target), 0)
        else:
            assert norm(comm(x, a)) > 1e-5 and abs(dot(a, target)) > 1e-5
        q = a.copy()
        for old in basis:
            q = q-dot(old, q)*old
        basis.append(q/norm(q))
        near(basis[-1], p[j])
        a = 1j*comm(h, a)
    rest = h-sum(.5j*v*basis[i]@basis[i+1] for i, v in enumerate(coeff))
    for a in basis:
        near(comm(rest, a), 0)
    y = 1j*x@target
    near(y, y.conj().T)
    near(y@y, ident)
    near(y@z, -z@y)
    my, mx = motion.measure(y), motion.measure(x)
    match(my, aux)
    match(mx, convolution(mu, aux))
    assert len(mx) >= len(my)+len(mu)-1
    assert max(mx)-min(mx) == max(my)-min(my)+max(mu)-min(mu)
    if not extra:
        near(comm(h, y), 0)
    for t in np.linspace(-1.3, 2.6, 17):
        bt = motion.move(b, t)
        other = motion.move(b, .31-.2*t)
        near(bt@other+other@bt, 2*dot(bt, other)*ident)
        near(influence(x, bt), dot(bt, target)**2)
        near(np.trace(rho@z@bt), g*dot(bt, target))
        near(dot(x, motion.move(x, t)), dot(b, bt)*dot(y, motion.move(y, t)))
        if not extra:
            near(motion.move(x, t), -1j*y@motion.move(b, T+t))
    robust(motion, x, b, basis, T-.09, True)
    # A tilted control need only commute with B in the general robustness test.
    robust(motion, .96*x+.28*z, b, basis, T+.04, True)

def scales(bob, alice):
    """Exact division for rational frequency lists and weights."""
    gap = sorted(bob)[1]-min(bob)
    variants = set()
    for scale in {Fraction(b-a, gap) for a in alice for b in alice if b > a}:
        shifted = {scale*a: v for a, v in bob.items()}
        allowed = set.intersection(*[{p-w for p in alice} for w in shifted])
        left = alice.copy()
        extra = {}
        while left:
            f = min(left)-min(shifted)
            if f not in allowed:
                break
            p = left[min(left)]/shifted[min(shifted)]
            extra[f] = p
            for u, q in shifted.items():
                left[f+u] = left.get(f+u, 0)-p*q
            if min(left.values()) < 0:
                break
            left = {u: q for u, q in left.items() if q}
        else:
            if all(extra.get(-u) == q for u, q in extra.items()):
                assert convolution(shifted, extra) == alice
                variants.add(scale)
    return sorted(variants)


def failure():
    # Section 7. The minimum order still holds, but the convolution fails.
    h = block_diag(.5*tensor(Z, Y, I), 2.5*tensor(Z, Y, I)+tensor(I, I, Z))
    z, b = tensor(I, Z, I, I), tensor(I, I, Z, I)
    x = block_diag(tensor(X, I, I), tensor(X, I, X))
    motion = Evolution(h)
    target = motion.move(b, T)
    near(influence(x, target), 1)
    rho, g = preparation(x, z, target)
    assert len(motion.measure(b)) == 4
    assert norm(comm(x, 1j*comm(h, b))) > 1
    cur = motion.move(b, pi/4)
    near(dot(b, cur), 0)
    near(dot(x, motion.move(x, pi/4)), sqrt(2)/4)
    near(influence(x, cur), .5)
    near(dot(cur, target)**2, 0)
    near(np.trace(rho@z@cur), g*dot(cur, target))
    robust(motion, x, b, [b, target], T, False)
    print("Two sectors: d=1, N_B=4, C_B=0 but C_X=sqrt(2)/4, q=1/2 at pi/4.")


if __name__ == "__main__":
    for d in range(1, 6):
        law = {2*j-d: comb(d, j)/2**d for j in range(d+1)}
        near(bases(law), [sqrt(j*(d+1-j)) for j in range(1, d+1)])
        check(law)
        if d <= 3:
            check(law, compact=False)
    # At pi/2 the cosine combination and its first two derivatives vanish.
    # Its third derivative is nonzero. Consecutive frequency gaps are 6,2,6.
    law = {-7: 1/16, -1: 7/16, 1: 7/16, 7: 1/16}
    check(law, compact=False)
    check(law, extra=True)
    print("10 minimal orbits including C_B=(7 cos t + cos 7t)/8.")
    print("Dimension, derivatives, Clifford orbit, cost, switch and convolution passed.")
    print("Timing shifts and tilted controls: 380 robustness checks passed.")
    def cosine(n):
        return {-n: Fraction(1, 2), n: Fraction(1, 2)}
    assert scales(cosine(1), cosine(3)) == [3]
    mixed = convolution(cosine(2), cosine(5))
    assert scales(cosine(1), mixed) == [2, 5]
    assert scales(cosine(1), {-1: Fraction(1, 3), 0: Fraction(1, 3),
                              1: Fraction(1, 3)}) == []
    print("Exact clock ratios: unique 3, ambiguous 2 or 5, incompatible uniform triple.")
    failure()
