# What a finite observer must actually measure

[Guide](README.md) · [The shape theorem](Shape.md) · [Move the detector](index.html)

## A finite set of directions

Use the same common covariance $\Sigma$ for every direction. Work in the coordinates $Y=(s\Sigma)^{-1/2}(X-m)$, in which the comparison ellipsoid is the unit ball. Write $H$ for the support function of the transformed convex body. Suppose the directional tests bound $L\le H\le U$ at a set of unit vectors within chord distance $\delta<\sqrt2$ of every unit vector. In these coordinates

```math
 R=\max|Y|\le R_*=\frac{U}{1-\delta^2/2},\qquad
 H(n)\ge L-\delta R_* \quad\text{for every unit }n .
```

The maximum here is over the compact support. Choose a point of maximum radius and a tested direction nearest its radial direction. Their normalized inner product is at least $1-\delta^2/2$. This gives the first inequality. The support function is $R$-Lipschitz on the sphere, giving the second. A negative lower estimate conveys no inner radius. Uncertainty in the covariance must be propagated to the net. An angular net in uncalibrated coordinates can become sparse after a shear.

**What the finite set can hide.** Take the uniform distribution on the vertices of a regular even polygon with $m\ge4$ sides on the unit circle. Its mean is zero and covariance is half the identity. In every direction through a vertex, $A=B=0$. In each intervening side-normal direction, $A=0$ but

$$
 B=\tan^2(\pi/m),\qquad H=\cos(\pi/m).
$$

Indeed the projection half-width drops from one to $\cos(\pi/m)$ while its variance stays $1/2$. The two limiting moments measured only through the vertices miss the corners entirely. An eight-sided example hides a 7.61% support deficit. This example does not make the whole sine response vanish. [Nineteen polygon sizes](geometry.txt) were checked.

**Minimum number of rays.** If the full body in these coordinates contains a ball of radius $l>0$ and fits within radius $u$, a finite set of $N$ nonzero rays generating it must cover the unit sphere by caps of half-angle $\arccos(l/u)$. For each direction a supporting ray has projection at least $l$. Divide the circumference or area of the sphere by one cap to obtain

$$
 N\ge\frac{\pi}{\arccos(l/u)}\quad(s=2),\qquad
 N\ge\frac{2}{1-l/u}\quad(s=3).
$$

For equality of the radii a finite set is impossible. With both corrected moment bounds at 0.01 in all directions, the respective bounds require at least 13 and 51 rays. A separate three-dimensional check applies if every atom lies on a supporting face and the edge reading is bounded by $C$ for every direction at the same $\epsilon$. At an atom's supporting direction the contribution to $q(1)$ is its probability divided by $\pi\epsilon$. Consequently every probability is at most $\pi\epsilon(1+C)$, so $N\ge1/(\pi\epsilon(1+C))$. Interior atoms require separate treatment.

## Building the readings from finite samples

Here are conservative error allowances for the damped integral. They specify sufficient sampling under the model. They do not claim optimal performance or realize an autonomous measuring device.

1. **Frequency range.** With $k=s-2$ equal to zero or one, restricting the radial integral to $[\alpha,H]$ omits at most $\alpha^{k+1}/(k+1)$ at the low end. At the high end the omitted absolute integral is bounded by $e^{-\epsilon H}/\epsilon$ for $k=0$ and $e^{-\epsilon H}(H/\epsilon+1/\epsilon^2)$ for $k=1$.
2. **Radial sampling.** For $-1\le t,u\le1$ the derivative in $\rho$ of $\rho^k e^{-\epsilon\rho}\sin(\rho(t-u))$ is bounded in magnitude by $M=2+\epsilon$ if $k=0$, or $M=1+(2+\epsilon)H$ if $k=1$. Midpoints of bins of maximum width $\Delta$ add at most $(H-\alpha)M\Delta/4$ by integrating the distance to each midpoint.
3. **Angular sampling.** If an approximation couples the true and sampled angular laws with mean absolute error $\eta$ in $u$, the difference for the continuous integral is bounded by $\eta(k+1)!/\epsilon^{k+2}$. This follows from the sine difference bound integrated against the next radial power. Use the same calibrated endpoints. Unknown omitted directions cannot be certified by reusing the observed extrema.
4. **Time sampling.** The same constant $(k+1)!/\epsilon^{k+2}$ bounds the derivative in $t$. With bins of maximum width $\Delta_t$, use the exact integral of each test weight on each bin times the response at its midpoint. Charge at most $\Delta_t(k+1)!/(2\epsilon^{k+2})$ in uniform response error. The bound remains valid at the square-root ends of the weights.
5. **Combine.** Add the above errors and a calibrated instrument error. For each signed reading multiply the uniform response error by the integral of the absolute weight, including its normalization. This integral is at most one for all five weights here. For the edge reading add its error before using it in the square root. Finally add the regulator corrections of [the theorem](Shape.md) to the absolute measured values. The largest resulting first and second bounds across directions are $a,b$. If the denominator test fails, report the estimate as inconclusive.

The construction can become expensive as $\epsilon$ shrinks. Reducing the frequency range or leaving an unmeasured strip along the edges changes the error budget. A gap that prevents access to the long waves can keep the error large. A detector observing arbitrary finite data with no spectral controls faces the replica obstruction from R245.

## What could be checked independently

Calibrate the angular support and covariance from a specified positive spectrum. Predict support bounds from the filtered response along a fixed set of directions. Compare with independently determined extrema in additional directions, applying the net penalty. A violation beyond the combined errors contradicts the supplied model or calibration. Agreement alone cannot establish universal propagation, the dimension of space or a physical origin for the assumed radial power.
