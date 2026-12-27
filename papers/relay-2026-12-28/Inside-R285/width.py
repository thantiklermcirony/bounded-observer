"""R285. How much charge must the reader keep to detect a closed source?

Conclusion
----------
Fix a detection probability strictly between zero and one. Require zero
flags on the common-phase ideal of R284. At the quadratic observation
horizon N=O(D^2) a sequential reader needs charge width Omega(D), even
against stationary sources, even with unlimited neutral quantum memory.
Width O(D) suffices for some N=O(D^2), with O(D) coherent dimensions.
This is an order result for detection. Implementing the exact support
measurement on all inputs is a stronger task.

If the reader width w is a positive integer with w=o(D), a necessary
condition for worst-case miss at most alpha in (0,1) is

    N >= (log(1/alpha)/pi^2 + o(1)) (D+2)^3 / w.

At w=0 there is no finite solution. See Reader.md for a matching
order at every positive width. The sharp coefficient remains open.

Model and the restriction across a cut
--------------------------------------
Each fresh source contact brings one charge. A raw paired output has two
occupation bits, charge equal to their sum. Write z_t(x) for the net
excess in the first t outputs of a paired history x, subtracting one per
contact. The total number of occupied bits is k=N+z_N. Set

    u_k = 2^(-N) sum_{x with k ones} |x>,   rho = sum_k |u_k><u_k|.

The ideal is rho. The closed competitor has charge aperture D, permanent
release and arbitrary neutral control as in R284. Reader and source
begin independently. The reader processes one release at a time. Count
all quantum systems crossing each cut that could later be used again,
including delays, reference systems and pre-shared workspace. The total
reader charge on that memory, within any classical transcript, has
diameter at most w. Classical records and feedback within the reader
are free. Neither feedback to the source nor reaccess to discarded
outputs is allowed. Controls and measurements have charge-conserving
dilations. Fresh ancillary systems are independently charge invariant.
There is no supply of fresh phase references. All readouts, including
the final one, obey this rule. A fixed initial reader reference can be
coherent. On total-charge-invariant inputs its charge dephasing leaves
every flag probability unchanged, by invariance of the joint readout.
Both states used for the lower bound are invariant.

Write F for the resulting flag effect, 0<=F<=I. In a block of fixed k

    <x|F|y> = 0  if  |z_t(x)-z_t(y)| > w  at ANY cut t.            (1)

To see this, resolve incoming reference and fresh charges and all
discarded charges up through cut t, including an orthogonal refinement
of the environment. In a given refined prefix map, output memory charge
equals input prefix charge plus a fixed offset. Thus both histories
cannot have nonzero images in the same map if their prefix charges
differ by more than w. The remaining controlled effect acts on this
memory and the untouched suffix. Sum over refinements and classical
transcripts, or integrate them. This argument works separately at
every cut. Early decisions may be padded by discards. In particular a
neutral memory can remember arbitrarily many labels while still being
unable to retain these matrix elements. Fractional widths may be
rounded down in (1) because paired prefix differences are integers.

A stationary counterexample
---------------------------
Let A_d be the (d+1)-level tridiagonal matrix with diagonal two and
neighbor entries one. Put K_d=A_d/4, L=D+2,

    h_a=sqrt(2/L) sin(pi(a+1)/L),  lambda=cos^2(pi/(2L)).

Use the R284 stationary sine source starting with law h_a^2. From a,
give each individual string taking the charge to b=a+1-occupied the
amplitude sqrt(h_b/(4 lambda h_a)), omitting exits. Since K_D h=lambda h,
columns have unit norm. Distinct incoming charges are orthogonal by
conservation. Detailed balance gives the same reduced law after each
release. On tracing the memory the state is sum_{a,b}|v_ab><v_ab| with

    v_ab = sqrt(h_a h_b / lambda^N) P_ab u_(N+a-b).

P_ab keeps histories taking a to b inside [0,D] throughout. The amplitudes
are constant there by telescoping. This is one fixed source for every N
and every reader.

The key step
------------
For D>=2w let R_ab restrict those histories further to [w,D-w], including
both endpoints. A history in R_ab cannot be coupled by F, in its total
sector, to ANY paired history outside P_ab. One intermediate difference
would exceed w. If F never flags rho then F u_k=0 for all k by positivity,
so R_ab F v_ab=0. The miss effect M=I-F is a positive contraction and

    <v_ab|M|v_ab> >= ||M v_ab||^2 >= ||R_ab v_ab||^2.

This is a row identity. Replacing a probability by a ratio of dimensions
alone would not establish the bound for a coherent adaptive reader.
Sum the inequalities. The miss probability is at least

    B = lambda^(-N) h_in^T K_(D-2w)^N h_in,                         (2)

where h_in is h restricted to [w,D-w]. This is exactly the probability
that the stationary ladder stays at least w away from the exterior
throughout the window. For a selected initial and final level one may
also use the R284 uniform legal bridge. Its miss is at least

    (A_(D-2w)^N)_(a-w,b-w) / (A_D^N)_(a,b)

for interior endpoints with positive denominator. These are lower bounds,
not assertions that an arbitrary matrix with the zeros (1) is realizable.

The eigenvalues of K_d are cos^2(pi j/(2(d+2))) for j=1,...,d+1 by
the sine basis. All are nonnegative. Set L'=L-2w, mu=cos^2(pi/(2L')).
The inner product of h_in with the positive unit top vector for the
smaller interval is at least sqrt(L'/L). Indeed in centered coordinates
the entries apart from normalization are cos(pi x/L) and cos(pi x/L')
with the same x. Keeping just that eigenvector gives

    B >= (L'/L) (mu/lambda)^N.

For w=0 this is one. Uniformly when 1<=w=o(D),
log(lambda/mu)=(1+o(1)) pi^2 w/L^3 by the mean value theorem, which
proves the horizon bound. For N<=C D^2 the last display also forces
linear reader width for any nonvanishing guaranteed power, by passing
to a subsequence if needed. Stopping at the first flag before a fixed
deadline is included as a single binary effect.

Why exact zero matters
----------------------
If Tr(F rho)<=eps, (1) gives instead

    miss >= [sqrt(B) - sqrt(eps/lambda^N)]_+^2.

Use the reverse triangle inequality in the direct sum over (a,b) of
R_ab M v_ab. In the subtracted term replace P_ab u_k by u_k by (1).
For fixed k, sum h_a h_b over b=a+N-k is at most one, and
sum_k ||F u_k||^2 <= eps. There is no cubic claim at fixed positive
eps. In fact width-zero classical counting then suffices in O(D^2)
starts. Flag if the observed cumulative range never exceeds D.
Every closed source flags, including off-code outcomes if these are
flagged immediately. The ideal false flag probability is the R283
survival probability. For example, in blocks of 16(D+1)^2 steps the
ideal probability that even the endpoint displacement has magnitude at
most D is at most (2D+1)/sqrt(16(D+1)^2+1) < 1/2. Use the central
binomial bound choose(2n,n)/4^n <= 1/sqrt(n+1), by induction. Independent
ideal block counts then give error below 2^(-b) in b such blocks.

A streaming upper construction
------------------------------
Use the reader's own ladder centered at zero with positions -H,...,H,
H>=D. Shift by H for nonnegative physical levels. Start at zero.
Maintain one surviving vector per accumulated excess s. Its logical
meaning after t steps is the normalized uniform superposition of paired
prefixes finishing at s that have stayed in [-H,H]. The dimension on
the continuing branch is at most 2H+1. Flags and exits are classical.

On each release flag off-code input. For a paired letter y add its
charge minus one to s. On exiting [-H,H] stop with NO flag. At each
allowed new s' combine all old (s,y) with s'=s+occupied(y)-1 by
projecting onto the unit vector with components

    sqrt( b_t(s)/b_(t+1)(s') ),

where b_t(s) counts the surviving paired prefixes. Reject the orthogonal
complement. The recursion for b makes this a unit vector. Reset the
successful direction to the single new memory state at s', coherently
across the different s'. Every success discards a fixed charge one.
The operation respects charge since the merged inputs all have total
charge s'+H+1. Orthogonal flag and exit spaces are handled by discarded
systems taking the corresponding charges, with arbitrary neutral labels.
The partial isometries extend sectorwise with fresh workspace.

Induction on t gives the stated prefix meaning. Every ideal product
passes since in a surviving fixed-charge sector it has equal amplitudes.
The exit outcome cannot occur on a closed source. On a single allowed
paired basis string, after every successful compression the reader's
charge remains exactly that string's excess. No prefix of such a string
leaves [-D,D]. The same holds on linear combinations, even when
entangled with earlier records. Off-code components cannot create an
exit because they are flagged and every preceding paired prefix is legal.

Thus on a width D source the only no-flag contribution is the final
projection onto uniform reader-legal paths. Starting the source at a
and ending at b, its paired output is supported on a subset of those
paths of size at most (A_D^N)_(a,b). Conditioning on start charge
is allowed by covariance. Finer spectra use a single unit-spaced
residue class on these paths. By Cauchy-Schwarz the worst miss is

    max_(a,b) (A_D^N)_(a,b) / (A_(2H)^N)_(H,H+a-b),                 (3)

over positive numerators. Equality for an arbitrary start follows
by the uniform legal bridge from R284. No stationarity is needed.

For a simple completely finite choice take H=2L-1, N=4L^2. The sine
sum bounds the numerator divided by 4^N by
    (2/L) sum_(j>=1) exp(-pi^2 j^2) < (2/L) 0.000053
using cos x <= exp(-x^2/2) on [0,pi/2]. For the denominator the
length parameter is 4L. The central start kills even j. The first
product of sines is at least 1/sqrt(2), and cos x >= exp(-x^2)
for x<=pi/4 by integrating tan x <= 2x. Hence denominator /4^N is
at least
    (2/(4L)) [exp(-pi^2/8)/sqrt(2) - sum_(odd j>=3) exp(-pi^2 j^2/16)]
    > (2/(4L)) 0.19.
The two series estimates follow by geometric tails from the ratio
of the first two terms. Therefore (3) is below 0.002. Repeating
fresh reader blocks multiplies the upper miss bounds conditional on
each preceding record. The ideal still has no false flags. This prices
charge width and coherent storage, leaving gate and calibration costs
outside the model.
"""

from fractions import Fraction
from itertools import product
from math import cos, exp, log, pi, sqrt

import numpy as np


def rows(d, start, n):
    """Exact integer row of A_d^n."""
    vec = [int(i == start) for i in range(d+1)]
    for _ in range(n):
        pad = [0]+vec+[0]
        vec = [a+2*b+c for a, b, c in zip(pad, pad[1:], pad[2:])]
    return vec


def reader_risk(d, h, n):
    assert h >= d
    denominator = rows(2*h, h, n)
    return max(Fraction(v, denominator[h+a-b]) for a in range(d+1)
               for b, v in enumerate(rows(d, a, n)) if v)


def stationary(d, w, n):
    """Evaluate (2) by the spectrum, keeping the eigenvalue ratio scaled."""
    assert d >= 2*w
    L = d+2
    small = L-2*w
    grid = np.arange(1, small, dtype=float)
    h = sqrt(2/L)*np.sin(pi*(grid+w)/L)
    coeff = sqrt(2/small)*np.sin(pi*np.outer(grid, grid)/small) @ h
    decay = (np.cos(pi*grid/(2*small))/cos(pi/(2*L)))**2
    val = np.dot(coeff**2, np.minimum(1., decay)**n)
    bound = (small/L)*(cos(pi/(2*small))/cos(pi/(2*L)))**(2*n)
    assert val+1e-10 >= bound
    return val


def threshold(d, w, alpha=.05):
    """First horizon not ruled out by (2), in floating point."""
    lo, hi = 0, 1
    while stationary(d, w, hi) > alpha:
        lo, hi = hi, 2*hi
    while hi-lo > 1:
        mid = (lo+hi)//2
        if stationary(d, w, mid) > alpha:
            lo = mid
        else:
            hi = mid
    return hi


def explicit(d, w, n):
    """Enumerate paired histories and a width-limited streaming effect.

    Use H=floor(w/2) here so its memory fits the proposed lower bound.
    Count all surviving amplitudes and form F as the sum of the flag
    contributions at the first failing contact. Previous charge cells
    must be kept coherent. An unspecified suffix is traced out.
    """
    H = w//2
    letters = (-1, 0, 0, 1)
    active = np.ones((1, 1))
    levels = [0]
    flag = np.zeros((4**n, 4**n))
    for t in range(n):
        old = np.kron(active, np.eye(4))
        destinations = [s+v for s in levels for v in letters]
        levels = sorted({v for v in destinations if abs(v) <= H})
        active = np.zeros((len(levels), 4**(t+1)))
        for j, s in enumerate(levels):
            ids = np.flatnonzero(np.array(destinations) == s)
            block = old[ids]
            coeff = block.sum(axis=1)
            coeff /= np.linalg.norm(coeff)
            active[j] = coeff @ block
            rejected = block.T @ (np.eye(len(ids))-np.outer(coeff, coeff)) @ block
            flag += np.kron(rejected, np.eye(4**(n-t-1)))
        np.testing.assert_allclose(active @ active.T, np.eye(len(levels)), atol=1e-12)
    paths = np.cumsum(list(product(letters, repeat=n)), axis=1)
    for s in range(-n, n+1):
        assert np.max(abs(flag[:, paths[:, -1] == s].sum(axis=1))) < 1e-12
    for t in range(n):
        far = abs(np.subtract.outer(paths[:, t], paths[:, t])) > w
        assert np.all(abs(flag[far]) < 1e-12)
    h = sqrt(2/(d+2))*np.sin(pi*np.arange(1, d+2)/(d+2))
    lam = cos(pi/(2*(d+2)))**2
    mass, inside, risk = 0., 0., 0.
    for a in range(d+1):
        levels = a-paths
        legal = ((levels >= 0) & (levels <= d)).all(axis=1)
        inner = ((levels >= w) & (levels <= d-w)).all(axis=1) & (w <= a <= d-w)
        for b in range(d+1):
            valid = legal & (levels[:, -1] == b)
            if not valid.any():
                continue
            weight = h[a]*h[b]/(4*lam)**n
            mass += weight*valid.sum()
            inside += weight*(valid & inner).sum()
            residual = flag[:, valid].sum(axis=1)
            assert np.max(abs(residual[valid & inner]), initial=0.) < 1e-12
            risk += weight*residual[valid].sum()
            if H >= d:
                denominator = rows(2*H, H, n)[H+a-b]
                miss = 1-residual[valid].mean()
                assert abs(miss-valid.sum()/denominator) < 1e-12
    assert abs(mass-1) < 1e-12
    if d >= 2*w:
        assert abs(inside-stationary(d, w, n)) < 1e-12
        assert risk <= 1-inside+1e-12


def main():
    for d, w in [(4, 0), (6, 2), (7, 3), (1, 2), (2, 4), (2, 6)]:
        explicit(d, w, 4)
    print("Six 256-history streaming checks, including early flags and ladder exits.")
    print("Width-one reader, stationary source. Floating-point necessary horizons.")
    print(" D     miss floor at 2L^2     first N not excluded for 95%    N/L^3")
    for d in [4, 8, 16, 32, 64, 128, 256]:
        L = d+2
        cut = threshold(d, 1)
        print(f"{d:3} {stationary(d,1,2*L*L):21.8f} {cut:32d} {cut/L**3:12.6f}")
    print(f"Limiting lower coefficient {log(20)/pi**2:.8f}")
    print("Streaming construction, exact integer path ratios printed as decimals.")
    print(" D    reader width    contacts     worst miss")
    for d in [0, 1, 2, 4, 8, 12]:
        h, n = 2*(d+2)-1, 4*(d+2)**2
        risk = reader_risk(d, h, n)
        assert risk < Fraction(1, 500)
        print(f"{d:2} {2*h:15} {n:11} {float(risk):14.9f}")
    upper = exp(-pi**2)/(1-exp(-3*pi**2))
    lower = exp(-pi**2/8)/sqrt(2)-exp(-9*pi**2/16)/(1-exp(-pi**2))
    assert upper < .000053 and lower > .19 and 4*upper/lower < .002


if __name__ == "__main__":
    main()
