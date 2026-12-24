[All studies](../../README.md) · [Original source](../../../../papers/records-2026-12-25/Inside-R122/Sky/Proof.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#holding)

# How the full parameter region was covered

[Result](README.md) · [Executable certificate](../../../../papers/records-2026-12-25/Inside-R122/Sky/check.py) · [Transcript](../../../../papers/records-2026-12-25/Inside-R122/Sky/check.txt)

Write $h(t)=a f(t)$ where $a=100/\sqrt{A+B+E}>0$ is an amplitude in this proof, $x=B/(A+B+E)$, $y=E/(A+B+E)$, and
$$
 f(t)=[1+x(t^3-1)+y(t^4-1)]^{-1/2}.
$$
The measured vector is $a v(x,y)$ and the quantity to be bounded is $`a h_*(x,y)`$ with $`h_*`$ either the integral of $f$ over $[0,1]$ or its cubic mean with weight $3t^2$ on that interval. Use $Y$ for the archived vector and $V$ for its positive definite covariance. The code checks its six paired blocks and one scalar block. Let $B_0=22.38$.

## Domain reduction

Every feasible model has $|a v_i-Y_i|\le\sqrt{B_0 V_{ii}}$. If $x+y\ge3/4$, then the radial shape value at $t=3.33$ is at most $[1+3(3.33^3-1)/4]^{-1/2}$. At $z=0.295$, since $f(t)\ge t^{-2}$ for $t\ge1$, the transverse shape is at least $z/(1+z)$ and the radial one at least $(1+z)^{-2}$. The isotropic shape is at least $(z^3/(1+z)^4)^{1/3}$. Their ratio contradicts the simultaneous coordinate bounds in the script. Thus $x+y<3/4$. The initial mesh of denominator 32 uses every nonnegative cell whose lower left lies strictly below that line. Every upper right has $x+y<0.8$.

## Integration enclosures

Use 20-point Gauss–Legendre quadrature with Arb nodes, weights and ball arithmetic. For the past, split at $1,1.4,1.96,2.744$ and the requested endpoint, dropping unnecessary cuts. For the future use eighths. Include a $10^{-7}$ ball for each full integral and each of its first parameter derivatives.

Take the complex disk about each subinterval midpoint with radius twice its half-length. On the past intervals that radius is at most one third of the midpoint. Thus $|\arg t|\le\arcsin(1/3)<\pi/8$ and $|t|<4.5$. The real parts of $t^3,t^4$ are nonnegative. The real part of the denominator before taking the square root exceeds 0.2. On the future disks $`|\mathrm{Im}\,t|\le1/8`$, $`-1/16\le\mathrm{Re}\,t\le17/16`$. For $`u=\mathrm{Re}\,t\ge0`$ the real part of $t^3$ is bounded below by $-2/8^3$ by minimizing $u^3-3u/64$. The same bound holds at negative $u$ in the stated range. The real part of $t^4$ is at least $-8/8^4$ by completing a square. The denominator has real part above 0.19. The principal roots are analytic.

Consequently $f$, its two partials, and on the future disks $3t^2 f^3$ and its two partials, all have modulus below 5000. For example $\partial_x f=-(t^3-1)f^3/2$ and $\partial_y f=-(t^4-1)f^3/2$. The Taylor tail after degree 39 on the real interval is bounded by $2(5000)2^{-40}$ by Cauchy's estimate. The quadrature is exact on the polynomial. Positivity bounds the error by twice the tail bound times the interval length. Summed over length at most 2.33 this is below $10^{-7}$. Root and derivative operations at the isotropic and cubic-mean entries are then performed on the resulting balls.

## Global exclusion by linear inequalities

Each $v_i$ decreases with $x,y$ and $`h_*`$ increases. All entries are convex. Indeed $f$ is positive log-convex in these parameters. Integrating a log-convex function with positive weights preserves log-convexity by Hölder. Products and positive powers preserve it as well. This includes both nonlinear means.

For every real vector $w$ a necessary condition for feasibility is

```math
 a\,w^T v\ge b,\qquad b=w^T Y-\sqrt{B_0 w^T Vw}.
```

This follows directly by Cauchy–Schwarz in the measured ellipsoid. The computation chooses convenient directions by a floating-point projection at a representative shape with amplitude clipped against the limit being challenged. It converts the proposed components to balls and checks the necessary inequality afresh. A poor choice can only make exclusion harder.

In each shape cell, the coordinate inequalities give conservative amplitude endpoints $a_-,a_+$ by monotonicity, using lower and upper rounded values. Reject an empty interval. For a trial lower exclusion $`a h_*\le T`$ with $b>0$, necessarily $`w^Tv-bh_*/T\ge0`$. This same inequality applies to a trial upper exclusion $`a h_*\ge T`$ with $b<0$. In the other cases use the simpler $w^Tv\ge\min(b/a_-,b/a_+)$. Monotonicity alone also excludes some cells.

To upper bound any resulting signed sum, majorize its positive terms by bilinear interpolation of their four corner values. This holds by convexity applied one coordinate at a time. For negative terms multiply the convex tangent lower bound at the lower left by the negative coefficient. The sum of these majorants is bilinear, so its maximum is at a corner. The script rejects a challenged half-region only when all four upper values are strictly below the necessary bound. Otherwise it splits the cell into four. All cells ended with both halves excluded. The denominator cap is an assertion that fails the run if the enclosures are inconclusive.

Thus the reported bounds cover the continuous region including zero matter or radiation wherever feasible. They are outer bounds with nearby verified witnesses. The result uses the software's ball arithmetic and the written remainder proof. There is no claim of a Lean verification of the survey analysis.
