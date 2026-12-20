# Same mean in every lane, different conserved mean response

For the charged twin gas in [Moving boundaries](FRONTS.md), even pointwise agreement on every
planar test does not force a common response on space-time means. The
obstruction is present in the measured density alone.

## A fixed pattern forced by a capacity bound

Take any spatially periodic orbit of the reversible finite device on which
the mean microscopic current of the two copies is symmetric at every
measured tick. The copies need not agree. Write $C=1023$ for the upper
bound on each lane. At a site replace every count $w$ by its hole count
$C-w$. The hole current is symmetric after averaging the copies, since
the all-full table is symmetric. Let $h$ be the total holes over both
copies and $m$ the number on moving lanes there. In unscaled units,
symmetry of the time-space entries gives

$$
m = \sum_{\text{copies, lanes}} (C-w)\frac{u_1+u_2+u_3}{4}
\le h/2 .
$$

Consequently at least half the holes stay put through streaming. Each gate
preserves the time charge on its site and hence the number of holes there.
The two substeps act on separate copies. Thus
$h(t+1,x)\ge h(t,x)/2$. A site with a hole can never become full.
On a periodic orbit the mask $P(x)=1[h(t,x)=0]$ is therefore constant
in time. Finite reversible dynamics on a finite torus gives periodicity.
The same reasoning applies to either copy alone if its own current is
symmetric. For synchronized trajectories the mask is fixed even without
periodicity. In the first substep at a full site, a forward mixture with a
nonfull neighbour contains at most half its holes, since that neighbour
has a symmetric current. The gate cannot select that neighbour as a moving
target. A stationary swap can occur only for zero arriving holes. Without
a swap, all arriving holes are on moving lanes, incompatible with symmetry
at the next synchronized tick unless there are none.

## A response invisible on planar tests

Let $H_{00}(t,x)$ be one if the site is full and no other position in its
surrounding $3\times3\times3$ cube is full. Set all other entries to zero.
This is a single translation-invariant finite-window rule. The mask can
be read by comparing $S_{00}$ to its maximum. Symmetry and conservation
are exact since $H_{00}$ is independent of time. Every uniform input
gives zero. So does every planar profile of the tested form, regardless
of speed, width or grouping. If a spatial mask component vanishes, a unit
step along that axis retains phase. If all three equal one, the offset
$e_1-e_2$ retains phase. In either case a full site has a full neighbour
in the cube. Thus adding $H$ to $`G_*+\kappa(S-S_*)`$ preserves every
single-front test, including exact grouping on isolated planar jumps.

## An inhomogeneous fixed point of the actual gates

For each label choose the first spatial axis $d(u)$ where $u_d=0$.
Every label has such an axis and the ten labels collectively use all
three. In both copies, in all four lanes of that label, use

```math
w_u(x) = \begin{cases}1023 & x_{d(u)}\text{ even},\\
1 & x_{d(u)}\text{ odd}.\end{cases}
```

Every lane is constant in its streaming direction. When a forward star
admits a two-pattern plan, the predicted mixture equals its center. The
stationary choice has an identity swap. For a backward star the predicted
mixture equals the predecessor for the same reason, so no moving swap is
chosen. The twin update therefore fixes this pattern. All occupancies are
positive. Every individual lane has mean 512, exactly as in the calibrated
reference. The full sites are precisely the even-even-even sites, all
isolated. The added mean response is $1/8$ in component 00, versus zero
at the uniform reference. The distinction persists on every even torus.

Any attempt to join these patterns must respect the frozen mask. In
particular a periodic interpolation cannot change a column's full mask
with time. The example uses the allowed capacity and is outside the
smaller integer calibration box. If the domain consists **only** of
histories with every count in $[8,1016]$, use the effective bound 1016
and alternate 1016 with 8. The same proof works in that domain. A
stricter domain of prescribed tables requires checking membership
separately. These examples make no claim about an unbounded gas, about
a response required to conserve on nonsymmetric histories, or about
periodic geometric step fields.

Run `python -B Match.py` from this folder to check the fixed patterns
against the project gates. The monotonicity argument is analytic.

[Checker](Match.py) · [Recorded run](Match.txt)
