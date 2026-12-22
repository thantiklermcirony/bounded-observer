"""Global singlets and a decoded thermal pointer. Python 3, standard library.
Integer partitions give both multiplicities without assuming the swap identity.
The large scan uses exact integral series and the independently checked identity.
Decimal readings are illustrative. No random trials or external data.

A direct trace argument. In the neutral sector sum T_1 dot T_j over every
site j including 1. This vanishes by neutrality. In units tr(Ta Tb)=delta/2
the self term is (n^2-1)/(2n), a like term is (S-1/n)/2, and each opposite
term is (1/n-n P_singlet)/2. Each unlike singlet projector has trace D[N-1].
Taking the trace gives n D[N]+(N-1) F[N]-n N D[N-1]=0.

D[N] is the Haar moment of |Tr U|^2 with essential maximum n^2. Log convexity
and the N-th root limit give R_N=D[N]/D[N-1] increasing to n^2, strictly below
it for finite N. Thus F[N]/D[N] tends to 1/n and the code fraction to 2/n^2.
D[N]/N! is the probability that the longest decreasing subsequence in a
uniform permutation has length <= n by Robinson-Schensted. This probability
first drops at N=n+1 and drops strictly at every larger N: insert a final
minimum after a permutation with longest decreasing subsequence exactly n.
Hence F[N]>0 exactly after N=n.

Character ratio reference: Fulman, An Inductive Proof of the Berry-Esseen
Theorem for Character Ratios, formula for a transposition (content sum).
https://dornsife.usc.edu/jason-fulman/wp-content/uploads/sites/224/2023/06/boltfinal.pdf
"""
from math import acosh, log2, comb, factorial, cosh, sinh
from fractions import Fraction as F

def table(nmax, Nmax):
    # tau_n(xy) = det[M_ij]_{0<=i,j<n}, M_ij = sum_{k>=max(i,j)}
    # x^(k-i)y^(k-j)/[(k-i)!(k-j)!]. Cauchy-Binet and the Vandermonde
    # dimension formula give tau_n(z) = sum D[n,N] z^N/(N!)^2.
    # x and y derivatives shift a row and a column. Only the last index
    # survives. Desnanot-Jacobi gives tau[n+1]*tau[n-1] =
    # tau[n]*(z*tau[n]')' - z*(tau[n]')^2. Solve by constant term 1.
    m = Nmax+nmax
    choose = [[comb(N,j) for j in range(N+1)]+[0] for N in range(m)]
    rows = [[1]+[0]*m, [1]*m]
    for n in range(1, nmax):
        prev, d = rows[-2:]
        nxt = []
        for N in range(m-n):
            c = choose[N]
            v = d[N]*d[1]
            for j in range(N):
                v += c[j]*(c[j]*(d[j]*d[N-j+1]-nxt[j]*prev[N-j])
                            - c[j+1]*d[j+1]*d[N-j])
            assert v > 0
            nxt.append(v)
        rows.append(nxt)
    return rows

def trace(n, d, N):
    swap, rem = divmod(n*(N*d[N-1]-d[N]), N-1)
    assert not rem
    return swap

def check_paths(rows, stop):
    # Branching: each added cell preserves the swap eigenvalue inherited
    # from the shape on the first two slots. Trace on End([lambda]) under
    # a single left swap multiplies each multiplicity by f_lambda.
    shapes = {(2,): (1, 0), (1, 1): (0, 1)}
    checked = 0
    for N in range(2, stop+1):
        plus = [0]*(N+1)
        minus = [0]*(N+1)
        nxt = {}
        for shape, (even, odd) in shapes.items():
            f = even+odd
            l = len(shape)
            plus[l] += f*even
            minus[l] += f*odd
            content = sum(v*(v-1)//2-i*v for i, v in enumerate(shape))
            assert (even-odd)*comb(N, 2) == f*content
            checked += 1
            for i, v in enumerate(shape+(0,)):
                if i and v == shape[i-1]:
                    continue
                child = shape[:i]+(v+1,)+shape[i+1:]
                a, b = nxt.get(child, (0, 0))
                nxt[child] = a+even, b+odd
        shapes = nxt
        assert sum(plus) == sum(minus) == factorial(N)//2
        for n in range(2, len(rows)):
            p, m = sum(plus[:n+1]), sum(minus[:n+1])
            d = rows[n]
            assert p+m == d[N]
            assert (N-1)*(p-m) == n*(N*d[N-1]-d[N])
            assert min(p, m) >= d[N-1]
    print(f"Independent Young paths: {checked} shapes, N=2..{stop}, n=2..{len(rows)-1}.")
    print("Both swap multiplicities, contents, determinant dimensions and trace identity agree.")


def crossing(n, swap, two):
    # F*sinh(s) = 2d*sinh(s/n) exactly when F*U_(n-1)(y/2) = 2d,
    # y=2 cosh(s/n)>2. This polynomial increases strictly for y>2.
    if swap == 0:
        return "always-negative"
    if n*swap >= two:
        return "always-positive"

    def sign(y):
        a, b = F(0), F(1)
        for j in range(n-1):
            a, b = b, y*b-a
        return swap*b-two

    lo, hi = F(2), F(4)
    while sign(hi) < 0:
        hi *= 2
    while hi-lo > F(1, 1 << 52):
        mid = (lo+hi)/2
        if sign(mid) < 0:
            lo = mid
        else:
            hi = mid
    assert sign(lo) <= 0 <= sign(hi)
    return f"{n*acosh(float((lo+hi)/4)):.9f}"


def pointer(n, trace_share, code_share, s):
    return ((trace_share*sinh(s)-code_share*sinh(s/n)) /
            (code_share*cosh(s/n)+(1-code_share)*cosh(s)))


def scan(rows, stop):
    print("Positive s. C = n F_N/(2 D_(N-1)). Crossing iff 0 < C < 1.")
    print("n N  D_N  F_N  outside_plus outside_minus  C  m(s=1)  s_zero_or_sign")
    cutoffs = []
    for n, d in enumerate(rows[2:], 2):
        first = None
        last = 0
        for N in range(2, stop+1):
            dim, prev = d[N], d[N-1]
            swap = trace(n, d, N)
            two = 2*prev
            plus, minus = (dim+swap)//2-prev, (dim-swap)//2-prev
            assert min(plus, minus) >= 0
            assert two+plus+minus == dim and plus-minus == swap
            assert dim < n*n*prev and dim*d[N-2] >= prev**2
            assert (swap == 0) == (N <= n)
            if N <= n:
                assert dim == factorial(N)
            if N == n+1:
                assert dim == factorial(N)-1 and swap == 1
            C = F(n*swap, two)
            if N > n:
                assert C > last
            last = C
            if n == 2:
                assert dim == comb(2*N, N)//(N+1)
                assert C == F(2*(N-2), N+1) and minus == 0
            if C >= 1 and first is None:
                first = N
                cutoffs.append((n, n+1, N, str(C == 1)))
            if n <= 4 and N <= (first or stop):
                m = pointer(n, swap/dim, two/dim, 1.)
                print(f"{n} {N} {dim} {swap} {plus} {minus} {C} {m:+.9f} "
                      + crossing(n, swap, two))
        # R_N = D_N/D_(N-1) < n^2 by the Haar moment formula.
        # Hence C > n^2*(N-n^2)/(2*(N-1)), sufficient at N>=n^2+3.
        assert first is not None and first <= n*n+3 <= stop
        assert n*n*3 >= 2*(n*n+2)
    print("n  first-with-crossing  first-all-positive  zero-slope-at-transition")
    for line in cutoffs:
        print(*line)
    print(f"C strictly increasing from N=n to {stop} in this scan.")
    print("No extrapolation of monotonicity. The moment bound covers the tail.")
    print("n N code_share F_N/D_N m(s=1) m_limit(s=1) log2(D_N) deficit")
    for n in [2, 3, 4]:
        d = rows[n]
        asym = pointer(n, 1/n, 2/n**2, 1.)
        for N in [20, 100, stop]:
            code, fr = 2*d[N-1]/d[N], trace(n, d, N)/d[N]
            entropy = log2(d[N])
            print(f"{n} {N} {code:.8f} {fr:.8f} {pointer(n,fr,code,1.):+.8f} "
                  f"{asym:+.8f} {entropy:.6f} {2*N*log2(n)-entropy:.6f}")


if __name__ == "__main__":
    rows = table(16, 270)
    check_paths(rows, 30)
    scan(rows, 270)
    print("PASS: finite checks use exact integers and rational sign brackets.")

