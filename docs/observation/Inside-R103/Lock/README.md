[All studies](../../README.md) · [Original source](../../../../papers/observation-2026-12-24/Inside-R103/Lock/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#observation)

# Why travelling together is the optimal preparation

[R103](../README.md) · [Independent reference](../Reference/README.md) · [Calculations](../../../../papers/observation-2026-12-24/Inside-R103/Lock/check.py) · [Outputs](../../../../papers/observation-2026-12-24/Inside-R103/Lock/results.txt) · [Lean steps](../../../../papers/observation-2026-12-24/Inside-R103/Bridge.lean)

**Question.** In a reader of given size, which moving preparation makes all the clock transitions as easy to compare as they could possibly be? Require the meter to conserve both energy and momentum. Keep a previously encoded phase, as in R102.

**Result.** For three or more consecutive equally spaced positive rest masses on the same Lorentz shell law, the ideal finite-reference ceiling is attainable exactly when all components move at the same velocity. The reference must advance in the same steps of energy and momentum. This conclusion makes no comparison of events at a distance.

## 1. A clock selects a common step

Use $d\ge3$ clock labels, positive weights $w_j$ summing to one, and $c_j=\sqrt{w_j w_{j+1}}$, $s=\sum c_j$. Each label carries sharp additive charges $P_j=(E_j,p_j)$ in a real vector space. The $P_j$ are distinct. A reference, initially independent, occupies at most $D\ge2$ distinct joint values. Internal degeneracy is allowed. Every output effect must commute with the sum of the charges. Treat sharp momenta as ideal sectors. Finite packets require additional modelling.

The [spectral argument](../Reference/README.md) works verbatim with vector differences $\Delta_j=P_{j+1}-P_j$. For a reference with sector amplitude norms $a_r$, normalized in square sum, the score is bounded by

$$
S\le\sum_j c_j\sum_r a_r a_{r+\Delta_j}
\le s\cos\frac{\pi}{D+1}.
$$

For each nonzero difference the directed links form a disjoint union of finite paths because the additive group has no torsion. The largest path eigenvalue, with half-weighted links, for length $k$ in vertices is $\cos(\pi/(k+1))$ by the positive sine vector. Equality for a difference needs every vertex on one path. A finite set which is a full arithmetic progression fixes its step up to sign, since its two endpoints are the extremal points of its segment. Thus all adjacent differences must agree up to sign. A sign reversal would repeat a clock label. All steps are the same. This proof also bounds mixed independent references by convexity. Conversely, given a common step, take the sine vector on the matching path. All first harmonics are attained by the invariant sector measurements of Reference. Choice of reference charges and availability of those measurements are explicit resources.

## 2. A common step selects the velocity

Write the Lorentz form after [calibration](../Cone/README.md) as $P^2=E^2-|p|^2$. Assume a future shell $P_j^2=(m+jh)^2$ with $m,h>0$. For $P_j=P_0+j\Delta$, comparison at $j=0,1,2$ gives

$$
\Delta^2=h^2,\qquad P_0\cdot\Delta=mh.
$$

Then $\Delta-(h/m)P_0$ is null and orthogonal to a timelike vector. It vanishes, as can be checked in the rest frame of $P_0$ or by Cauchy–Schwarz. Hence $P_j=(m+jh)U$ with the same unit future vector $U$ for every level. The converse is immediate. The spin, spatial dimension and rest masses have not been selected by this optimization. [Lean](../../../../papers/observation-2026-12-24/Inside-R103/Bridge.lean) checks the three-point identity on one spatial axis.

There is also a direct phase interpretation. Along the common ray $x=vt$, a plane wave has frequency $E_j-p_j\cdot v=(m+jh)\sqrt{1-|v|^2}$. The same rate that makes the pulse comparisons reciprocal appears in the internal clock. Inserting only the larger coordinate energy $E_j$ into the clock phase would miss the spatial phase. On a line the same rapidity gives $v=\tanh\eta$, $U=(\cosh\eta,\sinh\eta)$. This agreement is conditional on the wave phase rule, the common dispersion relation and the preparation. A joint boost of the entire apparatus is an invertible linear change of every charge, preserving every edge of the reference graph.

## 3. A second route without assuming a quadratic dispersion

For any smooth, strictly convex, growing positive shell $E_m(p)=m f(p/m)$, the same three-point test forces equal velocities. The middle momentum per unit mass is a strict weighted average of the two outer momenta per mass unless they agree. The same averaging identity for energy per mass and strict convexity forces equality. The derivative $\nabla f$ then gives a common group velocity. Conversely any common momentum per mass gives the common step. Identical velocities are sufficient when the gradient is injective.

The optimization therefore does **not** single out Einstein kinematics. For example, $f(q)=1+|q|^2/2$ works and gives a different phase rate. But requiring the optimized phase clock to be reciprocal with the measured signal front supplies a missing equation. In centred ellipsoid units, let $v=\nabla f(q)$ cover the open unit ball and normalize $f(0)=1$, $\nabla f(0)=0$. Assume a smooth invertible gradient and that the phase difference measured on the ray is the physical clock rate per unit rest gap. Then

$$
f(q)-q\cdot v=\sqrt{1-|v|^2}.
$$

Differentiate in $v$. The $\nabla f$ terms cancel, leaving $q=v/\sqrt{1-|v|^2}$. Substitution gives $f(q)=\sqrt{1+|q|^2}$. This derives the positive shell **given** actual reciprocal tick readings, common mass scaling and regularity. Triangle equality alone proves the existence of a calibration. It cannot say that the physical clocks use it.

There is a way to state the freedom without mass scaling. Let $F_j(v)=E_j(p_j(v))-p_j(v)\cdot v$ for each differentiable branch, with $\nabla E_j(p_j)=v$. Even if all measured adjacent rates are $h\sqrt{1-|v|^2}$, all that follows is $F_j(v)=G(v)+(m+jh)\sqrt{1-|v|^2}$ for a common unknown $G$. The inverse relations $p_j=-\nabla F_j$ and $E_j=F_j+p_j\cdot v$ leave a common carrier sector invisible to every gap measurement. The checker uses $G=-0.1|v|^2$, which preserves rest normalization and local convexity while shifting the dispersion. An independent energy or momentum measurement, a consistent comparison with a vacuum sector, or an independent mass-scaling argument is needed to remove it.

## 4. The cost of preparing the wrong momentum

For the eight R101 masses, the exact reference size needed to exceed the R102 classical benchmark is seven for the common-velocity ladder. For common nonzero momentum at $k^2=65/3$ the [integer bounds](../Reference/README.md) are 10,061 through 18,925. Both statements use unlimited choice of invariant measurements and count occupied reference sectors. They concern different physical preparations. The severe penalty comes from resolving distinct resonances exactly. It is not a claim of a discontinuous resolution for a finite-duration laboratory device.

For $r$ rationally independent active gaps and fixed positive coefficients, with $D$ reference sectors the best deficit is of order $D^{-2/r}$ as $D$ grows. For the upper estimate take a box of side $\lfloor D^{1/r}\rfloor$ and a product sine vector. For the lower estimate let $\lambda$ be the top score on any induced graph of $D$ sites. The exponential trace sums closed walks with nonnegative weights. Keeping all walks on the infinite lattice instead of requiring that they stay on the chosen sites yields

$$
e^{t\lambda}\le D\prod_{j=1}^r I_0(tc_j)
\le D e^{ts}\prod_{j=1}^r\sqrt{\pi/(8tc_j)}.
$$

Here $I_0(x)$ is the mean of $e^{x\cos\theta}$ on $[-\pi,\pi]$. Expand the exponential and integrate to count walks with net displacement zero. The second bound follows by $1-\cos\theta\ge 2\theta^2/\pi^2$ and extending the Gaussian integral. Set $t=r/[2(s-\lambda)]$ to obtain the claimed power. Coincident steps are combined before counting independent directions. The seven-gap and one-gap limits differ in how rapidly accuracy improves with added reference levels.

## 5. Why the correlated code is cheaper

For a jointly prepared code $\sum_j a_j |j\rangle|\overline j\rangle$ with definite total charge $Q$, the second register can carry the complement $Q-P_j$. Every operation on the logical subspace then preserves the charges. If all $P_j$ differ, the complementary vectors in a fixed-total pure encoding must be orthogonal. Discarding them destroys the timing coherences. The phase is readable jointly, and a common free evolution multiplies the entire code by one phase. **Something must still write the time.** See [Delay](../Delay/README.md) and [the scattering construction](../Carrier/README.md). Neither uses an initially independent clock in place of the required correlation.
