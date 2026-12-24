[All studies](../../README.md) · [Original source](../../../../papers/records-2026-12-25/Inside-R122/Sky/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#holding)

# What do distance measurements tell us about future contact?

**Daniel John Murray · R122 · Conditional reanalysis of the DESI DR2 compressed distances**

[Data vector](../../../../papers/records-2026-12-25/Inside-R122/Sky/mean.txt) · [Covariance](../../../../papers/records-2026-12-25/Inside-R122/Sky/cov.txt) · [Ball arithmetic](../../../../papers/records-2026-12-25/Inside-R122/Sky/check.py) · [Replay](../../../../papers/records-2026-12-25/Inside-R122/Sky/check.txt) · [Certificate](Proof.md) · [Clock comparison](../Background/Matter.md)

We used all 13 archived entries and their covariance, including the correlation between distances along and across the line of sight. Within one flat expansion family, we can bound the future light distance over **every parameter choice** in the stated data region. We then exhibit a different positive-energy component that fits the same distance data and changes the answer to infinity.

## Two lengths, one question about the future

In units of the present comoving acoustic ruler $r_d$, put $s=1/a$, $a=1$ today, and $h(s)=c/(H(s)r_d)$. The observed past has $s\ge1$. The forecast uses $`0<s<1`$. Define

```math
 L=\int_0^1 h(s)\,ds,\qquad
 K=\left(3\int_0^1s^2 h(s)^3\,ds\right)^{1/3}.
```

$L$ is the remaining comoving distance light can travel on the covering space. For observers at fixed comoving separation there is enough future time for a light-speed round trip with immediate turnaround exactly when their path length is below $L/2$ one way. A material reader has to pay for any delay.

$K$ expresses the weak-clock phase integral in length units. With $c=1$, initial volume normalized to one, and $C$ as in the [three-level calculation](../Background/Matter.md), its integral $I$ satisfies $I=r_d^3 K^3/(27 C^3)$. Substitute $D=3CVH$, $V=a^3$ and $du=-3ds/s$. The predicted small-rest-step coefficient in that comparison is $CI$. A physical reference can cancel a common phase. [The reference problem](../Background/README.md) needs its own treatment. No clock interference is measured by the survey.

Assume
$$
 h(s)=100/\sqrt{A+B s^3+E s^4},\qquad A,B,E\ge0 .
$$
This is flat Friedmann expansion with a constant term, pressureless matter and a radiation term. The factor 100 only sets the coefficient scale. Allow the three terms to vary freely. A fixed acoustic length in megaparsecs, a primordial radiation abundance and a CMB likelihood are not supplied.

| Quantity in ruler units | Enclosure for the entire data region | Values reached by example fits |
|---|---:|---:|
| Remaining light distance $L$ | $`31.50<L<35.07`$ | 31.50766 and 35.05915 |
| Instant-turnaround radius $L/2$ | $`15.75<L/2<17.535`$ | 15.75383 and 17.52958 |
| Weak-clock length $K$ | $`30.49<K<33.40`$ | 30.50347 and 33.39154 |

For these coefficients a comoving neighbor 15 rulers away can in principle return an immediate light-speed reply. At 18 rulers even that ideal reply is out of reach. Both examples concern a signal first sent today. Neither is a statement about seeing light sent long ago. The three rows are linked consequences of one data vector.

## What the survey actually measures

Use $z$ for redshift. For a radial distance take $h(1+z)$. For transverse distance take $M(z)=\int_1^{1+z}h(s)ds$. For the single isotropic entry use $(z M(z)^2 h(1+z))^{1/3}$. These relations assume the flat geometry, standard redshift law and a common comoving feature. For the predicted vector $p$, archived vector $y$ and covariance $\Sigma$ use the region
$$
 Q=(p-y)^T\Sigma^{-1}(p-y)\le22.38.
$$
This is a slightly enlarged nominal joint 95% Gaussian ellipsoid in the 13 measured coordinates. It is a deterministic tolerance for this calculation. It is not a posterior probability for a lifetime, a fit with 13 residual degrees of freedom after parameter estimation or an uncertainty budget for an unknown future theory.

The interior example $(8.06,3.412,0.0001)$ here gives $Q\approx10.2723$. Two boundary witnesses are $(9.417,2.608,0.2457)$ and $(7.326,3.5815,0)$, with $Q\approx22.3523$ and $22.3497$. The large allowed radiation fraction in the first boundary example reflects how little external information is imposed. Extrapolating such a coefficient back to the formation of the ruler requires a new physical test.

## A different future inside the same data region

Replace the constant $A=8.06$ in the interior example with an evolving term
$$
 A_\epsilon(a)=A\frac{1+\epsilon}{1+\epsilon a^3},
 \qquad \epsilon=10^{-6}.
$$
It has the same present value. For $a\le1$ its fractional change from the constant is between zero and $\epsilon$. Every predicted archived distance changes by at most $\epsilon/2$ in fractional magnitude, by monotonicity and homogeneity of the distance formulas. Even allowing those errors to act separately on the entries, the [calculation](../../../../papers/records-2026-12-25/Inside-R122/Sky/check.txt) gives $Q<11$.

In the future this component becomes pressureless. Conservation gives

```math
 w_\epsilon=-1/(1+\epsilon a^3),\qquad -1<w_\epsilon<0 .
```

Both the null and dominant energy conditions hold. An effective minimally coupled canonical scalar can realize the homogeneous curve. Set $\dot\phi=\sqrt{(1+w_\epsilon)\rho_\epsilon}$ and $U=(1-w_\epsilon)\rho_\epsilon/2$ in proper time. The trajectory is strictly monotone at finite $a>0$, so $U(\phi)$ is single valued along it. Conservation supplies its scalar equation. This avoids assuming a stable adiabatic barotropic fluid with negative sound-speed squared.

As $s\to0$ this alternative gives $h(s)\propto s^{-3/2}$. Both $L$ and $K$ diverge. One can take any smaller positive $\epsilon$ to fit the constant model still more closely over its entire observed past. An apparent hard communication limit can depend on a change that the existing data cannot resolve.

The two predictions are sharply different within the models. The survey does not discriminate between them at this precision. It also does not test the particular pointer apparatus, the observer axioms or an origin of the acoustic ruler. This revisits the R92 dataset to ask a different question about extrapolation. The earlier rejection of a bare constant plus inverse-square expansion law stands.

## Provenance

The [DESI DR2 galaxy and combined analysis](https://arxiv.org/abs/2503.14738) and [Lyman-alpha analysis](https://arxiv.org/abs/2503.14739) describe the observational basis. We used the combined [mean vector](https://github.com/CobayaSampler/bao_data/blob/master/desi_bao_dr2/desi_gaussian_bao_ALL_GCcomb_mean.txt) and [covariance](https://github.com/CobayaSampler/bao_data/blob/master/desi_bao_dr2/desi_gaussian_bao_ALL_GCcomb_cov.txt) distributed by Cobaya. The local R92 archived bytes match the two Git blobs 8aff444fdb42c0946342aa0011ab287eda097c4c and fd8e5697ab61379b07b52efb781ea6713417a4d9. The script pins both SHA-256 digests. Survey reconstruction, feature extraction and covariance estimation are upstream inputs.
