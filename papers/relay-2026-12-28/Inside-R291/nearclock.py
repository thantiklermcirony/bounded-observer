"""A finite-ring obstruction, sharp at bounded action.

The room is a direct sum of N >= 2 clock positions of dimension d.
S sends each to the next with arbitrary unitary links. U is generated
by a piecewise continuous Hermitian H(t) with only on-site and cyclic
nearest-neighbor blocks. No spatial homogeneity is needed. Put

  A = integral (lambda_max(H)-lambda_min(H)) dt / hbar,
  a = pi/N,    b = pi-a,
  X = {2 k a - b for k=0,...,N-1},   D = 2 max_X |sin x|,
  K = sin(a)/D.

The following bounds hold for every hidden dimension and global phase.

  ||U-S||_op >= 2 sin(max(0, b-K A)/2).

If b-K A >= pi/2, some pure input gives ORTHOGONAL outputs for U and
S. This state can depend on both transformations. In particular a
bounded width-time action forces maximal single-use distinguishability
on sufficiently long rings. An exact shift needs A >= b/K ~ 2N.

For the plain shift tensor identity the norm bound is attained by a
static nearest-neighbor H for every budget

  0 <= A <= D min_{x in X, x >= 0} (b+x)/(sin a+sin x).

This includes 0 <= A <= D. No sharpness is claimed beyond the stated
interval or for arbitrary prescribed link products. Allowing scalar
energy offsets is essential for the fixed-phase attainment as written.

Finite proof
------------
Let Z be the clock phase diag(exp(2 i j a)) tensored with identity,
so Z S Z* = exp(2 i a) S. Interpolate

  H_l = (1-l) H + l Z H Z*,     0 <= l <= 1.

Write U_l for the corresponding final propagator. Its determinant
is independent of l since the traces agree at all times. The path
M_l = exp(-2 i a l) S* U_l has conjugate endpoints M_1=Z M_0 Z*,
and det(M_l)=exp(-2 pi i d l) det(M_0). Some M_l must have eigenvalue
-1. Otherwise the principal matrix logarithm is continuous all along
the path with equal traces at the endpoints, contradicting this
nonzero determinant winding. This step uses no locality.

Pick a unit eigenvector v there and the nearest endpoint e=0 or 1.
On the real unit sphere the angle of U_l v from exp(2 i a e) S v
is pi-2 a |l-e|. The angle of U_l v from U_e v is at most

  |l-e| integral ||Z H Z* - H||_op dt / hbar

by following the interaction-picture path U_e(t)* U_l(t) v.
The triangle inequality and |l-e|<=1/2 therefore give an endpoint
angle at least b minus half this integral. The endpoint error norm
equals ||U-S|| at either end. Chord length gives the stated bound
once the following elementary inequality is proved.

For any unit w let f(j)=<w,Z^j H Z^(-j) w>. Nearest-neighbor support
gives f(j)=c+u cos((2j-1)a)+v' sin((2j-1)a) with real coefficients.
Each f(j) lies between the extreme eigenvalues of H. Comparing j
with 1-j yields width(H) >= 2 |v'| max_j |sin((2j-1)a)| = D |v'|.
Here reflecting X about pi preserves the absolute sine values.
Thus |f(1)-f(0)|=2 |v'| sin a <= 2 K width(H). Taking the supremum
over w proves the required operator inequality. N=2 works as well.
On-site terms can even be ignored by applying it to H minus any
block-diagonal matrix. For extra arbitrary couplings E add half the
integrated width of E in radians to K A, using ||Z E Z*-E||<=width(E).

Apply the bound also to every scalar phase times S. If all distances
are at least sqrt(2), the eigenvalues of S* U cannot lie in an open
semicircle. Their convex hull contains zero by planar separation.
A pure superposition of eigenvectors with those convex weights as
probabilities has <v,S* U v>=0. This proves the operational statement
without any external entanglement. It requires access to coherent
whole-ring inputs, unlike a mean position-advance test.

Attainment
----------
For S=T tensor I, T the plain cyclic shift, write mu=A/D. In units
of hbar per tick use the static generator

  H = b I + mu (exp(-i b) S* - exp(i b) S)/(2 i).

On eigenvalue exp(-2 i k a) of S the energy is b + mu sin x with
x=2 k a - b. This has width A. By the defining threshold for mu,
mu sin x - x <= b - mu sin a on the nonnegative half of X. Also
x - mu sin x <= b - mu sin a, by convexity on [0,b] and the endpoint
values 0 and b - mu sin a >= 0. Symmetry handles negative x. Equality
occurs at b, proving sharpness, and mu<=1 always meets the threshold
since sin x<=x and sin a=sin b<=b. The threshold on A is at least
D b/(1+sin a), tending to 2 pi. Thus for any fixed 0<=A<2 pi and
sufficiently large N the minimum error has the expansion
2 - pi^2 (1+A/2)^2/(4 N^2) + O(N^(-4)).

The winding proof is finite, without importing a walk index theorem.
For related context see R291 locality.py, the infinite-line walk
index in https://arxiv.org/abs/0910.3675 and the many-body ring
problem in https://arxiv.org/abs/2402.07990 . The full-space norm
and the integrated spectral width here differ from the trace-average
transport resource in locality.py. No device claim or priority claim.
"""

from math import pi, sin, sqrt
import numpy as np


def constants(n):
    a = pi/n
    b = pi-a
    x = 2*a*np.arange(n)-b
    D = 2*max(abs(np.sin(x)))
    limit = D*min((b+y)/(sin(a)+sin(y)) for y in x if y >= -1e-13)
    return b, D, sin(a)/D, limit


def bound(n, action):
    b, _, K, _ = constants(n)
    return 2*sin(max(0., b-K*action)/2)


def norm(M):
    return np.linalg.norm(M, ord=2)


def evolve(H):
    w, V = np.linalg.eigh(H)
    return (V*np.exp(-1j*w))@V.conj().T


def check_sharp(n):
    T = np.roll(np.eye(n), 1, axis=0)
    b, D, _, last = constants(n)
    assert D <= last+1e-12
    V = np.exp(1j*b)*T
    for action in (0., D/3, D, (D+last)/2, last):
        H = b*np.eye(n)+(action/D)*(V.conj().T-V)/(2j)
        assert abs(np.ptp(np.linalg.eigvalsh(H))-action) < 1e-11
        assert abs(norm(evolve(H)-T)-bound(n, action)) < 1e-11


def random_check(n, d, rng):
    size = n*d
    positions = np.arange(size)//d
    phase = np.exp(2j*pi*positions/n)
    Z = np.diag(phase)
    z = np.exp(2j*pi/n)
    S = np.zeros((size, size), complex)

    def noise(m):
        return rng.normal(size=(m, m))+1j*rng.normal(size=(m, m))

    for j in range(n):
        S[np.ix_(positions == (j+1) % n, positions == j)] = np.linalg.qr(noise(d))[0]
    assert norm(Z@S@Z.conj().T-z*S) < 1e-12
    distance = np.abs(positions[:, None]-positions)
    allowed = np.minimum(distance, n-distance) <= 1
    gates, action = [], 0.
    b, _, K, _ = constants(n)
    for width in (.37, .51, .71):
        M = noise(size)*allowed
        H = M+M.conj().T
        H *= width/np.ptp(np.linalg.eigvalsh(H))
        G = Z@H@Z.conj().T
        assert norm(G-H) <= 2*K*width+1e-12
        gates.append((H, G))
        action += width
    angles = []
    for t in np.linspace(0, 1, 8*d+1):
        U = np.eye(size)
        for H, G in gates:
            U = evolve((1-t)*H+t*G)@U
        M = np.exp(-2j*pi*t/n)*S.conj().T@U
        angles.append(np.angle(np.linalg.det(M)))
        if t == 0:
            first = M
            actual = norm(U-S)
            assert actual >= bound(n, action)-1e-11
            if b-K*action >= pi/2:
                phases = np.sort(np.angle(np.linalg.eigvals(M)))
                assert max(np.diff(np.r_[phases, phases[0]+2*pi])) <= pi+1e-11
    assert norm(M-Z@first@Z.conj().T) < 1e-11
    assert abs(np.ptp(np.unwrap(angles))/(2*pi)-d) < 1e-11
    assert np.unwrap(angles)[-1] < angles[0]


if __name__ == "__main__":
    rng = np.random.default_rng(291)
    for n in range(2, 25):
        check_sharp(n)
    for n in (2, 3, 4, 7, 10):
        for d in (1, 2, 3):
            random_check(n, d, rng)
    print("115 sharpness cases and 15 inhomogeneous three-stage linked clocks passed.")
    print(" N    norm floor A=1   orthogonal through A   exact shift needs A >=")
    for n in (2, 3, 4, 8, 12, 16, 32, 64, 128):
        b, _, K, _ = constants(n)
        print(f"{n:3}      {bound(n, 1.):.8f}          {(b-pi/2)/K:10.5f}"
              f"              {b/K:10.5f}")
