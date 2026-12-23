# Does a local reading force the hyperbolic law?

**R66 · From field speeds to a composition law and back**  
[Guide](../README.md) · [Local Einstein construction](../Constraint/README.md) · [Finite tests](check.py) · [Results](results.txt) · [Nine samples](Nine.md) · [Lean proof](Return.lean)

Start one step earlier than choosing the sign of curvature. Suppose two fields have positive kinetic metric
$$
 d\sigma^2+f(\sigma)^2d\chi_1^2
$$
in a region, with $f>0$ unknown. Give the observer also a free angle $\chi_3$ with constant normalization. The coordinate $\sigma$ measures field distance in the chosen normalization. Neither hyperbolic geometry nor a global picture of the surface is assumed. A shift symmetry in $\chi_1$ **is** assumed. This is the warped surface class, not arbitrary two-field dynamics.

We will use the homogeneous core of the [smooth experiment](../Constraint/README.md). The following argument holds on any interval there after the drive stops with both angular momenta nonzero and constant, and $\nabla\sigma$ timelike. The Einstein example supplies this situation for the three original laws, and the kinematic inference applies whenever the stated conditions hold. We make no existence claim for an arbitrary rough constitutive function in the field equations.

## 1. Three readings cancel more than one calibration

Form the local scalar

```math
 M(s)=\left|\frac{g_3\,\nabla_\mu\sigma\nabla^\mu\chi_3}
                       {g_1\,\nabla_\mu\sigma\nabla^\mu\chi_1}\right|^{1/2},
 \qquad s=\sigma .
```

The nonzero gains $g_i$ are constant during a trial. In the homogeneous core the normal speeds are $P_3/V$ and $P_1/(V f^2)$. Hence $M=A f$ where $A>0$ is constant. It contains the unknown gain ratio, any constant normalization of the free kinetic term and even unequal nonzero delivered angular momenta. The result needs no estimate of the clock rate, expansion, lapse, shift or the pressure of the reader. Contraction with the clock gradient matters. A raw speed in the moving material frame can include a term from the spatial winding.

The interaction of the local construction can use different nonzero small strengths on the two angular ports, each paired with its own compensating label term. The identity $P_{Y^i}=-\epsilon P_i$ still cancels the flux. In the smooth plateau the normalized comparison no longer needs those two impulses to be equal. Both currents must subsequently be conserved. Small fixed changes of the driving strengths preserve the monotone clock by the same smooth dependence argument. A free field with unknown varying kinetic coefficient would spoil this interpretation.

For a spacing $h$ in clock-field distance form
$$
 D_h(s)=\frac{M(s+h)+M(s-h)}{2M(s)} .
$$
This is dimensionless. Each triple may use its own common multiplier. If only the **units and zero** of $s$ are unknown, equal spacing and curvature sign still make sense. An unknown nonlinear change of clock need not preserve them.

For a $C^2$ profile, the Christoffel symbols $\Gamma^\sigma_{\chi\chi}=-ff'$ and $\Gamma^\chi_{\sigma\chi}=f'/f$ give Gaussian curvature $K=-f''/f$. Double integration gives

```math
 D_h(s)-1=-\frac{1}{2f(s)}\int_{-h}^h(h-|t|)K(s+t) f(s+t)\,dt . \tag{1}
```

One exact result above one excludes everywhere nonnegative curvature on that segment. It does not prove constant negative curvature there. In the three normalized rows $D_h$ is respectively $\cosh h,1,\cos h$. For arbitrary constant curvature $-\lambda^2$ it is $\cosh(\lambda h)$ even on a patch where $f$ is not even. This follows from the two independent solutions of $f''=\lambda^2 f$. In particular, a flat patch in polar coordinates with nonconstant affine $f$ still gives one.

For the specified smooth activation, use e.g. $s/\epsilon$ from $11/64$ to $15/64$ after the pulse ends at $10/64$. In the zero-drive, zero-strength limit $V\dot r=1$ for $r=\sigma/\epsilon$ and the scaled clock reaches more than $0.33$ at doubling. For a small nonzero pulse and sufficiently small launch the compact interval is available by continuity. Keep the causal plateau large enough for the **last** sample.

## 2. Two spacings suffice in the exact continuum problem

**Theorem.** Let $f$ be continuous and positive on a finite interval of length at least $2(h+k)$ for positive $h,k$ with $k/h$ irrational. Suppose $D_h=c>1$ and $D_k=d$ each hold for **every** center fitting the respective triple. Then
$$
 f(s)=A_+e^{\lambda s}+A_-e^{-\lambda s},\qquad
 \lambda=\mathrm{arcosh}(c)/h,\qquad d=\cosh(\lambda k).
$$
In particular the inferred curvature is constant and negative throughout that interval. Conversely every such positive profile has the two stationary readings. Constancy at just one spacing is insufficient.

**Proof.** Translate the interval to $[0,L]$. The first recurrence uniquely extends $f$ to the real line, advancing or retreating by $h$ from any length-$`2h`$ window. The formula for the shared endpoint agrees by the original recurrence, so the extension is continuous and agrees everywhere on $[0,L]$. The second defect $f(s+k)+f(s-k)-2d f(s)$ satisfies the first homogeneous recurrence on the line since translations commute. It vanishes on $[k,L-k]$, of length at least $2h$. Therefore it vanishes everywhere. This extension is algebraic. It need not be a positive metric outside the original interval.

Put $p=e^{\lambda h}>1$, $p+p^{-1}=2c$, and decompose
$$
 A(s)=e^{-\lambda s}\frac{f(s+h)-p^{-1} f(s)}{p-p^{-1}},
 \qquad
 B(s)=e^{\lambda s}\frac{p f(s)-f(s+h)}{p-p^{-1}}.
$$
The first recurrence makes both continuous and $h$-periodic. The second gives
$$
 q A(s+k)+q^{-1}A(s-k)=2d A(s),\qquad q=e^{\lambda k}.
$$
For $B$ interchange $q$ and $q^{-1}$. Multiply the displayed equation by $A(s+k)-A(s-k)$ and integrate over one period. The right side is zero by translation. The left side is

```math
 \tfrac12(q-q^{-1})\int_0^h [A(s+k)-A(s-k)]^2\,ds .
```

It follows that $A$ has period $2k$. The same holds for $B$. Integer combinations of $2k$ and $h$ are dense. For example, partition one period into arbitrarily small equal bins and subtract two different multiples of $2k$ in one bin modulo $h$. This gives nonzero periods arbitrarily close to zero, whose multiples approximate every point. Continuity forces constants. At least one is nonzero, fixing $d$. Substitution proves the converse.

**What happens without the sign condition?** If $D_h(s)$ is independent of center for a sequence of positive spacings tending to zero and $f$ is $C^2$, equation (1) forces $K$ to be constant, of any sign. Two finite spacings alone were used above only with $c>1$. We do not infer flatness merely from two values equal to one.

## 3. Recover the operation

The change in the pair $(f,f'/\lambda)$ over a step $t$ is multiplication by

```math
 \begin{pmatrix}\cosh(\lambda t)&\sinh(\lambda t)\\
 \sinh(\lambda t)&\cosh(\lambda t)\end{pmatrix}.
```

The translation is defined on the full two-dimensional solution space, even if the observed profile is a single exponential. Its parameter $u(t)=\tanh(\lambda t)$ obeys
$$
 u(t+r)=\frac{u(t)+u(r)}{1+u(t)u(r)},\qquad
 u(t)=\mathrm{sgn}(t)\sqrt{1-D_t^{-2}}. \tag{2}
$$
This is the one-axis Universal Hyperbolic Law in the [earlier convention](../../R61/UHL.md). It is the parameter of translation, not a claim that $f'/(\lambda f)$ for a general launch lies in the unit interval. The operation was recovered from invariance of a comparison in the specified field dynamics. Abstract bounded addition by itself cannot force the shift symmetry, the kinetic law, or what the apparatus measures.

There is a finite implication even on a grid. If every available neighboring triple on a chain gives the same $c>1$, advancing one cell uses roots $p,p^{-1}$. The $n$-step comparison on that chain is $(p^n+p^{-n})/2$ wherever the longer triple fits. In particular $D_{2h}=2D_h^2-1$. Reusing all the same readings gives an algebraic check. For a genuine prediction, estimate the shorter-spacing value in one window, freeze it and measure the longer triple in a separate window under the same law. A single center is insufficient to establish the recurrence on the chain.

**The converse on a finite grid has a sharp threshold.** For the two- and three-step test, [nine samples suffice and eight can fail](Nine.md). This result includes a finite precision test. It needs no interpolation or irrational step.

## 4. Trying to fool the comparison

For $f(s)=\cosh(\lambda s)[1+\rho\cos(2\pi n s/h)]/(1+\rho)$, $0<\rho<1$, every $h$-step triple passes exactly. So do all integer multiples of $h$, although $K$ need not even have constant sign. If $k/h$ is rational choose $n$ divisible by the denominator to fool both tests.

For an irrational ratio choose integers $n$ with $n k/h$ arbitrarily close to an integer. The second reading obeys

```math
 \sup_s |D_k(s)-\cosh(\lambda k)|
 \le\cosh(\lambda k)\frac{2\pi\rho}{1-\rho}\,
                  \mathrm{dist}(n k/h,\mathbb Z).
```

The oscillations in curvature can grow as $n^2$ even as the discrepancy tends to zero. This is a statement about profile recovery. We have not asserted that all such profiles meet the same dynamical smallness bounds at one common launch strength. A finite sample set is even easier to fool by changing the positive function smoothly between the sampled values.

A useful finite inference requires a margin. If each measured $M$ lies within relative error $\eta<1$, then $\widehat D_h/D_h$ lies between $(1-\eta)/(1+\eta)$ and its reciprocal. At small $h$ the curved response above or below one is of order $h^2$. A drift of that order in the gain can imitate curvature. A direct field-distance calibration and a positive lower bound on both currents still matter.

For example, if $|\widehat D_h-1|$ exceeds its certified error, equation (1) certifies the existence of a point of the corresponding curvature sign. A stronger finite statement is available with a known $|f^{(4)}|\le M_4$ and $f\ge m_0>0$:
$$
 \left|-2(\widehat D_h-1)/h^2-K(s)\right|
 \le 2|\widehat D_h-D_h|/h^2+M_4h^2/(12m_0).
$$
This follows from Taylor's theorem on the two half intervals. It exhibits both the benefit and the cost of reducing the spacing. A finite observer cannot implement infinitely many exact centers or verify an irrational ratio to infinite precision.

## 5. Another way to remove a calibration

On a patch with two genuinely conserved angular momenta, a detector could have a fixed unknown gain in the *clock derivative* instead. A positive common rescaling of distance multiplies the recovered curvature magnitude by the inverse square of that scale. It leaves its sign, the dimensionless step parameter and the composition test unchanged. Without the assumption of an affine distance clock even the sign can be manufactured. On a positive patch with nonvanishing derivative take the alternate coordinate $s'=f(s)$, for which all the triples of the same profile are affine. Replacing the kinetic coefficient of the actual clock by one in that new coordinate changes the metric. Keeping the correct coefficient restores the physical curvature.

**Scope of formalization.** In [Return.lean](Return.lean), `LocalReturn.two_readings` proves the whole-line implication for continuous functions at two positive spacings with irrational ratio. It takes the first coefficient as $e^{th}+e^{-th}$ for $t>0$ and allows an arbitrary second constant. The finite-interval extension, choice of $t$, determination of the second constant for a nonzero solution and geometric interpretation are written arguments here. Lean also checks the algebra of composition, scale cancellation and the discrete implications in [Nine](Nine.md).

**Context.** Relations between incommensurate translations and rigid function classes have a long history. Compare Almira's [Montel's theorem and subspaces of distributions which are invariant under finite differences](https://arxiv.org/abs/1303.4089). The argument here is self-contained. We make no priority claim for the abstract identities.

The [checks](results.txt) use synthetic histories, unequal constant gains, an exactly commensurate rival and an increasingly close irrational test. No laboratory inputs are used. The two-spacing argument is independent of the previous observer cost calculations.
