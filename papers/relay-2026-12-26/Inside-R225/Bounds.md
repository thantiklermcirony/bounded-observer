# How a finite apparatus can bracket its own geometry

[Guide](README.md) · [Pulse work](Work.md) · [Reconstruction script](bounds.py) · [Results](bounds.txt)

The exact sign theorem concerns whole supports. Here is a measurement procedure that produces **finite intervals** under its hypotheses. A location where a signal is actually found and a transfer that is actually excited provide opposite bounds. The widths of those intervals can be calculated without a known mass, rate of convergence or angular spectrum.

## 1 · Two readings

Use the orientation of [Work](Work.md) and let $D$ be the inferred future, $K$ its dual. Assume the work signs hold throughout this future in the chosen orientation. Choose a reference displacement $e$ in its interior and a reference frequency in the interior of $K$ taking value one at $e$. For instance, a positive sum of independent oriented signal displacements supplies $e$ and a positive sum of independent work transfers, normalized on $e$, supplies the frequency. Use these for coordinates, so the pairing is $Et+k\cdot r$ and $e=(1,0)$.

Write $`B=\{k:(1,k)\in K\}`$. It is a compact convex body with zero in its interior. For a coordinate direction $d$ let $H(d)=\max_{k\in B}k\cdot d$. Every nonzero pulse transfer is the linear functional $x\mapsto Q_x(f)$ in $K$. Divide by its reading on $e$ to get $(1,k_f)$. Conversely, any nonzero oriented signal displacement in the support can be normalized to $(1,r)$. Duality gives

$$
 H(d)\ge k_f\cdot d,\qquad 1+k\cdot r\ge0\quad(k\in B).
$$

So an observed signal at $r=-s d$, $s>0$, gives $H(d)\le1/s$. A faster signal **lowers** the upper bound on normalized momentum in these units. Both inequalities hold for a general convex cone before selection of the quadratic form.

## 2 · A detector cell and a stopping rule

Assume each normalized location is known only within $\ell^1$ error $\delta$. A nonzero response against a test supported in such a cell suffices to locate at least one support point in its closure. A frequency window, an unresolved correlation or a model's extrapolated group speed alone need not do that.

First obtain cells centred at $-s d$ for the signed coordinate axes $d=\pm e_i$, with $s\ge s_{\min}>\delta$. For any $k\in B$ choose the signed axis of its largest component. The corresponding reading gives

```math
 \|k\|_\infty\le M=\frac1{s_{\min}-\delta}.
```

Then every cell centered at $-s d$ bounds $H(d)$ from above by $(1+\delta M)/s$. If an estimated normalized pulse transfer $\tilde k$ has component errors at most $\epsilon$, it gives a lower bound $`\tilde k\cdot d-\epsilon\|d\|_1`$. Intersect the intervals for all applicable measurements. Confidence levels and calibration errors must apply jointly. Here all errors are deterministic bounds.

More generally the available cells give half-spaces $1+k\cdot \tilde r\ge-\delta M$. Maximize $k\cdot d$ over their intersection and the known box for a tighter upper bound. The lower bound is the maximum over the pulses. **Stop when the gap is small enough for the quantity under study.** A reversed interval means at least one premise, error bound or calibration has failed. Agreement in finitely many directions does not prove the global sign theorem.

With improving resolution, dense normalized response directions and dense controls from Work section 4, these bounds converge to the same support function. On the outside this follows from compactness and the closed convex conic hull of the response support being $D$. On the inside real superpositions approximate a spectral selection about a chosen nonzero oriented support point and its reflection in the weighted squared-integral norm of Work. Explicitly weight the signed spectral variation by $`|p(e)|\,|\widehat h|^2`$. This is finite and the coordinate ratios $p_j/p(e)$ are bounded. Approximate an even indicator of the selected patches in that norm by finite character sums and symmetrize under frequency reversal and conjugation to obtain real coefficients. The normalized transfer is a weighted mean of those ratios with positive weights by the sign of the work spectrum. Shrinking the selected patches approaches the chosen ray. Their hull is $K$. This argument gives convergence in principle, with no asserted universal sample count.

## 3 · Recover the form, with the remaining freedom shown

If the conclusion of [Signs](Signs.md) applies, $B$ is an ellipsoid. There are a centre $c$ and positive definite symmetric $G$ with

$$
 H(d)=c\cdot d+\sqrt{d^TGd}.
$$

Measure in the two signs of each axis and of each pairwise axis sum. Half differences give the centre readings and squared half sums give $d^TGd$. Polarization fixes each off-diagonal entry. In three spatial dimensions this uses twelve directed intervals, some redundant for the centre. The paired displacement form, up to positive scale, is

$$
 (t+c\cdot r)^2-r^T G r.
$$

The cone fixes no clock unit by itself. Unused directions can test the inferred quadratic relation. For example the squared half sums must obey the parallelogram identity. The [replay](bounds.py) propagates interval arithmetic through this reconstruction and checks an additional direction.

## 4 · A realizable family of pulse shapes in a synthetic example

Use a free massless scalar in three spatial dimensions. Relabel its frequencies by $(E,k)=(\rho,c\rho+A q)$, where $q=\rho u$, $|u|=1$ and $G=AA^T$. Take $|A^{-1}c|<1$. The measure is proportional to $`\rho\,d\rho\,d\Omega(u)`$. At fixed $\rho$ the weights are uniform. In the paired coordinates the response lies on the null boundary. For example in the untilted coordinates the angular integral of the plane wave is $4\pi\sin(\rho R)/(\rho R)$, where $R$ is spatial radius. Its antisymmetric time part gives a difference of delta distributions at time $\pm R$ after the sine transform, nonzero in every boundary direction. Thus scanning a ray at time one for the support gives the cells above. The synthetic calculation uses these true locations and perturbs reported centres or allows error intervals. A real instrument would need to locate them.

Begin with a compact smooth pulse radial in the untransformed spatial coordinates and with nonzero integral. Take its $`m`$th directional derivative with multiplier $i^m(E+n\cdot q)^m$ for a unit control vector $n$. The pulse is still real and compactly supported. The work angular weight is proportional to $(1+n\cdot u)^{2m}$. Integration of $z=n\cdot u$ on $[-1,1]$ gives mean $m/(m+1)$, hence

$$
 k_f=c+\frac{m}{m+1} A n .
$$

Try $n=A^T d/|A^T d|$ for a given direction $d$. The example uses this choice to benchmark the interval width. It is not needed for validity. A laboratory without the map can maximize the observed directional transfer over a growing collection of controls. Arbitrary rescaling of a given pulse cancels from its normalized reading, while weak excitation still has to be resolved. High derivatives can be prohibitively costly.

The replay uses a tilted nonspherical example. Its derivative family is a continuum model. It does not imply that any current experiment attains these derivative orders, signal purity or errors.
