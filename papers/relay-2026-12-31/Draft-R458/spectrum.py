"""R458. Spectrum counts for a 75/25 stream. Python 3.11, standard library.

N fair input qubits are independent of n private qubits. The private qubits
may start entangled with each other. A unitary has port cones containing
at most L qubits, with each qubit in at most L cones. The target tau is
the biased diagonal product times the maximally mixed private state.

All logs are natural except memory rates in bits. For whole-word TV eta,
Delta = (n/N - r0) ln 2 + eta ln 3 bounds D(sigma || tau)/N from above.
The baseline spectral inequality gives
    Delta >= (ln 3)^2 (k/N)^2 / (8 L 16^L).
The integer k is the last energy shell needed for the lowest 2^N levels
of -log tau. The last shell can be only partly occupied.

The second calculation checks a refinement. Write E_i for twirling the
conjugated input Pauli group of port i, T for their product and K=-log tau.
T applied to a pure ground state has largest eigenvalue at most 2^(-N).
Thus ||TK-K|| >= ln(3) times the MEAN shell index of the lowest 2^N levels.

On cone S the actual state commutes with that Pauli group. The squared
Hilbert-Schmidt distance from sqrt(tau_S) to its twirl is at most
||sqrt(sigma_S)-sqrt(tau_S)||_2^2 <= D(sigma_S || tau_S). The last step
follows by spectral overlaps from x log(x/y)-x+y >= (sqrt(x)-sqrt(y))^2.
In a tau_S eigenbasis the ratio |log x-log y|/|sqrt(x)-sqrt(y)| for
distinct eigenvalues is at most ln(3) 2^L/(sqrt(3)-1). Indeed the spectral
ratios are powers of 3 and the smallest eigenvalue is at least 4^(-L).
Apply this to commutators, then average their squared norms over the group.
Half that average is the squared distance to the twirl.

For Y=K_S-E_i K_S, ||Y|| <= sqrt(3/4) ||Y||_2 by testing a rank-one
eigenprojection P against Y. E_i P has rank at most four, trace one and
squared norm at least 1/4, so ||P-E_i P||_2^2 <= 3/4. Summing by telescoping
and Cauchy-Schwarz uses sum_S D(sigma_S || tau_S) <= L N Delta, by the
chain rule and discarding conditioning sites with a product reference.
This yields the mean-shell coefficient below. Neither estimate needs a
line ordering, an energy conservation rule or a product private launch.
"""

from decimal import Decimal as D, getcontext
from functools import lru_cache

getcontext().prec = 60
LN2, GAP = D(2).ln(), D(3).ln()
P = D(1) / 4


def entropy(x):
    return -sum(v * v.ln() for v in (x, 1-x) if v)


R0 = 1 - entropy(P) / LN2


@lru_cache(maxsize=None)
def shells(N, n):
    """Return k and the exact numerator and denominator of the shell mean."""
    assert N > 0 and n >= 0
    # The multiplicity of shell j is 2^n times C(N,j). Cancel 2^n.
    need = 1 << max(N-n, 0)
    before = moment = k = 0
    size = 1
    while before + size < need:
        moment += k * size
        before += size
        size = size * (N-k) // (k+1)
        k += 1
    assert before < need <= before + size
    return k, moment + k*(need-before), need


def coefficient(L, refined):
    assert L >= 1
    if refined:
        return 4 * (D(3).sqrt()-1)**2 / (3*L*4**L)
    return GAP**2 / (8*L*16**L)


def required_tv(N, n, L, refined):
    k, numerator, denominator = shells(N, n)
    fraction = D(numerator) / (N*denominator) if refined else D(k)/N
    deficit = coefficient(L, refined) * fraction**2
    return max(D(0), (deficit - (D(n)/N - R0)*LN2) / GAP)


def required_qubits(N, L, eta, refined):
    """Invert the finite necessary condition. Passing it is insufficient."""
    lo, hi = -1, N
    while hi-lo > 1:
        mid = (lo+hi)//2
        if required_tv(N, mid, L, refined) > eta:
            lo = mid
        else:
            hi = mid
    assert required_tv(N, hi, L, refined) <= eta
    assert hi == 0 or required_tv(N, hi-1, L, refined) > eta
    return hi


def excess_bits(L, refined):
    # For rate r in (0,1), both shell fractions tend to the smaller root
    # x of h(x)=(1-r) ln 2, by binomial volume growth. At the threshold
    # h(1/4)-h(x)=C x^2. Return the excess over r0 directly for small C.
    c = coefficient(L, refined)
    lo, hi = D(0), P
    for _ in range(150):
        x = (lo+hi)/2
        if entropy(P)-entropy(x) > c*x*x:
            lo = x
        else:
            hi = x
    assert abs(entropy(P)-entropy(x)-c*x*x) < D("1e-42")
    return c*x*x/LN2


def check():
    # Independently list all levels, including multiplicities, at small N.
    for N in range(1, 8):
        for n in range(N+2):
            labels = sorted((x >> n).bit_count() for x in range(1 << (N+n)))
            low = labels[:1 << N]
            k, numerator, denominator = shells(N, n)
            assert k == low[-1] and numerator*len(low) == denominator*sum(low)
    print("Exact spectrum enumeration passed for 1 <= N <= 7 and 0 <= n <= N+1.")


def main():
    check()
    print(f"Unrestricted reference r0 = {R0:.12f} bits per port")
    print("\nNear-minimum examples with n = ceil(N r0)")
    print("      N      n      k    k/N       mean/N     L    TV base      TV refined")
    for N in (249, 869, 3529, 10179, 42046):
        n = int(N*R0)+1
        k, num, den = shells(N, n)
        for L in (1, 2, 4, 8):
            base = required_tv(N, n, L, False)
            better = required_tv(N, n, L, True)
            assert better >= base
            print(f"{N:7d} {n:6d} {k:6d} {D(k)/N:.7f}  {D(num)/(N*den):.7f}"
                  f"  {L:3d}    {sci(base):>10}    {sci(better):>10}")
    print("\nNecessary private qubits from these tests alone at N=4096")
    print("  TV cap     L      base   refined")
    for eta in (D("0.0001"), D("0.001")):
        for L in (1, 2, 4, 8):
            values = [required_qubits(4096, L, eta, f) for f in (False, True)]
            print(f"{eta:8.4f}   {L:3d}  {values[0]:8d}  {values[1]:8d}")
    print("\nVanishing TV, fixed L. Necessary excess bits per port above r0")
    print("   L             base        refined")
    for L in (1, 2, 4, 8, 16):
        a, b = (excess_bits(L, f) for f in (False, True))
        assert 0 < a < b
        print(f"{L:4d}    {a:13.6E}  {b:13.6E}")
    print("Decimals are rounded. Zero denotes a vacuous TV lower bound.")
    print("At finite N the unrestricted word-rank test may be stronger.")


def sci(x):
    return f"{x:.4E}" if x else "0"


if __name__ == "__main__":
    main()
