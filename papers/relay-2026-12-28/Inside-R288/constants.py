"""R288. Finite error constants from D^2 by D^2 matrices, D=S+1.

Use the assumptions and notation of Intervention.md. Write P_l for
the target support projection on l probe cells, G_l for the Gram of
the unscaled endpoint columns, and p_l=Tr[(I-P_l)rho_l]. The nonzero
eigenvalues of sigma_l are those of G_l/D on its support. The first
full Gram occurs at k=ceil(S/2), and p_(k+1)<=epsilon is measured.
Stationarity and nesting give the same bound on shorter intervals.
All estimates below use the full probe state, without a bound on the
rival memory. No exponentially large physical overlap matrix is needed.

Middle-only overlap bound
-------------------------
Split an interval into A,B,C with respective lengths a,b,c>=1 and
b>=k. The two tested spaces are V_AB tensor H_C and H_A tensor V_BC.
Both lie inside H_A tensor V_B tensor H_C. Undo only Gamma_b on V_B,
leaving its two virtual endpoints separate. The first space now
constrains A and the left endpoint, with the right endpoint and C free.
Indeed cutting the word product contracts the A endpoint with the
left B endpoint and the outer endpoints are arbitrary. The second
space constrains only the right endpoint and C. Their intersection is
exactly V_ABC by the same contraction. This works even for noninjective
outer pieces A,C. The two virtual projections commute.

In this coordinate system the physical squared norm uses the metric
I tensor G_b tensor I. Put K_b=lambda_max(G_b)/lambda_min(G_b). Pass
to the quotient by the shared subspace. The induced metric stays
between the same spectral bounds because its quadratic form is the
minimum over adding any shared vector. In the Euclidean quotient the
two remaining subspaces are orthogonal. For any pair of unit vectors,
one in each, the two-by-two restriction of the induced metric has
eigenvalues x<=y with y/x<=K_b. Its normalized off-diagonal entry
has modulus at most (y-x)/(y+x), by determinant xy and the bound
on the diagonal product by (x+y)^2/4. Thus the physical overlap
after removing the intersection is at most (K_b-1)/(K_b+1).
For two orthogonal projectors with this overlap bound the sum of
their complements has gap at least 2/(1+K_b). Indeed stack their
two inclusions on the orthogonal complement of the intersection.
The Gram of this stack has identity diagonal blocks and off-diagonal
norm at most the overlap. Outside the middle support both tests fail.

Consequently for stationary marginals

 p_(a+b+c) <= p_b + (1+K_b)/2 (p_(a+b)+p_(b+c)-2p_b).

The subtraction follows by restricting to the middle support first.
Discard the nonpositive net p_b term. Starting at C_t=1 for t<=k+1,
take the minimum over k<=b<=t-2 of

 (1+K_b)(C_floor((t+b)/2)+C_ceil((t+b)/2))/2

as C_t. Upper bounds and upward rounding are sufficient. Then
p_t<=C_t epsilon. This recursion stops at 2m.

Passing to unbounded horizons
-----------------------------
Choose m>=k+1 with ||D G_m-I||<=1/32. The same bound with 32^-j
holds at jm. To see this let Delta be the completely depolarizing
map. The channel T^m equals (31 Delta+C)/32 with C bistochastic
and Choi matrix between 0 and 2I/D. This follows by the Choi
positivity criterion. The Choi bound persists for C^j by unitality.
Since Delta absorbs composition with C, take powers. Also
G_(t+1)=(T tensor id)(G_t) up to endpoint convention, so G_t has
the same lower spectral floor as G_k for all t>=k.

On three tiles of length m the middle-only overlap estimate gives
pair gap at least 31/32. Therefore on any number of tiles the sum
of adjacent failures has gap at least alpha=15/16. Square the sum,
use the adjacent bound on each anticommutator, and drop commuting
nonnegative products of disjoint tests. Each bond is counted at most
twice. The kernel is V on the whole interval by successive joins.
For p>=2 tiles the failure on the whole is at most (p-1) C_2m
epsilon / alpha. In particular with B=C_2m/alpha, padding gives

    p_t <= max(1,t/m) B epsilon.

The R287 buffered telescoping estimate also gives the passive bound
3.70 sqrt(n B epsilon). Indeed q=max(2,ceil(n/m)) has q+1<=3n
and 2(32/31)^2 sqrt(3)<3.70.

A slightly better tester bound
------------------------------
Set d=4 and J=max(d^(2(k-1)),D/lambda_min(G_k)). Write M for the
event and W for its deterministic tester. On V_n the compressed W
has norm at most J, since Tr W sigma_n=1. For n<k use Tr W=d^(2n)
by the completely mixed probe process. On V_(t-1) tensor the new
probe cell the prefix W_t has norm at most d^2 J by the process that
appends a maximally mixed output, or by the trace bound when t<=k.
Thus the causal prefix argument in Intervention.md gives

 ||sqrt(M) (I-P_n) X||_2 <= d sqrt(J n p_n)

for a purification X, including with spectator systems. Pad the n
cells by j m on both sides and write R_j=P_(n+2jm) there. Identity
factors are implicit. Tracing the old spectators recovers exactly
the original probability by stationarity. R_0=P_n. For j>=1 the
buffer comparison works for arbitrary positive M, since inserting
G_jm at both ends multiplies numerator and norm by factors between
(1-e)^2 and (1+e)^2, e=32^-j. With limiting endpoint metrics I/D
the normalized middle is sigma_n. Thus, for mu=Tr M sigma_n<=1,

 ||R_j (M-mu I) R_j|| <= 4e/(1-e)^2 <= 5e,
 ||sqrt(M) R_1 X||_2 <= 33/31.

This relative comparison avoids multiplying the entire passive
error by J. Replace I by R_1 in the measured probability. The
absolute probability change is bounded by

 (64/31) sqrt(J) [d sqrt(n p_n) + sqrt(p_(n+2m))].

Indeed use the sum of amplitude norms and the prefix estimate, then
the compression on R_0-R_1. For the remaining centered expectation
telescope successive R_j compressions in arbitrarily long finite
windows. By Cauchy the change at j is bounded by
10*32^-j sqrt(p_(n+2(j+1)m)). The last compression tends to zero.
Restoring the mean costs at most p_(n+2m)<=sqrt(p_(n+2m)). Since
p_(n+2jm)<= (1+2j)n B epsilon and sqrt(2j+3)<=j+2, altogether

 |Pr_real(event)-Pr_target(event)|
   <= min(1,(12 sqrt(J)+3) sqrt(B) n sqrt(epsilon)).

The displayed coefficient is sufficient and may be very loose.
The guarantee concerns a tester retaining all trials in its denominator.

Integer certificates
--------------------
The code takes no eigenvalue threshold on rank-deficient Grams.
Dyadic interval arithmetic encloses the transfer T. To bound
b=2cos(pi/(S+2)), bisect using positivity of the leading minors of
b I minus the path adjacency matrix on D vertices. This tests whether
b exceeds its top eigenvalue. The sine ratios then follow by the
three-term recurrence from v_0=1. The reflection formula gives the
channel entries. A row-sum bound controls its operator error since T
and the rounded approximation are symmetric.

Powers are kept as integer matrices divided by Q. If T and T^t have
operator errors f and g, multiplication and downward rounding have
error at most f+g+fg+D^2/Q by contractivity. Reshuffling increases
the operator error by at most D via Frobenius norm. To certify the
extreme eigenvalues of an integer symmetric matrix Y, a numerical
eigenbasis merely proposes an integer matrix V. Bound the generalized
Rayleigh quotient of V^T Y V against V^T V by signed row sums.
Positive lower row bounds on the latter verify invertibility.
Only integer arithmetic enters those certificates and the final
upper bounds. Changing the trial eigenbasis may affect rounding.
"""

from fractions import Fraction
from math import isqrt

import numpy as np


Q = 1 << 84


def up(a, b):
    assert b > 0
    return -((-a)//b)


class Interval:
    """Outward rounding on a shared dyadic grid."""

    def __init__(self, low, high=None):
        self.lo = low
        self.hi = low if high is None else high
        assert self.lo <= self.hi

    def __add__(self, b):
        return Interval(self.lo+b.lo, self.hi+b.hi)

    def __sub__(self, b):
        return Interval(self.lo-b.hi, self.hi-b.lo)

    def __mul__(self, b):
        vals = [x*y for x in (self.lo, self.hi) for y in (b.lo, b.hi)]
        return Interval(min(vals)//Q, up(max(vals), Q))

    def __truediv__(self, b):
        assert b.lo > 0
        return self*Interval(Q*Q//b.hi, up(Q*Q, b.lo))

    def root(self):
        assert self.lo >= 0
        return Interval(isqrt(Q*self.lo), isqrt(Q*self.hi)+1)


def adjacency(D):
    def above(x):
        a, b = 0, 1
        for _ in range(D):
            a, b = b, x*b-Q*Q*a
            if b <= 0:
                return False
        return True
    lo, hi = 0, 2*Q
    while hi-lo > 1:
        mid = (hi+lo)//2
        if above(mid):
            hi = mid
        else:
            lo = mid
    return Interval(lo, hi)


def transfer(D):
    zero, one, two = Interval(0), Interval(Q), Interval(2*Q)
    b = adjacency(D)
    v = [one, b]
    for _ in range(2, D):
        v.append(b*v[-1]-v[-2])
    t = one/(two+b).root()
    # Sparse entries for U_xa. Entries are real and charges are exact.
    blocks = {(x, a): {(i, i): one for i in range(D)} if x == a else {}
              for x in range(4) for a in range(4)}
    for i in range(D):
        col = [(0, i, one-t), (1, i, zero-t)]
        for x, j in ((2, i+1), (3, i-1)):
            if 0 <= j < D:
                col.append((x, j, zero-t*(v[j]/v[i]).root()))
        for x, j, p in col:
            for a, k, r in col:
                block = blocks[x, a]
                block[j, k] = block.get((j, k), zero)-p*r/(one-t)
    R = D*D
    T = [[zero]*R for _ in range(R)]
    for block in blocks.values():
        for (i, j), p in block.items():
            for (k, l), q in block.items():
                row, col = i*D+k, j*D+l
                T[row][col] = T[row][col]+p*q
    mat = np.array([[x.lo//4 for x in row] for row in T], dtype=object)
    err = max(sum(up(x.hi, 4)-x.lo//4 for x in row) for row in T)
    assert np.array_equal(mat, mat.T)
    return mat, err


def enclose(Y):
    assert np.array_equal(Y, Y.T)
    _, vec = np.linalg.eigh(Y.astype(float)/float(Q))
    V = np.array([[round(float(x)*(1 << 46)) for x in row]
                  for row in vec], dtype=object)
    G, H = V.T@V, V.T@Y@V
    low, high = [], []
    for i in range(len(G)):
        lo = 2*G[i, i]-sum(abs(x) for x in G[i])
        hi = sum(abs(x) for x in G[i])
        a = 2*H[i, i]-sum(abs(x) for x in H[i])
        b = sum(abs(x) for x in H[i])
        assert lo > 0 and a > 0
        low.append(a//hi)
        high.append(up(b, lo))
    return min(low), max(high)


def certificates(S):
    D = S+1
    k = (S+1)//2
    T, f = transfer(D)
    Y = np.eye(D*D, dtype=object)*Q
    g, bounds = 0, {}
    for m in range(1, 4097):
        Y = (Y@T)//Q
        g = f+g+up(f*g, Q)+D*D
        if m < k:
            continue
        Gram = Y.reshape(D, D, D, D).transpose(0, 2, 1, 3).reshape(D*D, D*D)
        lo, hi = enclose(Gram)
        lo -= D*g
        hi += D*g
        assert 0 < lo <= hi
        bounds[m] = (lo, hi)
        if m > k and 32*D*lo >= 31*Q and 32*D*hi <= 33*Q:
            break
    else:
        raise ArithmeticError('increase the search range or precision')
    J = max(16**(k-1), up(D*Q, bounds[k][0]))
    C = [1]*(k+2)
    for t in range(k+2, 2*m+1):
        C.append(min(up((hi+lo)*(C[(t+b)//2]+C[(t+b+1)//2]), 2*lo)
                     for b, (lo, hi) in bounds.items() if b <= t-2))
    B = up(16*C[-1], 15)
    # Rationally round up the two roots on a grid of millionths.
    scale = 10**6
    root = lambda x: isqrt(x*scale**2)+1
    coef = up((12*root(J)+3*scale)*root(B), scale**2)
    return k, m, J, C[-1], B, coef


def local_check():
    from probe import sectors, superop
    for S in (1, 2, 3):
        D = S+1
        T, _ = transfer(D)
        X = sectors(S).reshape((16, D, D))/2
        np.testing.assert_allclose(T.astype(float)/float(Q), superop(X),
                                   atol=1e-13, rtol=1e-13)
    # Independent small physical overlap checks. Take a=c=1 and b=k.
    for S in (1, 2):
        D = S+1
        X = sectors(S).reshape((16, D, D))/2
        rows = np.stack([(y@x).ravel() for x in X for y in X])
        U, _ = np.linalg.qr(rows, mode='reduced')
        M = np.kron(U, np.eye(16)).T@np.kron(np.eye(16), U)
        vals = np.linalg.svd(M, compute_uv=False)
        np.testing.assert_allclose(vals[:D*D], 1, atol=1e-12)
        lam = np.linalg.eigvalsh(X.reshape(16, -1).T@X.reshape(16, -1))
        assert vals[D*D] <= (lam[-1]-lam[0])/(lam[-1]+lam[0])+1e-12


if __name__ == '__main__':
    local_check()
    assert Fraction(4*32**4*3, 31**4) < Fraction(370, 100)**2
    assert 12**2 * 31**2 > 64**2 * Fraction(23, 4)**2
    assert Fraction(7, 4)+10*(Fraction(32, 31**2)+Fraction(2, 31)) < 3
    print('3 independent transfer checks and 2 small physical overlaps passed')
    print('S k   m       J         C(2m)          B       coefficient of n sqrt(epsilon)')
    for S in range(1, 7):
        print('%d %d %3d %8d %14d %12d %24d' % ((S,)+certificates(S)))
