[All studies](../../ORDER.md) · [Original source](../../collection/Selection/Gap.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Bound the missing comparison without choosing a shortest wavelength

[Guide](README.md) · [Three-shell test](Shell.md) · [Calculation](../../collection/Selection/gap.py) · [Output](../../collection/Selection/gap.txt)

The observer cannot see the same comoving point on two different time slices of one past light cone. We can nevertheless bracket the missing variance using finitely many angular correlations. This result uses a common spatial geometry and a jointly homogeneous and isotropic finite-variance scalar field. It does **not** need a guessed spatial spectrum, derivatives, Gaussianity or a Euclidean spatial metric.

## 1. A positive matrix of what remains unseen

Use the three shells and weights $w$ from [Shell §2](Shell.md), or any finite number of shell fields and real weights. Denote their covariance matrix at comoving separation $d$ by $C(d)$. At zero separation its diagonal can in principle be measured within individual shells. Its off-diagonal entries compare different epochs at one spatial point and are inaccessible. We want $V=w^tC(0)w$.

Choose an integer $p\ge1$ and a step $d>0$ such that every distance $d,2d,\dots,pd$ is accessible for **every** pair. Require a comoving geodesic on which $p$ such steps are minimizing. Let

$$
 a_j=2(-1)^{j+1}\binom{2p}{p-j}/\binom{2p}p,\qquad
 F=\sum_{j=1}^p a_j C(jd).
$$

**Claim.** The unobserved remainder $H=C(0)-F$ is positive semidefinite, even though $F$ need not be.

To prove this choose $p+1$ equally spaced points on that geodesic. For each epoch form the spatial difference $U_i=\sum_{r=0}^p(-1)^r\binom pr G_i(x_r)$. These variables exist in the comparison model. They need not be observed along one geodesic. Their covariance divided by $\binom{2p}p$ is $H$, since the coefficient at step $j$ in the product is $2(-1)^j\sum_r\binom pr\binom p{r+j}=2(-1)^j\binom{2p}{p-j}$ for $j>0$, with a single central term at zero. This proves the claim. The matrix is a Gram matrix of the differences. The argument applies unchanged to positive, zero and negative constant spatial curvature.

In particular the deficit $H_{ii}=C_{ii}(0)-F_{ii}$ for each shell is obtainable **without observing any pair of different epochs at the same point**. The triangle inequality on the differences gives

```math
 \boxed{\max\{0,\ w^tF w,\ \max_{1\le j\le p}|w^t C(jd)w|\}
 \le V \le w^tF w+\left(\sum_i|w_i|\sqrt{H_{ii}}\right)^2 .}
```

The absolute lower bound uses Cauchy–Schwarz between two positions of the weighted field. An additional lower term can replace $w^t Fw$ by that quantity plus $\max(0,2\max_i b_i-\sum_i b_i)^2$ where $b_i=|w_i|\sqrt{H_{ii}}$, by the reverse triangle inequality. The code uses the simpler displayed formula.

## 2. What finite precision changes

Suppose every measured covariance and each calibrated zero-separation variance has absolute error at most $\epsilon$ simultaneously. With $A_p=\sum|a_j|=4^p/\binom{2p}p-1$ and $W=\sum|w_i|$, take the measured quadratic form in $F$ with uncertainty $W^2 A_p\epsilon$. Each individual nonzero separation needs only $W^2\epsilon$. Use $\widehat H_{ii}+(1+A_p)\epsilon$ inside the upper square roots. Negative values beyond these margins contradict at least one assumption, including the error budget. The [code](../../collection/Selection/gap.py) tolerates only tiny floating-point discrepancies in these checks. For the growth weights $W=2$.

This budget is deterministic. It needs an actual bound on unobserved power if beam smoothing prevents a zero-separation variance estimate. A covariance made from a finite point catalogue must also address counting noise. Unknown noise variance per shell cannot silently be treated as signal or as zero. One can instead work with physically smoothed fields if the same spatial smoothing applies to all epochs before observing them.

For finite time windows take $\bar G_i=\int G(N)u_i(N)dN$ with known normalized weights. The same bound applies to their covariance **if the average is made at fixed separation**. Use the appropriate angle for each pair of contributing times and require a common set of accessible distances for the supports. Exact passive cancellation uses $\bar D_i=\int D(N)u_i(N)dN$. Simply averaging sky pixels in a redshift bin at one angle need not achieve this. Time uncertainty and leakage outside a bin must either enter the error budget or be treated in a forward model.

## 3. How many distances help?

On the three-sphere the radial frequency law of [Chapter 31](../Lightcone/Ray.md) gives the nonnegative deficit multiplier at a single radial frequency $q$,

$$
 1-\sum a_j\cos(jqd)
 =\frac{(2-2\cos(qd))^p}{\binom{2p}p}.
$$

This is just the squared modulus of $(1-e^{iqd})^p$ divided by the central binomial coefficient. For a spatial degree $n$, average it over $q=-n,-n+2,\ldots,n$. Slowly varying patterns pay a small remainder. Fine patterns can still hide substantial variance.

In the synthetic $n=16$ example of [Shell](Shell.md), the true matched-position variance is $1.74410\times10^{-8}$. With the central inputs treated as exact, the following are floating-point evaluations.

| Distances used | Lower bound | Upper bound |
|---:|---:|---:|
| 1 | $1.74395\times10^{-8}$ | $9.951\times10^{-4}$ |
| 2 | $1.74409\times10^{-8}$ | $1.119\times10^{-7}$ |
| 3 | $1.74409\times10^{-8}$ | $1.746\times10^{-8}$ |

At order three an error budget of $10^{-10}$ gives roughly $[1.70,1.97]\times10^{-8}$. At $10^{-8}$ the lower bound falls to zero. Moving just $10^{-7}$ of the input variance to degree 4096 increases the noiseless upper limit to about $1.51\times10^{-6}$. Precision and unresolved structure determine usefulness.

A single separation can be completely blind. Here $Z_{16}(d)>0$ while $Z_{4096}(d)<0$. For independent copies of the same changing history, mixing 13.8558% of the power at degree 16 with the rest at degree 4096 cancels the first matched covariance exactly at the unrounded fraction. The next separation reveals a discrepancy.

The [checks](../../collection/Selection/gap.txt) include exact rational finite differences and filter identities, 240 floating-point intervals and 600 additional trials with injected bounded errors. Floating-point bounds within $10^{-13}$ of the truth are treated as numerically unresolved at that precision. The analytic inequalities, not rounded examples, give the guarantee. This test concerns temporal growth of calibrated scalar fields. It does not directly regularize the higher angular derivatives of [Chapter 31's strain test](../Lightcone/Criterion.md).
