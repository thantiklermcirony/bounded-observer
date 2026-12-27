"""R291. A whole clock and the cost of advancing it

The finite return test
----------------------
Use the project's representation of the return law by ordinary traces
W of finite matrices, with W(I) the Hilbert dimension.
The operation labels need not form a finite set. Supply a unitary tick U
and a question P=P*=P^2 with W(P)=d and W(I)=Nd, N>=2. Suppose

    W(P U^j P (U*)^j) = 0,     j=1,...,N-1.

Each number is the squared Hilbert-Schmidt norm of P U^j P. Thus the
successive questions P_j = U^j P (U*)^j have orthogonal ranges. They
fill the room. The next question has range orthogonal to 1,...,N-1,
so is P_0. Conversely such a full clock gives exactly these returns.
Relative internal gates and the last return phase remain free. The
clock labels and their cyclic order have been recovered from the tick
and the question. One still has to supply a physical reader. A return
equal to zero is a mathematical premise, never established by finite
counts. The trace law alone selects neither P nor a reversible tick.

More generally take a complete list of N orthogonal questions P_j of
the same rank d. Define the observed mean chance of advancing as

    p = sum_j W(P_(j+1) U P_j U*)/(Nd).

This weights the whole input space equally, including all internal
states. A single prepared trajectory or a first-to-last transfer gives
no such warranty. It matters if the laboratory can access only one
state of a hidden controller.

The resource
------------
Assume continuous evolution U(t) from identity to U during one tick
with piecewise continuous Hermitian generator H(t), hbar=1. Put

    alpha=2 pi/N,    z=exp(i alpha),    Delta=|z-1|,
    Z=sum_j z^j P_j,   ||A||_2^2=Tr(A* A)/(Nd),
    L=integral ||[H(t),Z]||_2 dt,    b=L/Delta.

Here Z is a mathematical probe. No controlled Z is required. The square
under the integral for b is the sum of ||P_i H P_j||_HS^2/(Nd) times
|z^i-z^j|^2/Delta^2. These weights are 1 on neighboring clock answers
and at most the squared shortest step distance. They measure motion in
clock order. They say nothing by themselves about distances in space.
On-site energy and gates within a fixed answer are unpriced. For example
if range <=R in this order and the off-diagonal part of H has normalized
Hilbert-Schmidt norm <=J, then b<=RJ times the tick duration.

A sharp theorem for a complete clock
-----------------------------------
When p=1, every generator obeys

    L >= sqrt(alpha (2 pi-alpha)),
    b >= pi sqrt(N-1)/(N sin(pi/N)).

Every cyclic U, including arbitrary gates on each transition, admits
a time-independent generator attaining the lower bound. Every minimizer,
even a scheduled one, has the following property almost everywhere when
the clock is moving. For each i!=j, every one of the d singular values
of the block P_i H(t) P_j between the two subspaces equals

    alpha (ds/dt) / |z^(j-i)-1|,

where s is the fraction of total L already traversed. Thus minimizing
this particular transport cost forces direct couplings between every
pair of answers, no matter how local the observed tick looks.

Proof. In normalized Hilbert-Schmidt space X(t)=U(t)* Z U(t) is a
unit vector with speed ||[H,Z]||_2. Its complex inner product with its
velocity vanishes since Tr(Z* H Z-H)=0. Parameterize by normalized arc
length 0<=s<=1, suppressing stationary intervals. Its endpoint is zZ.
For beta=alpha-pi, Y(s)=exp(-i beta s) X(s) joins antipodes Z and -Z
on the real unit sphere, with constant speed sqrt(L^2+beta^2). Length
at least pi proves the bound. This is the geometric phase speed limit
applied to the operator orbit. See https://arxiv.org/abs/2305.12156 .

At equality Y follows a great semicircle. It stays unitary as a matrix,
so Y(s)=Z(cos(pi s) I + i sin(pi s) C) with C a Hermitian involution.
Indeed unitarity at s=1/2 gives C* C=I and at 1/4 gives C=C*. Hence

    X(s)=exp(i alpha s) Z exp(-2 pi i s F),   F=(I-C)/2.

Horizontality gives rank(F)=d. Differentiation with respect to real
time gives Z* H Z-H = (ds/dt)(alpha I - 2 pi U(t) F U(t)*).
Its diagonal blocks vanish. At a moving time the projection U(t) F U(t)*
therefore has every diagonal block I_d/N. Write this projection as V V*
with V an isometry from d dimensions. Each block row of V is a unitary
divided by sqrt(N). All off-diagonal blocks of V V* have singular values
1/N, which proves the assertion. Pauses can only have block-diagonal H.

For attainment write U as a shift T with unitary links A_j. Let R be
an Nth root of A_(N-1)...A_0. Change basis independently in each answer
by B_0=I, B_(j+1)=A_j B_j R*. This closes with B_N=I and replaces
each link by R. In these bases take H=K tensor I + I tensor h for a
unit tick, exp(-i h)=R. In the Fourier basis with waves z^(jk)/sqrt(N)
take K eigenvalues alpha k, k=0,...,N-1, giving exp(-iK)=T. The
commutator squared is the average squared cyclic difference of those
eigenvalues, namely alpha (2 pi-alpha). The internal root and basis
changes are an existence construction. They may depend on the unknown
device, so this does not compile black-box calls into a free Hamiltonian.

What survives noisy tests
------------------------
For all real beta, the same sphere argument gives

    L^2 + beta^2 >= acos(1-p + p cos(alpha-beta))^2.

Indeed <Z,X(1)> is the average z^(i-j) with nonnegative weights
Tr(P_i U P_j U*)/(Nd), of which fraction p is on successors. Bound the
remaining rotated real parts by 1. When L=0 the inequality follows from
p=0. A simpler explicit bound, valid at every rank d, is

    1-p >= (1 - Delta^2 b^4/4)/(1+b^2).

To see this, let c=<Z,X(1)>. Horizontality gives |1-c| <= L^2/2 by
integrating |<Z-X(s),X'(s)>| <= s L^2. Since |c-pz|<=1-p,
sqrt((1-p)^2+p Delta^2)=|1-pz|<=L^2/2+1-p. Square and rearrange.
For bounded b and increasing N this forces asymptotic mean error at
least 1/(1+b^2). The noisy bounds need not be optimal. A one-way
successor claim tested on only selected states cannot use this formula.
For example on two rails a swap between (+,j) and (-,j+1), then an
on-site rail swap, advances the entire plus rail exactly while the
minus rail retreats. Each swap layer uses bounded local action. With
the rails included in the questions the equal-weight success is 1/2
for N>2. The missing transport can be hidden in the untested inputs.

Static generators at rank one
-----------------------------
For d=1 a sharper arithmetic answer is available without assuming an
energy budget. A complete clock can be rephased to T times a global
phase. A static H commutes with its own tick. Since the spectrum of T
is simple, H is circulant after the same rephasing. With a global
energy shift removed and a unit tick its Fourier energies in turns are

    f(k)=k/N+n_k,    n_k integral.

The necessary displacements of every such H are exactly all nonzero r
whose order N/gcd(N,r) is a prime power. They can be attained together
with no other off-diagonal couplings. Write q for each maximal prime
power dividing N. The least number of neighbors per answer is
sum_q (q-1), and the least maximum distance is max_q (N/q) floor(q/2).
In particular every even clock needs a diametrically opposite coupling.
For prime-power size every static generator couples every pair.

Proof. The cyclic difference f(k+1)-f(k) equals 1/N + m_k where the
m_k are integers summing to -1. If displacement r is absent then the
Fourier coefficient at r of this difference vanishes. Hence the integer
polynomial sum_k m_k x^k vanishes at z^r. For order p^a its cyclotomic
factor has value p at x=1, impossible since the polynomial takes value
-1. For attainment choose a_q inverse to N/q modulo q, 0<a_q<q. Put

    f(k)=sum_q ((a_q k) mod q)/q.

This differs from k/N by an integer by the Chinese remainder theorem.
Each term is q-periodic, giving only displacements divisible by N/q.
Those are precisely the required classes. This gives a realization by
independent smaller clocks. The sparse and minimum-L generators induce
the very same tick. For N with several prime divisors their continuous
behavior must differ.

There is an exact price for this sparsity. Put u_q=a_q/q. Among static
rank-one clocks with the minimum number of neighbors, the least L is

    2 pi sqrt(sum_q u_q (1-u_q)).

Indeed Fourier support on just those classes makes f a constant plus
one real function per residue k mod q. Comparing to the displayed
construction at configurations differing in just one residue shows
each function differs from its constructed term by a constant and an
integer-valued function. Its cyclic increment has mean zero and lies
in u_q + Z. Such a variable has variance at least u_q (1-u_q), by
averaging (x-u_q)(x-u_q+1)>=0. Uniform k makes the residues independent.
Variances add, and the displayed construction takes only the two nearest
values for each increment. This proves both the cost and its attainment.

The same sparse construction also minimizes energy width in this class.
Each independent residue function has q distinct values spaced by at
least 1/q in turns, hence width >=1-1/q. The widths add because all
combinations occur. Thus the least sparse-generator width in radians
per tick is 2 pi sum_q (1-1/q), compared with 2 pi (1-1/N) without the
sparsity constraint. Either width is reached by its displayed generator.

For higher rank a useful necessary condition survives. In the gauge
T tensor R choose R scalar on each distinct eigenspace of the product
of the links. H commutes with U^N, so restrict to such a space of
multiplicity h. Fourier blocks of H exist there because it commutes
with T on that sector. Their traces in turns, up to a constant, are
h k/N + integers. The previous difference polynomial now has value
-h at 1. If any displacement of order p^a is absent in H its cyclotomic
factor divides this polynomial. Therefore if displacements from s
distinct powers of the same prime p are absent, p^s divides EVERY
such multiplicity h. In particular one simple product eigenvalue
suffices for all the rank-one support obstructions. No converse for
degenerate products is assumed.

Context and limits
------------------
The earlier R182 Energy section 4 obtains a cyclic sector at minimum
energy from delayed reversals. R286 oscillator uses a shift with gates
on links. R289 measures returns of unit questions. Here a complete
clock is crucial. A clock subspace invariant only at integer times may
leak between ticks, invalidating the autonomous argument on that
subspace. R225's smooth signal cone and R254's common-speed premises
are not consequences of this finite calculation.

Universal perfect transfer on circulants and its spectral description
appear in https://arxiv.org/abs/1310.3885 . The closest support result,
https://arxiv.org/abs/1701.04145 , treats completeness for prime,
prime-squared and power-of-two sizes, among other results. Infinite-line
walk indices are studied in https://arxiv.org/abs/0910.3675 and many-body
ring shifts in https://arxiv.org/abs/2402.07990 . Here the clock answers
form a direct sum of spaces. A many-body permutation of tensor factors
is a different experiment. No priority or physical verification claimed.
"""

from math import gcd, pi, sqrt, sin
import numpy as np


def check(actual, expected):
    np.testing.assert_allclose(actual, expected, rtol=0, atol=5e-11)


def factors(n):
    p = 2
    while p*p <= n:
        q = 1
        while n % p == 0:
            n //= p
            q *= p
        if q > 1:
            yield q
        p += 1
    if n > 1:
        yield n


def static(n):
    k = np.arange(n)
    sparse = np.zeros(n)
    variance = degree = 0
    for q in factors(n):
        a = pow(n//q, -1, q)
        sparse += ((a*k) % q)/q
        variance += (a/q)*(1-a/q)
        degree += q-1
    check(np.exp(-2j*pi*sparse), np.exp(-2j*pi*k/n))
    check(np.ptp(sparse), sum(1-1/q for q in factors(n)))
    needed = {int(r) for r in range(1, n) if len(list(factors(n//gcd(n, r)))) == 1}
    support = set(np.flatnonzero(abs(np.fft.ifft(sparse)) > 1e-10)) - {0}
    assert support == needed and degree == len(support)
    assert max(min(r, n-r) for r in support) == max((n//q)*(q//2) for q in factors(n))
    check(np.mean((np.roll(sparse, -1)-sparse)**2), variance)
    h = np.fft.ifft(2*pi*k/n)
    chord = abs(np.exp(2j*pi*k/n)-1)
    check(abs(h[1:])*chord[1:], 2*pi/n)
    dense = sqrt(np.sum(abs(h*chord)**2))
    check(dense**2, (2*pi/n)*(2*pi-2*pi/n))
    return degree, dense, 2*pi*sqrt(variance)


def evolution(H):
    eig, V = np.linalg.eigh(H)
    return (V*np.exp(-1j*eig))@V.conj().T


def assess(n, d, gates):
    M = n*d
    idx = np.arange(M)//d
    alpha = 2*pi/n
    phases = np.exp(1j*alpha*idx)
    U = np.eye(M)
    L = 0
    for H in gates:
        L += np.linalg.norm(H*phases-phases[:, None]*H)/sqrt(M)
        U = evolution(H)@U
    advance = (idx[:, None]-idx) % n == 1
    p = float(np.sum(abs(U[advance])**2)/M)
    if abs(p-1) < 1e-12:
        p = 1.
    delta = 2*sin(pi/n)
    b = L/delta
    assert 1-p+1e-11 >= (1-delta**2*b**4/4)/(1+b**2)
    beta = np.r_[np.linspace(-pi, pi, 257), alpha-pi]
    ang = np.arccos(np.clip(1-p+p*np.cos(alpha-beta), -1, 1))
    assert np.max(ang**2-beta**2) <= L**2+1e-10
    return p, L, U


def random_H(rng, d):
    A = rng.normal(size=(d, d))+1j*rng.normal(size=(d, d))
    return (A+A.conj().T)/(2*sqrt(d))


def with_links(n, d, rng):
    k = np.arange(n)
    waves = np.exp(2j*pi*np.outer(k, k)/n)/sqrt(n)
    K = (waves*(2*pi*k/n))@waves.conj().T
    internal = random_H(rng, d)
    H = np.kron(K, np.eye(d))+np.kron(np.eye(n), internal)
    B = np.zeros_like(H)
    for j in range(n):
        part = slice(j*d, (j+1)*d)
        B[part, part] = evolution(random_H(rng, d))
    H = B@H@B.conj().T
    p, L, U = assess(n, d, [H])
    check(p, 1)
    check(L**2, (2*pi/n)*(2*pi-2*pi/n))
    T = np.roll(np.eye(n), 1, axis=0)
    check(U, B@np.kron(T, evolution(internal))@B.conj().T)
    for r in range(1, n):
        singular = np.linalg.svd(H[:d, r*d:(r+1)*d], compute_uv=False)
        check(singular, pi/(n*sin(pi*r/n)))
    # At times short of a complete tick the same generator has errors.
    for t in (.05, .67, .91, .999):
        assess(n, d, [t*H])


def two_rails(n):
    swaps = []
    for shift in (1, 0):
        S = np.zeros((2*n, 2*n))
        for j in range(n):
            a, b = 2*j, 2*((j+shift) % n)+1
            S[a, b] = S[b, a] = 1
        swaps.append(pi/2*(np.eye(2*n)-S))
    p, L, U = assess(n, 2, swaps)
    check(p, .5)
    check(L/(2*sin(pi/n)), pi/2)
    check(U[::2, ::2], np.roll(np.eye(n), 1, axis=0))
    check(U[1::2, 1::2], np.roll(np.eye(n), -1, axis=0))


if __name__ == "__main__":
    rng = np.random.default_rng(291)
    print("size  minimum degree  minimum L  L at minimum degree")
    for n in range(2, 257):
        d_min, cost, sparse_cost = static(n)
        if n in {4, 6, 8, 10, 12, 15, 27, 30, 60, 105, 210}:
            print(f"{n:4d} {d_min:15d} {cost:10.6f} {sparse_cost:20.6f}")
    for n in range(3, 19):
        two_rails(n)
        for d in (1, 2, 3):
            with_links(n, d, rng)
            for scale in (.1, .5, 1.):
                assess(n, d, [scale*random_H(rng, n*d) for _ in range(2)])
    print("255 sizes, 48 linked clocks, 336 imperfect trials and 16 two-rail tests passed.")
