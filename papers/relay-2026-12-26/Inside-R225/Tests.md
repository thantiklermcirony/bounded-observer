# Four readings that can rule a model out

[Guide](README.md) · [Main theorem](Signs.md) · [Work interpretation](Work.md) · [Calculation](signs.py) · [Output](signs.txt)

The phase sign test can be applied to theoretical supports. To apply it to data one additionally needs evidence that the four chosen labels actually belong to the same response and its spectrum. Finite windows can introduce spurious frequency tails. A response difference caused by changing the source and an ordinary correlation in a stationary state are different quantities.

## 1 · The tetrahedral rival

Use the R224 alternative with positive frequencies $y_i>0$, $\prod_{i=1}^4 y_i=1$, measure $`\delta(\prod y_i-1)\,d^4y`$ in that orthant and its reflected negative for the response. In the first three log frequencies this is ordinary volume. In the corresponding displacement coordinates laboratory time is $\sum_i x_i$. Take

$$
 x=a(1,1,1,-3),\qquad z=a(-3,1,1,1),\qquad a=1/4,
$$

$$
 p=h^{-1/4}(1,1,1,h),\qquad q=h^{-1/4}(1,h,1,1),\qquad h>1 .
$$

Both frequencies are on the surface. Both equal-time displacements are in the response support, as checked below. Omitting the common positive factor $a h^{-1/4}(h-1)$ the table is

| Frequency | $x$ | $z$ |
| --- | ---: | ---: |
| $p$ | −3 | 1 |
| $q$ | 1 | 1 |

Its product is negative. Changing a row or column orientation cannot fix it. No knowledge of a physical rest frame is needed to spot the contradiction once the four phase increments have been reconstructed.

**The support check.** For three positive components and one negative, write $r=\prod|x_i|$. The imaginary part of the positive-frequency transform lies within $8\pi\sqrt r$ of

$$
 \frac{\pi}{2}(\log r+4\gamma)^2+\frac{\pi^3}{6},
$$

where $\gamma$ is Euler's constant. To recall the R224 calculation, damp by positive real parts of $z_i=\epsilon-ix_i$. Mellin inversion in the product of the four damping variables gives the vertical contour of $\Gamma(s)^4\exp(-s\sum_i\log z_i)$ divided by $2\pi i$ on $\Re s=1/2$. Indeed scaling the four positive frequencies by real damping factors gives four independent gamma integrals in the product Mellin transform. Continue to complex damping by holomorphy and take the limit, with $\sum_i\log z_i\to\log r-i\pi$. The integral converges normally near these mixed signs by Stirling decay. Moving the contour to $-1/2$ crosses the order-four pole at zero. Its imaginary residue is the displayed expression by the expansion of $\log\Gamma(1+s)$ to third order. The shifted integrand has gamma modulus to the fourth power $\pi^2/[(1/4+t^2)^2\cosh^2(\pi t)]$, and $`\int e^{-\pi t}\cosh^{-2}(\pi t)\,dt=1`$ on the real line. This gives the error. Thus the response, twice $i$ times the imaginary part, is nonzero on open neighbourhoods since $r=3/256<1/25$ and $\pi^3/6>8\pi/5$.

**Error margin.** Suppose each individual component of each vector has independent relative error at most $\delta<1$. In the three positive sums the positive terms have total $h+2$ and the negative magnitude is 3. In the negative sum the corresponding numbers are 3 and $3h$. Each product term changes by a factor in $[(1-\delta)^2,(1+\delta)^2]$. The tighter requirement is therefore

$$
 (h+2)(1-\delta)^2>3(1+\delta)^2 .
$$

At $h=4$ the sharp radius guaranteeing all signs in these independent boxes is $3-2\sqrt2$, about 17.16 percent. The extremal corners achieve equality. The numerical replay enumerates the corners. This margin concerns the sign arithmetic alone. It does not certify signal strength, chart calibration, support membership, or a simultaneous confidence level in experimental noise.

## 2 · A genuine two-pulse calculation

Use the same spectrum, and the work model in [Work](Work.md). Give a real pulse a multiplier whose modulus squared on the positive surface is proportional to $\exp(-\sum_i(\log y_i)^2/(2s^2))$, normalized to give total filtered mass one there. Use its reflected square root on the opposite orthant and zero elsewhere. These square roots extend smoothly by zero and are Schwartz by log-Gaussian decay at coordinate faces and at infinity. The effective positive log frequencies form a centered Gaussian of covariance $s^2(I-\mathbf1\mathbf1^T/4)$ on the zero-sum plane. By permutation symmetry $b(x)=0$.

At pulse separation $t e_4$ the work matrix has off-diagonal

```math
 c=3a\,\mathbb E[(y_1-y_4)\cos(t y_4)] .
```

Expanding cosine to second order and using Gaussian moments gives the rigorous bound

$$
 \left|c-\frac{3at^2}{2}\left(e^{27s^2/8}-e^{11s^2/8}\right)\right|
 \le\frac{3at^4}{24}\left(e^{75s^2/8}+e^{43s^2/8}\right).
$$

At $s=t=1/2$, $a=1/4$, this puts $c$ between 0.0579 and 0.1137. Direct quadrature gives 0.0740404. It uses the conditional mean $\mathbb E[y_1\mid\log y_4=z]=\exp(-z/3+s^2/3)$. The sum pulse and difference pulse give work coefficients $+2c$ and $-2c$. Neither orientation of $x$ is passive under these controls. Truncating the real-space pulse with enlarging smooth compact cutoffs preserves the two strict signs eventually by Schwartz convergence. The bound was calculated for the untruncated pulse. No finite hardware size or switching energy is inferred.

## 3 · Two kinds of matter

Suppose A and B each satisfy the theorem in the same translation space, with their own cones. Add the rectangle test using **only frequencies from A and only displacements from B**. Then B's displacement cone is contained in A's, up to time reversal.

Indeed if $x$ in B's response were spacelike for A, take a nonzero frequency orbit of A and a point $p_0$ on it annihilating $x$. In A's coordinates transform $x$ to a purely spatial axis. A massive sheet always has such a point and a massless sheet has one since at least two spatial directions are available. On either sheet nearby points $p,q$ have opposite strict signs on $x$. Some displacement $z$ of B has $p_0(z)\ne0$ by spanning. Choose $p,q$ close enough to keep that sign on $z$, violating the mixed test. Thus B's support lies in the two A cones. A single nonzero connected B orbit stays in one oriented A cone, and its closed convex conic hull gives the corresponding B future. This proves inclusion. The reverse test forces equality. So does a chain of such inclusions returning to the start, with signs chosen consistently along the chain. A proper cone cannot be contained in its negative.

For a concrete massless example in two spatial dimensions choose A with limiting speed one, B with limiting speed $v$. In dual coordinates take $p=(1,-1,0)$, $q=(1,1,0)$, $x=(1,v,0)$ and $z=(1,0,v)$. These are on the respective massless frequency and displacement boundaries for the free wave response. The product is $1-v^2$. Every $v>1$ fails. This is a model calculation using independently known support labels.

## 4 · What fails when an assumption is dropped?

* **Two total dimensions.** In a plane sum the line measures on the two axes and the line through $(1,1)$. The transform is a positive sum of the three perpendicular line measures. Every rectangle contains a zero or repeats a direction. A rectangle with four nonzero entries has nonnegative product since two distinct rows omit different columns. Yet the six nonzero pairings of the three representative vectors and their perpendiculars have negative product. No consistent orientation exists. In fact a Lorentz pair would require a consistent orientation by future folding.
* **Missing directions.** A distribution concentrated on the time axis has Fourier support extending through transverse momentum. For instance $F=\delta(\mathbf x)\sin(mt)$ obeys every rectangle test because the displacement rows are collinear, but its Fourier support contains affine planes for $n\ge3$. A spatially constant oscillation has the converse defect.
* **Unequal weights.** Differentiating a free scalar field in one spatial direction multiplies its two-point frequency measure by the square of that frequency component. The support and the signs can remain unchanged even though a rotated detector records different strength.
* **Finite records.** Small but nonzero amplitude can be invisible under a reporting threshold. Sharp support claims require a separate argument. [Resolution](Resolution.md) treats specified bounds on the tails. Its low-frequency conclusion concerns the shape of a cone in a scaling limit. The full original amplitudes need not share any symmetry.
