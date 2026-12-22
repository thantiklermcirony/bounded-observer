[All studies](../../ORDER.md) · [Original source](../../collection/Forest/Domain.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# One observable region, different global spectra

**Bounded Observer · Research paper 37 · Daniel John Murray's programme · 22 December 2026**  
[Guide](README.md) · [Nine-value construction](Bands.md) · [Numerical check](../../collection/Forest/domain.txt) · [Formal scope](../../collection/Forest/Domain.lean) · [Review and reproduction](Checks.md)

## Claim

In the round-space model of [chapter 35](../Departure/Evolution.md), there exist **two strictly positive global scalar spectra on every allowed degree** that differ by nearly a factor of two at a specified degree but give the **same joint probability law** for every record obtained through a common causal evolution inside one observer's accessible region. The statement covers joint records, adaptive experiments, repeated observations and instruments inside the region. Its force comes from equality of entire restricted input laws, before instrument noise or finite sampling.

The result concerns one observer and everyone able to deliver records to that observer. It does not cover comparing joint records across arbitrary causally disconnected locations. It is a conditional existence result about Gaussian initial laws. It neither infers a topology from data nor certifies that the proposed matter dynamics is realized. A [second construction](Bands.md) addresses finite spectral widths.

## 1. Assumptions and the actual size of the region

Use the fixed coefficients of [Evolution](../Departure/Evolution.md) and the continuum three-sphere with curvature $w=10^{-7}$ in inverse ruler lengths squared. One ruler is 147.76460497 Mpc. Take $Y=10^6$ for the initial slice. Write $y=1+z$. Assume the same expanding background for both laws and propagation at or within its light cone. Assume any record considered is a measurable function of the initial data in its domain of dependence, with the same function under both laws. Extra random inputs may be included if their joint restricted laws also agree. Assume observer selection and records do not access global degrees by oracle.

The comoving radial distance from this initial slice to epoch $y$ is
$$
 D(y)=\int_y^Y\frac{dv}{\sqrt{A+C v^3+R v^4}}.
$$
For observations available today $D(1)=96.23147$. If the positive $A$ term and this expansion continue indefinitely then $D(0)=129.87011$. By the triangle inequality the angular separation of any two points in the initial causal ball is at most $2\sqrt w D$. The numerical values are 0.060862 and 0.082137 radians. No quadrature is needed for the bound. Split the integral at one to obtain
$$
 2\sqrt w D(0)\ \le\ 2\sqrt w(1/\sqrt A + 2/\sqrt C)
 <0.091 <\pi/5 .
$$
The past balls of successive records on one causal worldline are nested. The same separation bound applies to their union. The present claim only requires the past expansion, while the all-future extension requires the future assumption. The construction works for any initial region of diameter strictly less than $\pi/5$ in angular units.

## 2. Put the randomness in a variable with local constraints

For degree $n\ge2$ put $j=n+1$, $b_j^2=w(j^2-1)$ and $J=3CY+4RY^2$. The normalized isotropic kernel is
$$
 Z_j(\theta)=\frac{\sin(j\theta)}{j\sin\theta}
$$
with its continuous endpoint values. It is the normalized harmonic addition kernel from [Projection](../Departure/Projection.md). Taking independent real centered Gaussian coefficients of equal variance within each harmonic shell realizes every summable positive mixture of these kernels. This is the standard spherical covariance expansion, see [Gneiting on Schoenberg's characterization](https://arxiv.org/abs/1111.7077). We omit the constant and degree-one shells in both laws.

Let $P$ be the seed spatial potential. The early model's total potential variance per shell and covariance are

```math
 A_j=\frac{A_s}{j}\left(\frac{b_j}{0.05\,d}\right)^{n_s-1}
 \left(\frac{3J}{2b_j^2+3J}\right)^2,\qquad
 C_P(\theta)=\sum_{j\ge3}A_j Z_j(\theta),
```

where $d$ is the ruler in Mpc, $n_s=0.9649$, $A_s=e^{3.044}10^{-10}$. These expressions extend the [benchmark convention](../Departure/Sky.md) to all degrees. $A_j$ falls as $j^{-5.0351}$, so both $\sum A_j$ and $\sum b_j^4 A_j$ converge. The Laplacian exists in mean square. This requires no claim of classical paths for all derivatives.

The seed in [evolve.py](../../collection/Departure/evolve.py) is $P_j=-3J\zeta_j/(2b_j^2+3J)$. Its other nonzero perturbations follow **locally** from the potential,
$$
 g_0=\nu_0=\frac{2}{3J}\Delta P,\qquad
 \delta_c=\delta_b=\frac{2}{J}\Delta P,\qquad
 \zeta=\frac{2}{3J}\Delta P-P .
$$
Here $\Delta$ has eigenvalue $-b_j^2$. Velocities, polarization, higher moments and marker perturbations start at zero. The momentum and energy constraints hold mode by mode. Choosing the potential first avoids assuming that an inverse Laplacian of a locally known density can be reconstructed locally. Multiplicative changes in $A_j$ also multiply the input curvature power and each nonzero linear output power at that degree by the same factor.

## 3. Move the change outside the region

On the circle with normalized convolution let $W_0$ be the sixteenfold convolution of a box of radius $\pi/20$ and mean one. Thus its Fourier coefficients are
$$
 h_l=\left(\frac{\sin(\pi l/20)}{\pi l/20}\right)^{16},\qquad h_0=1 .
$$
It is supported within $4\pi/5$ of zero. Translate it to the antipode. For an integer $K\ge3$ form
$$
 H_K(\theta)=\sin(K\theta)W_0(\theta-\pi).
$$
It vanishes on $|\theta|<\pi/5$. Its sine coefficient at positive integer $j$ is $(-1)^{j-K}(h_{j-K}-h_{j+K})$ by the exponential expansion. Apply the differential operator
$$
 (-\partial_\theta^2-1)(-\partial_\theta^2-4).
$$
It preserves the zero interval and removes exactly the two excluded low frequencies. Put $p(j)=(j^2-1)(j^2-4)$ and
$$
 B_{jK}=\frac{j p(j)}{K p(K)}(-1)^{j-K}(h_{j-K}-h_{j+K}).
$$
Then $\sum_{j\ge3} B_{jK} Z_j(\theta)$ equals the differentiated $H_K$ divided by $K p(K)\sin\theta$. This is exactly zero on the open gap, with zero limit at the origin. For fixed $K$, $B_{jK}=O(j^{-11})$. All sums needed for the potential and its two Laplacians converge absolutely because $|Z_j|\le1$. Equivalently one may differentiate the covariance in distributions in the open gap and then use continuity. Every finite linear combination of these changes is invisible there.

## 4. Large changes with positive power

Use the three even integers $K=(56920,75900,101200)$ and $e=(0.108,0.498,0.228)$. Put

```math
 A'_j=A_j-\sum_K e_K A_K B_{jK}.
```

The centres are multiples of 20. The sinc zeros give the identity matrix at these three indices. The changed-to-original ratios are **0.892, 0.502, 0.772**, exactly. The wavenumbers are approximately 0.12181323, 0.16243191 and 0.21657588 inverse Mpc. Their three-point ratio is multiplied by 0.60494047. These nearby shells have slightly different centres from the continuous forecast and are only approximately geometrically spaced.

To check all other degrees, write $u=|j-K|$. For $j\le K$ the positive factors in $j p(j) A_K/(K p(K) A_j)$ are at most one. For $j>K$ put $t=(j-2)/(K-2)$. Each of the five linear factors in $j p(j)$ has ratio at most $t$. In $A_K/A_j$ the extra factor $j/K$ is at most $t$, $b_j/b_K\le t$, and the squared rational factor is at most $t^4$. Thus the combined bound is $t^{10.0351}\le t^{11}$. As both sinc powers are nonnegative, their difference in absolute value is at most the larger. Consequently
$$
 \frac{A_K|B_{jK}|}{A_j}\le
 \left(1+\frac{u}{K-2}\right)^{11}
 \min\left(1,\left(\frac{20}{\pi u}\right)^{16}\right)
$$
with the natural convention at zero. Up to $u=20$ use the first factor alone. Above 20 the product with $u^{-16}$ decreases. Hence the bound is below 1.004 uniformly. This yields $`A'_j>0.1627 A_j`$ for every $j\ge3$. The [five formal statements](../../collection/Forest/Domain.lean) include a weaker 0.15 margin given a 1.01 bound.

## 5. From covariance to a limit on all records

The covariance difference and all required local derivative differences vanish on an open neighborhood of the accessible pairs. For every finite set of positions, the zero means and joint covariance matrices of the seed state agree. For Gaussian fields that determines all finite-dimensional laws and hence the law on the cylinder sigma algebra. The same reasoning works for locally smeared linear observables. We assume a record defined on these restricted data, or a measurable version determined by them. For a common measurable map $H=h\circ r$ through restriction $r$, the two pushforward measures agree. If a procedure uses fresh randomness, include an equally distributed independent random seed. In particular **no classifier of the two laws based on such a record can beat one half success under equal priors**. Its probability of saying “first” is the same under each law.

This is equality of probability laws. It does not say independently sampled skies look identical, or that all universe models explain the observations. Conditioning on a common local observation also cannot change the likelihood ratio between this pair. A prior on preparation can still prefer one.

## 6. What breaks the statement

* A finite spectral cutoff makes the covariance a polynomial in $\cos\theta$. Agreement on an open interval then forces equality everywhere. [Bands](Bands.md) quantifies just how close a finite approximation gets. Analytic continuation can also restore uniqueness in appropriately restricted infinite classes. Compare the idealized Sachs–Wolfe inversion of [Berera and Martin](https://arxiv.org/abs/astro-ph/9909234).
* The initially cold, Gaussian **linear** prescription and causal domain assumption are essential to this application. We have not proved nonlinear relativistic well-posedness for these random data or causal locality of a truncated numerical hierarchy, spatial Fourier filter, or external survey estimator.
* A compactly supported covariance change demands coordinated fine spectral structure. No preparation by the short-range processes proposed earlier is assumed. A physical smoothness law, a different topology or nonlocal initial constraints on additional fields can remove the example.
* The invisible change is in global initial statistics at fixed dynamics. Nothing here makes two different dynamical laws equivalent by default. Neither the expansion law nor the existence of life or conscious observers follows from this argument.

The practical conclusion is precise. A global power at one spectral degree is not automatically an observable for a physically embedded observer. What a record can select depends on which initial laws and which propagation rules have independent support.
