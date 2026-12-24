[All studies](../../README.md) · [Original source](../../../../papers/observation-2026-12-24/Inside-R107/Reader/Envelope.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#observation)

# Which finite records can ordinary Einstein gravity reproduce?

[R107](../README.md) · [Two flags](Matter.md) · [Galaxy-age comparison](../Ages/README.md) · [Checks](../../../../papers/observation-2026-12-24/Inside-R107/Reader/envelope.py) · [Output](../../../../papers/observation-2026-12-24/Inside-R107/Reader/envelope.txt)

The second flag generalizes to every finite sequence of proper-time readings. There is an exact answer, including an explicit error threshold, for one physically defined competitor. This is a statement about the closure of a set of possible observations, not a claim about the uniqueness of gravity.

## 1. State the comparison class

Use flat homogeneous Einstein dynamics $9H^2/4=\rho$, $\dot H=-2(\rho+P)/3$, with a conserved positive comoving electric **test** flux, constant sensor gain and a proper clock. Assume the null energy condition $\rho+P\ge0$. Readings are the proper means $m_i$ at ordered distinct $\tau_i$. Take logs in any fixed units $y_i=\log m_i$. A common unknown gain adds a constant and disappears from all the tests.

For a finite sequence define the largest upward excursion above a chord

```math
D(y)=\max\left(0,\ \max_{i<j<k}
\left[y_j-\frac{\tau_k-\tau_j}{\tau_k-\tau_i}y_i
-\frac{\tau_j-\tau_i}{\tau_k-\tau_i}y_k\right]\right).
```

For fewer than three readings set $D=0$.

**Theorem.** The infimum over this class of the largest absolute log error in the readings is exactly $D(y)/2$. The answer is unchanged if the comparison matter is restricted to a single canonical scalar with a freely chosen smooth potential, which may be negative. Equivalently the closure of possible log records is exactly the discrete convex cone. With an error allowance strictly below the infimum the class is excluded. With any larger allowance a smooth scalar realization exists. The distinction at equality matters.

## 2. Why it is necessary

Since $m=b/R^2$, $y''=-2\dot H\ge0$. Thus every true log record lies below its chords. Moving every value by at most $\epsilon$ can reduce a chord violation by at most $2\epsilon$. Necessity follows. At three equally spaced points,

```math
D/2=\tfrac14\left[\log\frac{m_1^2}{m_0m_2}\right]_+ .
```

For example, the centred B template with $v=2$ gives $D/2=\log(5)/6$. Any compatible record needs a worst multiplicative factor of at least $5^{1/6}$, about 1.308. This is a threshold on the readings, not a significance level.

## 3. Why it is sufficient in closure

Let $c$ be the lower convex envelope of the finite data. At each $\tau_j$ it is the minimum height of a convex combination of the sample points having abscissa $\tau_j$. A minimizer needs at most two points. If three distinct weights are positive one can vary them along a nonzero direction preserving total weight and abscissa until one vanishes, choosing a direction of nonincreasing height. Thus $0\le y_j-c(\tau_j)\le D$ and the largest difference is $D$. The function $c+D/2$ has worst error $D/2$. Its slopes are nondecreasing.

Extend the two end segments linearly past the sample interval. Convolve with a smooth positive unit-mass compact mollifier of arbitrarily small radius. Convexity survives and the uniform error tends to zero by the finite maximum slope. Add an arbitrarily small positive quadratic to make the second derivative strictly positive. Denote the resulting smooth log history by $z$. For a single point use a constant as the starting function.

Now **construct the matter** on the interval.
$$
R=e^{-z/2},\quad H=-z'/2,\quad
\dot\phi=\sqrt{-3\dot H/2},\qquad
U(\phi(\tau))=\frac94H^2+\frac34\dot H .
$$
We absorbed the common field normalization in the length unit. Since $\dot H<0$, $\phi$ is invertible and the potential is smooth. With kinetic density $K=\dot\phi^2/2$ one has $K+U=9H^2/4$ and $2K=-3\dot H/2$. The conservation equation follows by differentiation, and division by $\dot\phi$ yields the scalar equation even across $H=0$. These smooth sources realize the prescribed values to arbitrary additional accuracy. They are constructed to fit the record. This does not predict a scalar potential in nature.

For strictly increasing successive slopes the values can even be attained exactly. Consider piecewise linear interpolation with variable node heights, extended as above, mollified at width $\delta$. Evaluation back at the nodes is a finite linear map tending to the identity. It is invertible at sufficiently small width. Subtract a small positive quadratic at the target nodes, solve for the heights, smooth the interpolation and add the quadratic back. By continuity the input slopes stay strictly increasing. This gives the same reconstruction with exact node values.

Boundary data require care. On five equally spaced points the convex values $0,0,0,1,2$ force linearity on the first three and last three points separately because each middle point attains its chord. The two forced slopes disagree at the shared point. No differentiable convex interpolation exists despite zero infimum. Experimental tolerances make the distinction operationally relevant near equality.

## 4. What would change the result?

* Expansion only requires nonincreasing log readings as an extra condition. Spatial curvature changes the relation between $\dot H$ and the energy condition.
* The apparatus can itself source gravity. The necessary inequality applies to the total homogeneous pressure and density. For sufficiency here the electric field is a test field. A fixed, non-negligible flux density or a specified minimum energy for the detector is a stronger constraint on matter. For a finite positive slack the homogeneous test flux can be made sufficiently small and subtracted from the reconstructed density and pressure before reconstructing the scalar, provided the signal normalization can be correspondingly adjusted.
* A known scalar potential, a constrained matter spectrum, a particular equation of state, or an uncalibrated lapse gives a different inverse problem. [Calibration](../Calibration/README.md) shows an exact ambiguity when clock rate and gain both vary.

The useful result is two-sided. A large violation excludes a whole stated class. A record close to the cone has an explicit ordinary gravitational explanation to that accuracy, even if a different model also explains it.
