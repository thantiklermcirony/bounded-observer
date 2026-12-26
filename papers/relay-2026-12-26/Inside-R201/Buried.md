# A visible threshold inside a continuous signal

**Daniel John Murray · The Bounded Observer · R201 · 26 December 2026**

[Guide](README.md) · [Constituent theorem](Threshold.md) · [Lean](Buried.lean) · [Dependencies](Buried-log.txt) · [Exact weights and examples](buried.py) · [Transcript](buried.txt)

An instrument can detect light both below and above the energy where a charged pair first becomes possible. We can sometimes dispense with an empty interval below the pair onset. The replacement requirement is a feature of the **total** spectrum that cannot be absorbed into the background.

## 1 · A precise input from field theory

Write $P=(E,k)$ for total energy and momentum, with $s=E^2-|k|^2$. Work on a future timelike patch. Consider a Hermitian local field with translations, a vacuum, positive Hilbert space, temperedness and spectrum in the closed future cone. Take as input the polynomial representation for its vacuum two-point spectral measure given by [Gaier and Yngvason, §2, equations 1–3](https://arxiv.org/pdf/math-ph/9910032#page=3). They attribute it to the Jost–Lehmann–Dyson representation. The subsequent generalized free-field construction in that paper is unnecessary here. Explicitly assume

```math
 d\mu(P)=d^4P\int M(P,\sigma)\,\mathbf 1_{E>0}\delta(P^2-\sigma)\,d\rho(\sigma)
```

where $P^2$ denotes the signal-cone square, $\rho$ is a positive measure and $M$ on each contributing shell is an even polynomial in $P$, nonnegative on the future sheet. No uniform degree is needed until §4. No boost covariance of the probe is assumed. A cut on final states, a cross section with fixed beams, a finite-band detector response or a charged preparation need not itself satisfy this representation.

For almost every $s>0$, the density of the absolutely continuous part relative to $d^4P$ has the representative

```math
 W_s(k)=\rho'_{\rm ac}(s) M((\sqrt{s+|k|^2},k),s).
```

Indeed $`d^4P=ds\,d^3k/(2E)`$, with the identical factor appearing in the on-shell integral. A singular part of $\rho$ remains on a set of zero four-dimensional volume in this chart. The important restriction is **real analyticity in $k$ at fixed $s$**. The dependence on $s$ can be extremely rough. This statement concerns a representative on almost every slice. Multiply densities per $`ds\,d^3k`$ by $2E$ before using the polynomial test below.

## 2 · The threshold test

Let $B(k)>0$ be the candidate onset in energy. On a connected open patch $U$ assume $g(k)=B(k)^2-|k|^2$ is continuous with values inside an open interval $I$ of positive $s$. On $I\times U$ suppose the total density has an analytic-in-$`k`$ background $a_s(k)$ with these properties.

* Below onset, $`s<g(k)`$, the total agrees with this background.
* Above onset, $s>g(k)$, it differs throughout the open side, for instance by a positive power-law contribution.

It suffices to have agreement and disagreement almost everywhere on the two strict sides. Fubini gives these statements for almost every slice. Agreement of continuous representatives extends to every point on the lower open side. On the upper side a nonzero contribution on a set of positive volume already suffices for the contradiction on that slice.

**Proof.** If $`g(p)<g(q)`$, choose a good $s$ strictly between them. Both strict sides have nonempty interior on this one slice. The two analytic functions $W_s$ and $a_s$ agree on a nonempty open subset of $U$, so they agree throughout $U$. This contradicts the upper-side contribution. Thus $g$ is constant and positive. Writing this constant as $M_0^2$ gives

$$
 B(k)=\sqrt{M_0^2+|k|^2}.
$$

[Buried.massSquared](Buried.lean) verifies the argument with pointwise agreement and disagreement on the two strict sides. Its dense set consists of the good slices plus all real numbers outside $I$. The spectral representation and the measure reductions are on paper. The result needs no gap in the support and no one-particle pole.

When $B$ is the minimum summed energy of separated constituents, [the positive-average theorem](Threshold.md) now applies. Within the R200 family it sets **every participating exponent** to zero. This is a second way to justify the ordinary joint threshold used there.

## 3 · A smooth background and a genuine kink suffice

Analyticity of the other channels is a strong assumption. Suppose instead that $g$ is continuously differentiable, and on a neighborhood of each crossing the background is $C^m$ in $k$ for some integer $m\ge1$. On the positive side assume a leading term

$$
 W_s(k)-a_s(k)=A_s(k)(s-g(k))^\alpha+o((s-g(k))^\alpha),\qquad 0<\alpha\le m,
$$

with continuous nonzero boundary coefficient. On the negative side the difference is zero. Require this behavior on good slices as an actual local expansion in $k$ of the representative above. The conditions on the background and the coefficient are extra physical inputs.

If $g$ is nonconstant on a connected open patch, it has a nonzero directional derivative somewhere. Restrict to a short line segment where this derivative stays strictly positive, interchanging direction if needed. The values of $g$ on the interior cover an open interval, so choose a good slice with a crossing there. Along the segment $W_s-a_s$ is $C^m$ and vanishes on one side. Its derivatives through order $m$ vanish at the crossing. Taylor's theorem makes it $o(|t|^m)$ in the signed line displacement $t$. The transverse crossing and nonzero coefficient instead give a nonzero multiple of $|t|^\alpha$ to leading order on the other side. Contradiction. Thus $g$ is constant. This variant is on paper.

A square-root onset is a particularly simple case with $m=1$. For a stationary ordinary threshold there is no transverse crossing on a fixed-$`s`$ slice. The signal can have a perfectly sharp kink in $s$ there.

## 4 · A four-reading test of one moving onset

The following finite test adds a degree bound. Assume the **total** polynomial on each contributing slice has degree at most two. On an axis put $E=\sqrt{s}\cosh r$, $k=\sqrt{s}\sinh r$ and $u=e^{2r}$. Evenness restricts $W_s$ to the span of $u^{-1},1,u$. Choose four settings

$$
 u=(1/10,\ 2/5,\ 4/5,\ 5/4).
$$

Write $W_j$ for the density at setting $j$. Interpolating $uW_s$ as a quadratic gives the exact residual

$$
 R=W_4-\frac{51}{350}W_1+\frac{69}{50}W_2-\frac{391}{175}W_3=0.
$$

This holds also for averages over an identical normalized mass-squared bin at all four settings, since the weights are independent of $s$. Here and below use the canonical continuous representatives in momentum, or limiting angular bins. A real instrument needs errors from differing acceptances, backgrounds, kinematic calibration and binning included.

**Challenge.** Take the interior exponent $b=1/3$ along the preferred axis at zero offsets, normalized so that $x=E-k$ and $y=E+k$ obey $y=x^{-1/2}$ on the threshold. This follows from [the two light-cone coordinates](Return.md) at total scale $c=2^{-2/3}$. It also describes a pair with identical exponent and axis and that sum of scales. Since $xy=s$ and $x=\sqrt{s/u}$, being above this candidate threshold is equivalent to $s^3u>1$. Consider the dimensionless proposed total signal

$$
 2+s+0.2 k^2+\sqrt{\max(0,s^3u-1)}.
$$

For every $0.98\le s\le1.02$ the first three readings contain no contribution from the square root and the fourth receives more than $0.42$. Thus $R>0.42$ on that entire bin. The sum of absolute weights including the last one is $119/25$. In at least one of four readings this proposed signal must differ by more than $3/34$ from **any** allowed degree-two density. The same bound holds for a common bin average supported in that interval. The bound concerns this specified signal strength and these units. It is no universal lower bound on a deformation. [The calculation](buried.py) checks the inequalities with rationals and replays 501 slices.

## 5 · Two ways to be fooled

A higher degree such as a term $k^4$ can violate this four-point identity even with a smooth, perfectly allowed polynomial. The analytic argument in §§2–3 survives. Conversely, on the compact test range a positive smooth total $W_0$ can be written as two nonnegative contributions $f$ and $W_0-f$ where $f$ is the proposed square root. The pair signal by itself can then have the moving onset while the full signal is smooth. This is a decomposition of a measured density. It makes no claim that the two pieces separately come from local fields. It demonstrates why positivity alone cannot guarantee visibility.

The remaining physical test is to show that the actual total local spectrum has the required noncancelling feature at the separated-particle onset. Couplings to lighter channels can change their rates precisely where a new channel opens. Selecting the charged events alone may lose the representation used in §1. No such identification in an interacting charged theory or experiment has been made here.
