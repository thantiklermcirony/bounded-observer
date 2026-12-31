# Five sites are necessary and sufficient for one patch

**R465 · Daniel John Murray · Mathematical draft for review**

[Winding test](First.md) · [Tick readout](Return.md) · [Checks](small.py) · [Transcript](small.txt)

For the seven positive binary steps in a periodic cube of side $N\ge4$, one normalized spatial profile can detect every nonzero winding using **five occupied vertices**. Four cannot. Among five-site profiles the largest possible worst bond coefficient in the contrast is $\sqrt2-1$, compared with $1/4$ for the uniform eight-site cube. This optimizes the contrast per unit link weight, with the twist factor removed. It gives no positive lower bound on that factor over unbounded windings.

## A square and a tip

Use the conventions and assumptions of [First](First.md). Place nonnegative real amplitudes $a_x$ on the following five sites, dividing all entries by $\sqrt{2+2\sqrt2}$.

| Site | Unnormalized amplitude |
|---|---:|
| $000,110$ | $1$ each |
| $100,010$ | $2^{-1/4}$ each |
| $111$ | $2^{1/4}$ |

Use the same internal vector across the patch and average uniformly over an internal basis as before. Put $h_s=\sum_x a_xa_{x+s}$ on the covering lattice, extending by zero. No two occupied sites have a nonzero ordinary wrap in a positive-step comparison. Expanding the energy gives
$$
 D(\theta)=\frac2d\sum_{s,z}h_s t_{s,z}(1-\cos(z\cdot\theta)).
$$
For $s=0$ we have $h_0=1$. The four edges to the tip cover $001,011,101,111$. The square covers $100,010,110$. The smallest $h_s$ is $1/(2+2\sqrt2)$, attained for $011,101,110$. Even equal amplitudes would give minimum $1/5$.

The zero test in [First](First.md) carries over. For the total winding weight and second moment the improved estimates are

```math
 T\le(1+\sqrt2)d\,\mathbb E_\theta D,\qquad
 J\le(1+\sqrt2)d\,\Delta_\theta D(0)
```

with a uniform twist for the first estimate. The finite tick estimator applies unchanged since the profile has unit norm.

**Phase convention.** In the boundary gauge $f_{x+Nw}=e^{iw\cdot\theta}f_x$, prepare the listed amplitudes at their specified lifts. If a translated patch uses lifts $x+Nm_x$ of room representatives $x$, the representative amplitudes must be $e^{-im_x\cdot\theta}a_{x+Nm_x}$. In a periodic gauge $g_x=e^{-ix\cdot\theta/N}f_x$ the bond phase is $e^{iv\cdot\theta/N}$ for displacement $v$. Apply that same gauge change to the preparation. Holding the numerical amplitudes fixed in the periodic gauge would generally give a signal even for ordinary short links.

## Optimality among single patches

Consider one normalized resident launch per setting with a common support budget, comparing its energy at a generic twist with its untwisted energy. Require zero contrast for each ordinary link and nonnegative contrast for each possible winding, strictly positive for every nonzero winding. This is the additive, bond-by-bond criterion. It allows complex launch phases. The lower bound uses only scalar links $A_v=I_d$, so it applies also to component-dependent launches. For a mixture, count the joint footprint of its preparations.

For each positive step $s$, let $\gamma_s(\theta)$ be the sum of the launch overlaps $\langle f_x,f_{(x+s)\bmod N}\rangle$ including the ordinary wrap phase $e^{i\lfloor(x+s)/N\rfloor\cdot\theta}$, averaged over preparations if needed. The inner product is linear in its second entry. For a scalar identity link the contrast is

```math
 2\big[\mathrm{Re}\,\gamma_s(0)-
 \mathrm{Re}(e^{iz\cdot\theta}\gamma_s(\theta))\big].
```

Since $z\cdot\theta$ is dense modulo $2\pi$, nonnegativity for every winding requires $`\mathrm{Re}\,\gamma_s(0)\ge|\gamma_s(\theta)|`$. Equality of the real parts for $z=0$ forces $`\gamma_s(\theta)=\mathrm{Re}\,\gamma_s(0)>0`$, using strict detection. Thus the coefficient is at most $2\sum_{x\to y}b_x b_y$ where $b_x$ is the root mean square norm at vertex $x$ at zero twist and the sum runs over pairs of displacement $s$ modulo $N$. Here $\sum b_x^2=1$ by normalization. Each unordered pair can cover at most one positive step. Four vertices give at most six pairs.

**Lifting five vertices.** Join every pair with difference $\pm s$ modulo $N$, giving a graph with at least seven edges and all seven labels. It is connected since a disconnected graph on five vertices has at most six edges. Each oriented edge has an integer increment $\pm s$. Every cycle has zero integer sum. To verify this, a simple cycle of length at most four can wind only for a four-cycle with $N=4$. Then all increments have the same sign in a winding coordinate, hence the same orientation. In every other coordinate the four entries must be all zero or all one in magnitude. All four edges therefore have the same label, and both diagonals are unusable since their winding coordinate differs by two. The fifth vertex supplies at most four more labels, a contradiction. Every five-cycle has a chord and splits into shorter cycles. Consequently we may lift the vertices consistently to $\mathbb Z^3$, including for odd $N$.

**The bottleneck.** Reduce the lifted vertices modulo two. All seven nonzero differences must occur, so the five residues are distinct. The three missing points in $\mathbb F_2^3$ lie on an affine plane of four points. Thus the five present ones comprise the opposite parallel plane and one extra point. The four differences from that extra point each occur once. The three within-plane differences each occur twice in the parity picture. At least one of these three has just one usable pair in the integer lift. Otherwise all ten pairs would be useful, which would make all five lifted points comparable in coordinate order and within unit span on every coordinate. Such a chain has at most four points.

Let $t$ be the smallest of the seven sums $\sum_{x\to y} b_x b_y$. Write $a$ for the amplitude norm at the extra point. Choose a within-plane difference with just one usable pair. That pair has product at least $t$, so its squared norms sum to at least $2t$. Each of the remaining two plane points has norm at least $t/a$ because its difference to the extra point is unique. Hence
$$
 1\ge a^2+2t+2t^2/a^2\ge (2+2\sqrt2)t.
$$
The displayed patch attains the bound. This proves optimality for the stated criterion. Multiple distinct spatial probes, nonlinear processing of other observables and a prior bound on winding vectors are outside this comparison.

**Synthetic checks.** Fixing one $111$ pair by translation, [the script](small.py) exhausts the four- and five-site supports at $N=4,5$. Each room has zero covering four-site choices and 50 covering five-site choices in that enumeration. It also checks 192 single-bond energies in both gauges, including translated patches across the cut. Omitting the launch phase in the periodic gauge produces a false short-link contrast of about $1.12$ at $N=4$.
