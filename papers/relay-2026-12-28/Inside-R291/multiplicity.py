"""R291. The exact internal dimension of a finite-range static clock

The range theorem below treats a prescribed radius and every clock
size. We first solve the separate question of a single missing coupling.

Take the full Hilbert space C^N tensor C^d, N>=2, and tick T tensor I_d,
where T advances by one position modulo N. Allow any static Hermitian
generator H for a unit tick, exp(-iH)=T tensor I_d. A missing displacement
r (0<r<N) means an entire d by d block from j to j+r vanishes. This then
holds for all j by commutation with the tick. It includes -r by adjoints.
No bound on energy, numerical precision or other couplings is imposed.

Classification
--------------
Write q=N/gcd(N,r). A generator omitting r exists exactly as follows.

* If q has at least two distinct prime factors, always.
* If q=p^a, exactly when p divides d, with three exceptions. For
  q=N in {2,3,4} omission is impossible for every d.

Thus the opposite block at N=4 can disappear iff d is even. At prime
N>=5 any chosen pair of opposite displacements can disappear for d=N.
This is an individual test. Removing every such displacement at once
would leave a block diagonal generator incapable of moving the clock.

Reduction
---------
Use Fourier waves exp(2 pi i j k/N)/sqrt(N). Every H is block diagonal
in k, with blocks in turns H_k/(2 pi)=(k/N)I+D_k. Each D_k is Hermitian
with integer spectrum. Conversely any such list works. With w=exp(2 pi i
r/N), the missing-block condition is

    sum_k w^k D_k = I/(1-w).                                      (1)

The cyclic increment of tr(H_k/(2 pi)) has form d/N + n_k, with
integers summing to -d. Thus the integer polynomial sum n_k x^k must
vanish at w. Its cyclotomic factor Phi_q has value p at 1 for q=p^a,
and 1 otherwise, by factoring (x^q-1)/(x-1) and induction. For several
forbidden frequencies F closed under negation, let f be the product
of Phi_q over DISTINCT orders in F. Then m=f(1) divides d, since all
those factors divide the same polynomial.

For N=2 or 3 a missing primitive displacement forces all Fourier blocks
H_k equal. Their spectra have different residues in turns. For N=4 a
missing primitive displacement gives D_0-D_2=I/2 by taking the Hermitian
part of (1), again impossible. More generally the remaining displacements
cannot all lie in a proper subgroup, since exponentiation preserves cosets.

Constructions
-------------
It suffices to use d=m and repeat by direct sums. Define

    g(x)=(m-f(x))/(1-x)=sum_k g_k x^k.

The coefficients are integers, padded with zeros through k=N-1. For
every forbidden frequency the scalars g_k/m solve (1). When m=1 this
is already a generator. Otherwise we realize their scalar Fourier
components using integer-spectrum matrices.

Case 1. The least common multiple Q of the orders is less than N.
In this case we can omit ALL displacements of every requested order.
Since deg f <= Q-1, group k by residues h mod Q. Make the matrix sum
at h equal to A+(g_h/m)I where A=diag(0,...,m-1). The constant A
contributes nothing to (1). Two available positions per residue suffice.
Write g_h/m=b+t with b integral and 0<=t<1. A rank-one update A+vv*
has eigenvalues j+t for j=0,...,m-1 when

    |v_l|^2 = - product_j(l-j-t) / product_(j!=l)(l-j).

These numbers are nonnegative by interlacing. The characteristic
polynomials agree by evaluation at each l and their common leading term.
The trace of vv* is mt, an integer. Conjugate A and vv* by the same
unitary diagonalizing their sum in the stated order. Add bI to the
second matrix. Use them at h and h+Q, and zero at other positions.

Case 2. There is a residue a such that C=F+a is disjoint from -C.
Below F contains the nonzero forbidden indices, including their negatives.
For F={1,-1} up to multiplication by a unit, N>=5 and N!=6, use a=2
up to the same unit. The sets are then {1,3} and {-1,-3}. This covers
the remaining primitive prime-power cases. The construction also applies
to any F meeting this disjointness test, regardless of the orders.

Put s=|F| and M=128 m s^2. Split g_k=m b_k+u_k with 0<=u_k<m.
Set t_k=u_k/m. We need D_k with a fixed diagonal plus (g_k/m)I and
zero off-diagonal Fourier coefficients at F. First omit b_k I. Use a
Hermitian arrowhead matrix with diagonal

    (m-1)M+t_k,   beta_j=(2j-1)M+t_k  for 1<=j<m.

Its only off-diagonal entries are w_j in the first row and conjugates
in the first column. Demand eigenvalues lambda_0=u_k, lambda_l=2lM
for 1<=l<m. The diagonal already gives the correct trace. Take

    |w_j|^2 = - product_l(beta_j-lambda_l) /
                    product_(h!=j)(beta_j-beta_h).

Strict interlacing gives positivity. Characteristic polynomials agree
at every beta_j, with identical two leading coefficients, proving the
claim for ANY phases. Adding back b_k I preserves integer spectrum.

For each j the lengths |w_j| relative to the u=0 length have ratios
r_k with |r_k-1|<=1/(64s^2). In the product for the squared ratio the
factor at l=0 is within m/M of 1 and each of the other m-1 factors
within 1/M of 1. Thus 1-2m/M <= r_k^2 <= exp(2m/M), which suffices.
Choose phases independently for each j by the following lemma.

Phase lemma. For real r within those bounds, there are complex numbers
of lengths r_k with all Fourier coefficients at F zero. Use Fourier
coefficients with positive exponent. Seek exp(2 pi i a k/N)(x_k+i y_k)
with x=sqrt(r^2-y^2) componentwise. Let J multiply Fourier coefficients
by i on C, by -i on -C and by zero elsewhere. J preserves reality,
kills constants and has sup norm <=2s. On the real sup ball of radius
1/(8s), solve y=J(x-1). Here x>1/2 and |x-r|<=y^2, so the map has
norm <=1/(16s) and Lipschitz constant <=1/2. The fixed point exists
by contraction. On C, the coefficient of x+i y is zero as required.
The conjugate row works too because F=-F. This proves (1) exactly.

The construction allows complex Hermitian couplings. Its large M is
a sufficient choice with no optimization. Existence is proved above.
Floating point checks below verify examples only.

A sharp range theorem for arbitrary N
-------------------------------------
Take an integer R with 1<=R<=floor(N/2). Now require EVERY block at
cyclic step distance larger than R to vanish at once. For each order
q>1 dividing N put

    D_q = (N/q) max {j : 1<=j<=q/2 and gcd(j,q)=1},
    L_q = ceil(D_q/R).

D_q is the furthest displacement of order q. The exact necessary and
sufficient condition is

    d_min divides d,    d_min = product_(p^a divides N) p^(L_(p^a)-1).

The product uses every prime power dividing N, including lower powers
of a prime. Thus at prime N the exact minimum is
N^(ceil(floor(N/2)/R)-1). At R=1 the minima for N=4,5,6,7,8,9 are
2,5,12,49,64,243. The construction is an existence proof at unrestricted
energy. Dimension can grow rapidly. At R=0 no tick is possible.

Necessity. Write E_k=H_k/(2 pi) and let lambda_i(k) be its eigenvalues
in turns. Its matrix entries as functions of k have Fourier frequencies
of distance at most R. Thus T_j(k)=tr(E_k^j) has frequencies of distance
at most jR. The integer Laurent polynomial

    A(X)=sum_(k,i) X^(N lambda_i(k))

has value Nd at 1. At a primitive q-th root w=exp(2 pi i r/N) with
distance D_q the jth iterate of X d/dX applied to A equals

    N^j sum_k w^k T_j(k),

because N lambda_i(k) equals k modulo N. This vanishes for j<L_q,
including j=0 where T_0=d. Hence Phi_q^L_q divides A after clearing
negative powers. All these factors multiply. Evaluation at 1 and
division by N proves the stated divisibility.

There is also a necessary spectral width. The largest exponent minus
the smallest is N times the width in turns, at least the degree of
the product. Thus the width in radians per tick is at least
(2 pi/N) sum_(q|N, q>1) phi(q) L_q, where phi is Euler's totient.
Attainability of this width is not claimed. At nearest-neighbor
range, N=12 already requires d a multiple of 3456.

A quick lower bound uses only finite differences. Whenever all T_j are
constant through order l, the polynomial sum_i binom(lambda_i(k)-k/N,l)
in k is integer-valued. Indeed expanding the binomial gives such a
polynomial by constancy of the power sums, and the spectra extend
periodically to every integer k. Its lth forward difference is
(-1)^l d/N^l, proving N^l divides d. The premise holds if lR<min_q D_q.
For each nonzero frequency, the omitted furthest frequency of the same
order forces its omission by cyclotomic conjugacy since T_j is rational.

Sufficiency, step 1. Choose d=d_min. We first build spectra satisfying
all required trace constraints. Write P_p for the largest power of p
dividing N. For every q=p^a dividing N take L_q base-p digits of weight

    c_(p,a)=(N/P_p) p^(a-1).

Reserve one digit per prime power. The other digits x form a mixed
radix index I(x)=0,...,d-1 in any fixed order. For fixed x the reserved
digits address every residue modulo N once through their weighted sum.
This is the Chinese remainder theorem since N/P_p is invertible modulo
P_p and kills every other primary component. For each k choose those
digits to put the full weighted sum S(k,x) in residue k. Propose

    lambda_x(k)=M I(x) + S(k,x)/N

with M a large positive integer. These have the required residues. Also
A is a product over digits of polynomials 1+X^b+...+X^((p-1)b), where b
is the weight c_(p,a) plus NM times the place value of that digit in
I, with place value zero on reserved digits. For each order q and each
exact prime power p^a in q, a primitive q-th root w satisfies that w^b
has order p for ALL digits at (p,a). Thus A vanishes there to order
at least sum_(p^a exactly in q) L_(p^a), which is >= L_q. For a
composite q with multiple prime divisors, every D_(p^a) is at least
N/4 and D_q<=N/2. Indeed order 2 reaches N/2, an odd prime power u
reaches N(u-1)/(2u), and a power u of two above 2 reaches N(1/2-1/u).
This proves the inequality, with equality automatic for prime powers.
The derivative identity above now says every T_j
has exactly the required support containment.

Sufficiency, step 2. The following local realization lemma converts
these numbers to matrices. For fixed N,d,R, any real spectra sufficiently
near the constant simple spectrum (0,1,...,d-1) and satisfying the trace
constraints through order d come from a Hermitian matrix sequence of
range R. The neighborhood is allowed to depend on all three parameters.
Applying it to lambda_x(k)/M for large M and scaling back gives H.
Direct sums give every multiple of d_min.

Proof of the lemma. At each k, power sums T_1,...,T_d are smooth local
coordinates on the ordered spectra since the derivative is a scaled
Vandermonde matrix. In these coordinates the trace constraints are
linear. At constant spectrum their tangent space at positive frequency
r<=floor(N/2) has dimension max(0,d-l) per real harmonic where

    l=ceil(r/R)-1.

Indeed the first min(d,l) moment coefficients vanish. Frequency zero
has dimension d. We show the differential of the spectrum map from
range-R Hermitian matrices is onto this constrained tangent space.
The finite-dimensional submersion theorem then gives the lemma.

Choose a real symmetric tridiagonal J with every off-diagonal neighbor
entry epsilon>0 small and spectrum exactly 0,...,d-1. Such a J near the
diagonal matrix exists by the implicit function theorem on its diagonal
entries, whose eigenvalue derivative at epsilon=0 is the identity.
Write J=V diag(0,...,d-1) V^T with V real orthogonal. For each l<d
the d-l vectors with components

    w_u(i)=V_(u,i) V_(u+l,i),   u=0,...,d-1-l,

are independent for sufficiently small epsilon. To verify, the (u,u+l)
entry of (zI-J)^(-1), divided by epsilon^l, tends to
1/product_(a=u,...,u+l)(z-a). This follows by expanding the resolvent
about the diagonal. The first possible term is the unique path of
l neighboring hops. The expansion is uniform on small fixed circles
around individual integers. Taking residues gives the limits of
w_u(i)/epsilon^l, supported on u,...,u+l and nonzero at i=u. Their
first d-l columns are triangular with nonzero diagonal.

Put theta=2 pi k/N, B_k=diag(exp(i R u theta)), and E_k=B_k J B_k*.
This base point has range R and constant spectrum. For r>0 and l<d
put s=r-lR in 1,...,R. Vary E_k by

    eta exp(i s theta) |u><u+l| + adjoint.

The first-order eigenvalue changes are
2 Re(eta exp(i r theta)) w_u(i), by conjugation with B_k. Real and
imaginary eta give both harmonics whenever both exist, and real eta
suffices for r=N/2. The independent vectors already reach the required
dimension. Ordinary constant diagonal variations cover frequency zero
by the l=0 independence. This proves surjectivity and the lemma.

The formula also applies to arbitrary unitary links around the cycle.
Make all links equal to a fixed Nth root of their ordered product by
a blockwise change of basis as in locality.py. Choose the root scalar
on each distinct product eigenspace. Every static generator commutes
with the Nth power of its own tick and hence respects these sectors.
Subtracting a scalar per sector reduces each to T tensor identity and
does not change off-diagonal support. The divisibility must therefore
hold separately for every product eigenvalue multiplicity, and direct
sums followed by the inverse basis change suffice. The result describes
all inputs in the full Hilbert space. It allows no uncounted levels
outside that space and does not bound the energy needed to use them.
"""

from math import gcd, lcm, pi
import numpy as np


def quotient(a, b):
    a = list(a)
    c = [0]*(len(a)-len(b)+1)
    assert b[-1] == 1
    for j in reversed(range(len(c))):
        c[j] = a[j+len(b)-1]
        for k, value in enumerate(b):
            a[j+k] -= c[j]*value
    assert not any(a)
    return c


def cyclotomic(n):
    a = [-1]+[0]*(n-1)+[1]
    for j in range(1, n):
        if n % j == 0:
            a = quotient(a, cyclotomic(j))
    return a


def data(n, forbidden):
    orders = sorted({n//gcd(n, k) for k in forbidden})
    f = [1]
    for q in orders:
        f = np.convolve(f, cyclotomic(q)).tolist()
    m = sum(f)
    g = quotient([f[0]-m]+f[1:], [-1, 1])
    return m, lcm(*orders), np.array(g+[0]*(n-len(g)))


def residues(centers, targets):
    return np.array([-np.prod(x-targets)/np.prod(x-centers[centers != x])
                     for x in centers])


def grouped(n, Q, m, g):
    A = np.arange(m, dtype=float)
    blocks = np.zeros((n, m, m))
    for j in range(Q):
        b, rem = divmod(g[j], m)
        v = np.sqrt(residues(A, A+rem/m))
        B = np.outer(v, v)
        _, V = np.linalg.eigh(np.diag(A)+B)
        blocks[j] = V.T@np.diag(A)@V
        blocks[j+Q] = V.T@B@V + b*np.eye(m)
    return blocks


def phase(r, a, F):
    n = len(r)
    C = {(k+a) % n for k in F}
    assert not (C & {(-k) % n for k in C})
    mult = np.zeros(n, complex)
    for k in C:
        mult[k], mult[-k] = 1j, -1j
    y = np.zeros(n)
    for _ in range(55):
        x = np.sqrt(r*r-y*y)
        y = np.fft.fft(mult*np.fft.ifft(x-1)).real
    return np.exp(2j*pi*a*np.arange(n)/n)*(np.sqrt(r*r-y*y)+1j*y)


def arrow(n, m, g, a, F):
    M = 128*m*len(F)**2
    blocks = np.zeros((n, m, m), complex)
    centers = 2*np.arange(1., m)-1
    ladder = 2*np.arange(m, dtype=float)
    lengths = []
    for k in range(n):
        t = (g[k] % m)/m
        blocks[k] = np.diag(np.r_[m-1, centers]*M+g[k]/m)
        # Use units of M for the product, keeping magnitudes moderate.
        lengths.append(np.sqrt(residues(centers+t/M,
                                         ladder+np.r_[m*t/M, np.zeros(m-1)])))
    base = np.sqrt(residues(centers, ladder))
    for j, b in enumerate(base):
        r = np.array(lengths)[:, j]/b
        assert max(abs(r-1)) <= 1/(64*len(F)**2)
        blocks[:, 0, j+1] = M*b*phase(r, a, F)
        blocks[:, j+1, 0] = blocks[:, 0, j+1].conj()
    return blocks


def verify(n, forbidden):
    F = {i % n for j in forbidden for i in (j, -j)}
    m, Q, g = data(n, F)
    if m == 1:
        blocks = g[:, None, None]
    elif Q < n:
        blocks = grouped(n, Q, m, g)
    else:
        a = next(i for i in range(n)
                 if all((2*i+x+y) % n for x in F for y in F))
        blocks = arrow(n, m, g, a, F)
    eig = np.linalg.eigvalsh(blocks)
    err = np.max(abs(eig-np.rint(eig)))
    spectrum = blocks+np.arange(n)[:, None, None]/n*np.eye(m)
    hoppings = np.fft.ifft(spectrum, axis=0)
    miss = np.max(abs(hoppings[sorted(F)]))
    assert max(err, miss) < 3e-8
    return m, err, miss


def clock_digits(n, R):
    # Each tuple is (base, increment in the unwrapped count, repetitions).
    ans = []
    for q in range(2, n+1):
        if n % q:
            continue
        p = sum(cyclotomic(q))
        if p == 1:
            continue
        P = q
        while n % (p*P) == 0:
            P *= p
        D = (n//q)*max(u for u in range(1, q//2+1) if gcd(q, u) == 1)
        ans.append((p, n//P*(q//p), (D+R-1)//R))
    return ans


def digit_spectrum(n, R, M):
    # Exact integer sums for the proposed spectra. Keep this check small.
    base = [0]
    extra = [0]
    for p, step, L in clock_digits(n, R):
        base = [v+j*step for j in range(p) for v in base]
        for _ in range(L-1):
            extra = [v+j*step for j in range(p) for v in extra]
    lookup = {v % n: v for v in base}
    assert len(lookup) == n
    rows = [[v+lookup[(k-v) % n]+n*M*i for i, v in enumerate(extra)]
            for k in range(n)]
    for j in range(1, (n//2+R-1)//R):
        powers = [sum(v**j for v in row) for row in rows]
        for r in range(j*R+1, n//2+1):
            # Exact divisibility via a monic remainder calculation.
            poly = cyclotomic(n//gcd(n, r))
            div = quotient(powers, poly)
            assert len(div) > 0
    return np.array(rows, dtype=float)/(M*n)


def matrix_check(n, R, M=4096):
    # Solve the local interpolation equations by Newton iteration.
    target = digit_spectrum(n, R, M)
    d = target.shape[1]
    J = np.diag(np.arange(d, dtype=float))
    J += .18*(np.eye(d, k=1)+np.eye(d, k=-1))
    for _ in range(8):
        vals, V = np.linalg.eigh(J)
        J += np.diag(np.linalg.solve((V*V).T, np.arange(d)-vals))
    theta = 2*pi*np.arange(n)/n
    B = np.exp(1j*R*theta[:, None]*np.arange(d))
    E = B[:, :, None]*J*B[:, None, :].conj()
    dirs = []
    for r in range(n//2+1):
        dist = (r-1)//R if r else 0
        for u in range(d-dist):
            for eta in ([1] if r == 0 or 2*r == n else [1, 1j]):
                W = np.zeros_like(E)
                W[:, u, u+dist] = eta*np.exp(1j*(r-R*dist)*theta)
                dirs.append(W+W.conj().transpose(0, 2, 1))
    dirs = np.array(dirs)
    for _ in range(10):
        eig, V = np.linalg.eigh(E)
        residual = (target-eig).ravel()
        if max(abs(residual)) < 9e-15:
            break
        grad = np.einsum("kji,akjl,kli->kia", V.conj(), dirs, V).real
        coeff, _, rank, _ = np.linalg.lstsq(grad.reshape(n*d, -1), residual, rcond=None)
        assert rank == len(dirs)
        E += np.einsum("a,akij->kij", coeff, dirs)
    err = np.max(abs(np.linalg.eigvalsh(E)-target))*M
    tail = np.fft.ifft(E*M, axis=0)[R+1:n-R]
    miss = np.max(abs(tail), initial=0.)
    assert max(err, miss) < 1e-8
    print(f"N={n:2d}  R={R:2d}  d={d:2d}  spectral error {err:.3g}  "
          f"forbidden block {miss:.3g} turns")


def range_checks():
    costs = []
    for n in range(4, 10):
        d = 1
        for p, _, L in clock_digits(n, 1):
            d *= p**(L-1)
        costs.append(d)
        digit_spectrum(n, 1, 37)
    assert costs == [2, 5, 12, 49, 64, 243]
    print("Nearest-neighbor multiplicity, sizes 4 to 9", costs)
    assert np.prod([p**(L-1) for p, _, L in clock_digits(12, 1)]) == 3456
    for n, R in [(4, 1), (5, 1), (6, 1), (8, 2), (9, 2), (12, 3),
                 (15, 6)]:
        matrix_check(n, R)


if __name__ == "__main__":
    range_checks()
    count = 0
    worst = np.zeros(2)
    for n in range(4, 37):
        for r in range(1, n//2+1):
            if n == 4 and r == 1:
                continue
            m, err, miss = verify(n, [r])
            count += 1
            worst = np.maximum(worst, [err, miss])
    print(f"{count} single-displacement examples through N=36.")
    print("Maximum distance from integer spectra and residual block in turns",
          *(f"{v:.3g}" for v in worst))
    for n, F in [(4, [2]), (5, [1]), (8, [1]), (9, [2]), (12, [3, 6]),
                 (18, [2, 6]), (15, [1, 3]), (25, [1, 2, 5])]:
        m, err, miss = verify(n, F)
        print(f"N={n:2d}  r={str(F):10s}  d={m:2d}  "
              f"eigenvalue residual {err:.3g}  coupling residual {miss:.3g}")
