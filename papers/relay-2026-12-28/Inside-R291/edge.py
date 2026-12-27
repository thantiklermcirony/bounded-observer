"""R291. A scalar Jacobi chain reaches the high-fidelity edge.

Statement
---------
Use L links, one scalar coordinate at either endpoint, and a real
symmetric tridiagonal Hamiltonian H of spectral width at most two.
Centering its spectrum changes only the overall phase. Write P for
|<L| exp(i tau H) |0>|^2. For 0 < delta <= pi/2 - 1 and
D = L delta^(3/2) >= 100 there exists a zero-diagonal chain with
positive couplings, width exactly two, and

    P((1+delta)L) >= 1 - 2560 exp(1/2 - D/10).                  (1)

Thus for fixed error epsilon in (0,1) use
    D = max(100, 5 + 10 log(2560/epsilon)), delta = (D/L)^(2/3)
when L is large enough. No log L is needed. In the other direction
every such scalar chain, for any fixed real s, satisfies

    limsup sup_{0 <= tau <= L + s L^(1/3)} P(tau)
       <= (e/(3 pi)) exp(2 h s),      h = 3^(1/3).              (2)

The limsup is over increasing L and allows a different chain each
time. For target probability p > e/(3 pi) the excess time divided by
L^(1/3) therefore has liminf at least log(3 pi p/e)/(2h). This fixes
the power for high fidelity. The constants are bounds. No exact
optimal constant or extension to internal channels is claimed.

Spectral construction
---------------------
For L+1 distinct increasing real nodes x_i let Omega be their monic
node polynomial. Normalize weights W_i=1/|Omega'(x_i)| to sum one.
Orthonormalize 1,x,...,x^L in this discrete measure with positive
leading coefficients. Multiplication by x gives a Jacobi matrix.
Symmetry of multiplication and polynomial degree make it tridiagonal,
and the ratios of successive leading coefficients give positive links.
A symmetric grid gives zero diagonal by parity.

The final orthonormal polynomial takes values (-1)^(L-i) on the
nodes numbered i=0,...,L. Indeed its squared norm is one, and its
inner products with lower powers vanish by the leading coefficient
of the Lagrange interpolation formula for those powers. Its own
leading coefficient is sum W_i > 0 by the same formula. Thus the
transfer amplitude is the weighted mean of (-1)^(L-i) exp(i tau x_i).

Two extra aligned nodes
-----------------------
Use the reference grid y_j=sin(pi j/N), j=-N/2,...,N/2, N=L-2.
Indices are half-integers for odd L. The unnormalized interior weights
are K = 2^(N-1)/N and endpoint weights K/2. This follows by differentiating
the monic polynomial 2^(1-N) (x^2-1) U_(N-1)(x), with
U_(N-1)(cos t)=sin(N t)/sin t and leading coefficient 2^(N-1)
from the sine recurrence.

Let lambda=pi/((1+delta)L). Take the largest grid index
r <= L sqrt(delta)/5. Replace |j|<=r by lambda j and add two NEW
nodes +/-lambda(r+1), keeping every outside y_j fixed. We have
delta r >= D/5-delta >= 19, r >= 19 and N >= 0.95 L. On [-r,r],

    1+delta/2 <= y'(v)/lambda <= 1+2 delta.                    (3)

Indeed y'/lambda=(1+delta)(L/N) cos(pi v/N). The cosine loss is
at most (pi/(5*0.95))^2 delta/2 < delta/4. Also
2(1+delta) <= (L-2)delta. In particular y_r >= lambda(r+1)
so all nodes are ordered and the endpoints remain +/-1. In the
new sorted grid, the central block including both added nodes has
centered rank j at lambda j. All these phases coincide for
tau=(1+delta)L. The outer ranks have shifted outward by one.

Upper bound on the total unaligned weight
-----------------------------------------
Consider x=y_j, j>r. Its weight divided by its old weight is

    1/(x^2-lambda^2 (r+1)^2)
        times product_{0<k<=r} (x^2-y_k^2)/(x^2-lambda^2 k^2).

All factors in the product are at most one. Starting with the first
grid index m >= r/2, (3) gives y_k >= lambda(k+1) since delta r>=19.
Telescoping those factors bounds the ratio by
1/(x^2-lambda^2 m^2). Crucially x >= lambda(r+1), not just the
linear sine lower bound, so lambda m/x <= (r/2+1)/(r+1) < 1/sqrt(2).
Consequently this ratio is at most 2/x^2 <= 5/(lambda^2 j^2),
using x >= 2j/N >= (2/pi) lambda j. Summing both sides with
sum_{j>r} j^(-2) <= 1/r gives at most 10 K/(lambda^2 r).

Lower bound on the aligned weight
---------------------------------
For |k|<=r/16 compare the new weight at lambda k to K at y_k.
The 2r old inner neighbors give a gain at least (1+delta/2)^(2r)
by (3). For each remaining positive j>r and its negative partner
the weight ratio contributes 1-z_j where

    z_j=(y_k^2-lambda^2 k^2)/(y_j^2-lambda^2 k^2)
        <= 20 delta k^2/j^2 <= 20/256.

The numerator is <= 8 delta lambda^2 k^2 by (3), and the denominator
is at least (4/pi^2-1/256) lambda^2 j^2 > 0.4 lambda^2 j^2.
Using log(1-z)>=-2z here and log(1+delta/2)>=delta/3, the net
log gain is >= (2/3 - 40/256) delta r >= delta r/2. The new pair
contributes an additional factor >=1/(4 lambda^2 r^2).
There are at least r/16 such central nodes for either parity, since
the interval has length r/8 and r>=19. Thus total aligned weight
is at least K exp(delta r/2)/(64 lambda^2 r).

The fraction outside is at most 640 exp(-delta r/2). For outside
mass p the squared modulus of the mean is at least 1-4p, by
the triangle inequality when p<=1/2 and trivially otherwise.
This proves (1) using delta r >= D/5-1.

Converse with the even and odd tails kept separate
-------------------------------------------------
For any centered scalar chain, the endpoint element kills all powers
H^j with j<L. Put c_n=(1/(2 pi)) integral exp(i tau cos t-i n t) dt
over a period. The coefficients satisfy c_(-n)=c_n and
conj(c_n)=(-1)^n c_n by reflection and translation. The expansion
in Chebyshev polynomials is c_0 + 2 sum_{n>=1} c_n T_n(x).
For a>0 move the integration line down by ia. The integrand is entire
and the vertical sides cancel. With b=tau sinh(a), this gives

    |c_n| <= exp(-na+b) B(b),
    B(b)=(1/pi) integral_0^pi exp(-b(1-cos t)) dt.

This bound justifies absolute convergence as well. Each T_n(H) has
norm <=1 and a real endpoint entry. The two parity tails are in
orthogonal complex directions. Summing the two geometric series and
taking their Euclidean norm gives

    sqrt(P) <= 2 B(b) exp(b-La) sqrt(1+exp(-2a))/(1-exp(-2a)).   (4)

Before estimating B, the right side is increasing in tau>=0 since
exp(b) B(b) is the average of exp(b cos t), equivalently the average
of cosh(b cos t). Therefore use the upper time limit in (4).

For b>0 take rho=min(1,b^(-1/4)), g=1-rho^2/12. On [0,rho],
1-cos t >= g t^2/2 by Taylor's inequality. Extend this Gaussian
integral to infinity and bound the remaining interval by its value
at rho. This gives the explicit bound used in the numerical replay,

    B(b) <= min(1, 1/sqrt(2 pi b g) + exp(-b g rho^2/2)).

In particular B(b) <= (1+o(1))/sqrt(2 pi b). Take a=h L^(-1/3)
and tau=L+s L^(1/3). Then b~h L^(2/3), b-La tends to hs+h^3/6.
The resulting amplitude bound is exp(hs+h^3/6)/sqrt(pi h^3)
in the limit. Choosing h^3=3 proves (2).

Replay
------
The checks use logarithms of spectral products and compute tiny
failure probabilities from phase differences on the outer nodes.
They exercise both parities and every local weight estimate above.
Floating-point agreement is a consistency check. Equations (1)-(4)
follow from the inequalities in the proof.
"""

from math import ceil, e, exp, expm1, log, pi, sinh, sqrt

import numpy as np


def grid(L, delta):
    assert 0 < delta <= pi/2 - 1 and L*delta**1.5 >= 100
    N = L - 2
    step = pi / ((1+delta)*L)
    j = np.arange(N+1) - N/2
    r = j[j <= L*sqrt(delta)/5][-1]
    assert r*delta >= 19 and N >= .95*L and r >= 19
    slope = (1+delta)*L/N
    assert slope <= 1+2*delta and slope*np.cos(pi*r/N) >= 1+delta/2
    y = np.sin(pi*j/N)
    m = j[j >= r/2][0]
    assert step*m <= step*(r+1)/sqrt(2) <= y[j == r][0]/sqrt(2)
    ranks = np.arange(L+1) - L/2
    aligned = abs(ranks) <= r+1
    x = step*ranks
    x[~aligned] = y[abs(j) > r]
    assert len(x) == L+1 and np.all(np.diff(x) > 0)
    assert np.max(abs(x+x[::-1])) < 1e-14
    return x, ranks, aligned, r, step


def log_ratios(x):
    """Direct logarithm of reciprocal products divided by the old K."""
    N = len(x)-3
    logK = (N-1)*log(2)-log(N)
    values = np.empty(len(x))
    for start in range(0, len(x), 64):
        end = min(start+64, len(x))
        a = np.abs(x[start:end, None] - x[None, :])
        np.fill_diagonal(a[:, start:end], 1.)
        np.log(a, out=a)
        values[start:end] = -a.sum(axis=1)-logK
    return values


def parity_bound(L, tau):
    """Explicit amplitude envelope from (4), also for all smaller times."""
    assert tau >= 0
    a = (3/L)**(1/3)
    b = tau*sinh(a)
    B = 1.
    if b > 0:
        rho = min(1., b**(-.25))
        g = 1-rho*rho/12
        B = min(1., 1/sqrt(2*pi*b*g)+exp(-b*g*rho*rho/2))
    # Stable for b close to L*a even at the large L used for the limit.
    offset = (tau-L)*a + tau*(sinh(a)-a)
    return 2*B*exp(offset)*sqrt(1+exp(-2*a))/(-expm1(-2*a))


def replay(L, D):
    delta = (D/L)**(2/3)
    x, ranks, aligned, r, step = grid(L, delta)
    logs = log_ratios(x)
    outer = ~aligned
    core = abs(ranks) <= r/16
    old_rank = abs(ranks[outer])-1
    assert np.sum(core) >= r/16
    assert np.all(logs[outer] <= np.log(5/(step*old_rank)**2)+1e-9)
    assert np.all(logs[core] >= delta*r/2 - log(4*(step*r)**2)-1e-9)
    assert np.logaddexp.reduce(logs[outer]) <= log(10/(step*step*r))+1e-9
    assert np.logaddexp.reduce(logs[aligned]) >= delta*r/2-log(64*step*step*r)-1e-9
    w = np.exp(logs - logs.max())
    w /= w.sum()
    assert np.max(abs(w-w[::-1])) < 1e-10
    leak = w[outer].sum()
    assert 0 < leak <= 640*exp(-delta*r/2)
    tau = (1+delta)*L
    phase = tau*x - pi*ranks
    assert np.max(abs(phase[aligned])) < 1e-10
    drop = 2*np.sum(w[outer]*np.sin(phase[outer]/2)**2)
    miss = drop*(2-drop)
    assert 0 < miss <= 4*leak <= 2560*exp(.5-D/10)

    # Verify the alternating spectral sum independently of the phase formula.
    signs = (-1.)**np.arange(L, -1, -1)
    def amplitude(t):
        return abs(np.sum(signs*w*np.exp(1j*t*x)))
    assert abs(amplitude(tau)**2 - (1-miss)) < 1e-10
    # Chebyshev interpolation check for the entire lower-degree space.
    p0, p1 = np.ones_like(x), x.copy()
    signed = w*signs
    largest = 0.
    for _ in range(L):
        largest = max(largest, abs(np.sum(p0*signed)))
        p0, p1 = p1, 2*x*p1-p0
    assert largest < 1e-9
    for s in (-1., 0., .2):
        t = L + s*L**(1/3)
        assert amplitude(t) <= parity_bound(L, t)+1e-11
    print(f"{L:5d} {D:4.0f} {delta:9.6f} {r:6.1f} {leak:11.3e} "
          f"{miss:11.3e} {2560*exp(.5-D/10):11.3e} {largest:10.2e}")


def main():
    assert 4/pi**2-1/256 > .4 and pi*pi/2 < 5
    assert (pi/(5*.95))**2/2 < .25 and 2/3-40/256 > .5
    print("    L    D     delta      r     outside    infidelity   bound (1)  moments")
    for D in (110., 200.):
        for L in (512, 513, 2048, 2049):
            replay(L, D)
    print("At tau <= L, finite probability upper bounds from (4)")
    for L in (512, 2049, 10**5, 10**7, 10**9):
        cap = parity_bound(L, L)**2
        print(f"L={L:10d}   {min(1., cap):.8f}")
    assert abs(cap-e/(3*pi)) < .002
    print(f"Asymptotic upper bound {e/(3*pi):.8f}")
    for target in (.9, .99, .999):
        D = max(100., 5+10*log(2560/(1-target)))
        Lmin = ceil(D/(pi/2-1)**1.5)
        assert (D/Lmin)**(2/3) <= pi/2-1 and 2560*exp(.5-D/10) <= 1-target+1e-14
        s = log(3*pi*target/e)/(2*3**(1/3))
        print(f"Target {target:.3f}   liminf excess coefficient >= {s:.6f}"
              f"   feasible coefficient {D**(2/3):.6f} from L={Lmin}")


if __name__ == "__main__":
    main()
