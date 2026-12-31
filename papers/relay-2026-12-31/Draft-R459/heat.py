"""R459. Two-temperature ambiguity for a commuting probe. Python 3.11.

All examples use fixed Hamiltonians, a Gibbs preparation of the hidden
system at inverse temperature beta and a Z probe of A. The spectator x
couples to active spins but has no direct term in A. The measured law is
the spectral weight on A = -3,-1,1,3. These are model predictions.

For each endpoint, both spectator signs have the same energy. Divide all
weights by the weight of one endpoint configuration. Each interior bin
has six relative weights b = s*(u^2,u^-2,u,u,u^-1,u^-1) at beta=1.
At any beta its total is W(beta)=sum b^beta, versus 2 at each endpoint.
With X=u+1/u, S=X^2+2X-2 and T=X^4-2X^2-2, take s=2/S. The two equalities
W(1)=W(2)=2 hold exactly when 2T-S^2=0. At this root,

    W(3)-2 = sum b*(b-1)^2 > 0.

Also W is strictly convex since its second derivative is positive, so
only beta=1,2 give a uniform law in this particular four-spin example.
The algebra check uses integers and rational bisection. The independent
Gibbs enumeration uses Decimal and traces out x before pricing dependence.
"""

from collections import Counter
from decimal import Decimal as D, getcontext
from fractions import Fraction
from itertools import product
from math import comb

getcontext().prec = 82
SIGNS = (-1, 1)
GRID = (-3, -1, 1, 3)
TOL = D("1e-68")


def close(a, b):
    assert abs(a-b) < TOL


def algebra():
    # Verify the multiplicities, signs and relative exponents exactly.
    bins = {a: Counter() for a in GRID}
    for i, j, k, x in product(SIGNS, repeat=4):
        pair = i*j + i*k + j*k
        bins[i+j+k][pair-3, x*(2*k-i-j)//2] += 1
    assert bins[-3] == bins[3] == {(0, 0): 2}
    assert bins[-1] == bins[1] == {(-4, 2): 1, (-4, -2): 1,
                                    (-4, 1): 2, (-4, -1): 2}
    # Coefficients in ascending powers of X. S uses u^2+u^-2=X^2-2.
    # T uses u^4+u^-4=(X^2-2)^2-2.
    S, T = (-2, 2, 1), (-2, 0, -2, 0, 1)
    f = [2*c for c in T]
    for i, a in enumerate(S):
        for j, b in enumerate(S):
            f[i+j] -= a*b
    assert f == [-8, 8, -4, -4, 1]
    shifted = [sum(f[i]*comb(i, j)*4**(i-j) for i in range(j, 5))
               for j in range(5)]
    # f(4+y) increases strictly on y>=0, with opposite signs at 0 and 1.
    assert shifted == [-40, 40, 44, 12, 1] and sum(shifted) > 0

    def value(x):
        return sum(c*x**i for i, c in enumerate(f))

    lo, hi = Fraction(4), Fraction(5)
    for _ in range(280):
        mid = (lo+hi)/2
        if value(mid) < 0:
            lo = mid
        else:
            hi = mid
    assert value(lo) < 0 < value(hi) and hi-lo == Fraction(1, 2**280)
    X = D(lo.numerator)/lo.denominator
    u = (X+(X*X-4).sqrt())/2
    s = 2/(X*X+2*X-2)
    J = -s.ln()/4
    b = [s*u**k for k in (2, -2, 1, 1, -1, -1)]
    close(sum(b), 2)
    close(sum(v*v for v in b), 2)
    excess = sum(v*(v-1)**2 for v in b)
    close(sum(v**3 for v in b)-2, excess)
    assert excess > 0
    print("Exact polynomial and bin multiplicities checked. Root interval width 2^-280.")
    print(f"X = {X:.28f}\nu = {u:.28f}\ns = {s:.28f}\nJ = {J:.28f}")
    return u, J, b


def gibbs(active, spectator, energy, beta):
    # Sum Boltzmann weights over hidden configurations before binning.
    weights = Counter()
    for signs in product(SIGNS, repeat=len(active)):
        for x in SIGNS if spectator else (0,):
            weights[signs] += (-beta*energy(signs, x)).exp()
    total = sum(weights.values())
    law = {z: weight/total for z, weight in weights.items()}
    bins = Counter()
    for z, mass in law.items():
        bins[sum(a*i for a, i in zip(active, z))] += mass
    assert set(bins) == set(GRID)
    close(bins[3], bins[-3])
    close(bins[1], bins[-1])
    # All individual signs are fair by simultaneous spin reversal.
    for i in range(len(active)):
        close(sum(z[i]*p for z, p in law.items()), 0)
    correlation = sum(p*(p*2**len(active)).ln() for p in law.values())
    pairs = [sum(z[i]*z[j]*p for z, p in law.items())
             for i in range(len(active)) for j in range(i+1, len(active))]
    return bins, correlation, pairs


def run():
    u, J, b = algebra()
    coupling = u.ln()/2

    def pair_sum(z):
        i, j, k = z
        return i*j + i*k + j*k

    def hidden(z, x):
        i, j, k = z
        return -J*pair_sum(z) - coupling*x*(2*k-i-j)

    def reference(beta):
        bins, info, pair = gibbs((1, 2), False, lambda z, x: D(0), beta)
        assert all(p == D(1)/4 for p in bins.values()) and info == pair[0] == 0
        return bins

    print("\nTwo active sites with strengths 1,2 and zero hidden energy")
    print("Every beta gives 1/4 per label and zero active total correlation.")
    print("\nThree active sites with strengths 1,1,1 and one spectator")
    print(" beta       P(each endpoint)        P(each interior)       active total correlation (nats)")
    price = (D(4)/3).ln()/2
    for beta in (1, 2, 3):
        target = reference(beta)
        bins, info, pairs = gibbs((1, 1, 1), True, hidden, beta)
        W = sum(v**beta for v in b)
        close(bins[3], 2/(4+2*W))
        close(bins[1], W/(4+2*W))
        close(pairs[1], pairs[2])
        print(f"{beta:5d}     {bins[3]:.18f}    {bins[1]:.18f}    {info:.18f}")
        print("  active pair means Z1Z2, Z1Z3, Z2Z3", *(f"{c:.15f}" for c in pairs))
        tv = sum(abs(bins[a]-target[a]) for a in GRID)/2
        if beta < 3:
            close(tv, 0)
            assert info > price
        else:
            gap = bins[1]-target[1]
            close(tv, 2*gap)
            close(tv, (W-2)/(2*(W+2)))
            assert gap > 0
            print(f"\nBeta 3 interior weight W = {W:.20f}, endpoint weight = 2")
            print(f"Per-label frequency gap = {gap:.20f}")
            print(f"Interior-event gap and TV = {tv:.20f}")
            print(f"Interior-event midpoint = {D('.5')+tv/2:.20f}")
            print(f"Frequency margin to midpoint under either law = {tv/2:.20f}")
            # For an initial +X probe, P(+X)=sum p_a(1+cos(2ta))/2.
            # At t=pi/6, cos(2t)=1/2 and cos(6t)=-1.
            px = 3*(bins[-1]+bins[1])/4
            close(px-D(3)/8, 3*tv/4)
            print(f"Single X read at t=pi/6 gives P(+) = {px:.20f} versus 0.375")
            print(f"Single-read probability gap = {3*tv/4:.20f}")

    print("\nThree active sites without spectator, J = ln(3)/4")
    for beta in (1, 2):
        bins, info, pairs = gibbs((1, 1, 1), False,
                                 lambda z, x: -D(3).ln()*pair_sum(z)/4, beta)
        close(bins[3], D(1)/4 if beta == 1 else D(3)/8)
        close(bins[1], D(1)/4 if beta == 1 else D(1)/8)
        close(pairs[0], pairs[1])
        close(pairs[1], pairs[2])
        if beta == 1:
            close(info, price)
        tv = sum(abs(bins[a]-reference(beta)[a]) for a in GRID)/2
        close(tv, D(0) if beta == 1 else D(1)/4)
        print(f"beta {beta}   each endpoint {bins[3]:.6f}   each interior {bins[1]:.6f}"
              f"   TV {tv:.6f}   active total correlation {info:.18f} nats")


if __name__ == "__main__":
    run()
