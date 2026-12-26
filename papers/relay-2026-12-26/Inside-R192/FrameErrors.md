# How much error can a change of frame hide?

**Daniel John Murray · Bounded Observer · R192 · Conditional finite-error bounds**

[Working guide](README.md) · [Exact argument](Frames.md) · [Numerical check](frameerrors.py)

One calibrated boost has a sharp obstruction. For an axial speed matrix with spectrum $(-1,0,0,1)$, **the transformed axial current alone must miss its target by at least $\sinh t$ in operator norm**. Mixing all four components cannot reduce this discrepancy. This is a comparison of finite matrix models, with no new measurement reported.

## An ordered eigenvalue argument

All norms below are operator norms in the same normalized local component space. Write $A=A_a$ for the Hermitian axial slope and $S$ for an invertible change of frame. Let $t>0$, $q=e^t$, $c=\cosh t$ and $h=\sinh t$. Define the two errors by

```math
 S^\dagger S=cI+hA+E,\qquad S^\dagger A S=hI+cA+F,\qquad
 \|E\|\le e_0,\quad\|F\|\le e_1 .
```

Let $\lambda_i$ denote the $`i`$th eigenvalue of $A$ in increasing order. For **each** $`\lambda_i<c/h`$,

$$
 h|1-\lambda_i^2|\le e_1+|\lambda_i|e_0.
$$

Indeed $S^\dagger(A-\lambda_i I)S$ has the same counts of negative, zero and positive eigenvalues as $A-\lambda_i I$, so its $`i`$th eigenvalue is zero. Its expression from the two equations is

$$
 (h-c\lambda_i)I+(c-h\lambda_i)A+F-\lambda_i E.
$$

The coefficient of $A$ is positive. The unperturbed $`i`$th eigenvalue is therefore $h(1-\lambda_i^2)$, and an additive perturbation moves it by at most the norm of the perturbation.

This covers the whole spectrum when $`\|A\|\le1`$. It also covers it **without a speed cap** if $ce_0+he_1<1$, since

$$
 S^\dagger(cI-hA)S=I+cE-hF>0 .
$$

For $e_0,e_1\le e$, put $\delta=e/h$. Division by $1+|\lambda_i|$ gives

```math
 \|\ |A|-I\ \|\le\delta,\qquad \|A^2-I\|\le(2+\delta)\delta .
```

**Sharpness.** When $`\lambda_{\max}(A)<c/h`$, the minimum over invertible $S$ of the larger of the two error norms is exactly $`h\|\ |A|-I\ \|`$. In an eigenbasis of $A$ take $S$ diagonal with entries $\sqrt{c+\sigma_i h}$, choosing $\sigma_i$ equal to the sign of $\lambda_i$ and either sign at zero. Both errors on each component have absolute value $h|1-|\lambda_i||$. This optimization concerns the two displayed congruences alone.

If even one axial eigenvalue has $|\lambda_i|\le r<1$, a calibration must allow $e_1+r e_0\ge h(1-r^2)$. In particular the zero-speed channels require $e_1\ge h$, regardless of the density error. At $q=2$ the minimum is $0.75$. This test requires access to the full component current including interference between independent inputs.

## From current errors to anticommutators

Suppose $qe<1$ and $\delta<1$. Let $T$ be any Hermitian transverse slope or the Hermitian rest matrix with $`\|S^\dagger T S-T\|\le\eta`$. With $P_\sigma$ the spectral projection of $A$ onto sign $\sigma=\pm1$, set $v=q^\sigma$ and

$$
 k_\sigma=\frac{\delta/v+2e}{2-\delta}
 \sqrt{\frac{v+e}{1-qe}},\qquad M_\sigma=\sqrt{v+2e},
$$

$$
 d_+=q-1-2e-k_+^2,\qquad d_-=1-q^{-1}-2e .
$$

When both denominators are positive,

```math
 \|AT+TA\|\le2\delta\|T\|+
 2\max_{\sigma=\pm1}
 \frac{\eta+(2M_\sigma k_\sigma+k_\sigma^2)\|T\|}{d_\sigma}.
```

For $q=2$ and $e\le0.01$ this gives $`\|AT+TA\|\le4.2\eta+14e\|T\|`$. If each axis has those two current errors bounded by $e$ and the transverse error is at most $e$, then $`\|A_a^2-I\|\le2.69e`$ and $`\|A_a A_b+A_b A_a\|\le18e`$ for distinct axes. The latter uses the maximum in the displayed formula before rounding. At $q=4$ the corresponding bounds are $1.07e$ and $8e$ for the same absolute error budget. A larger boost may increase the actual measurement errors.

A direct held-out consequence at $q=2$ follows by expanding the pencil. If each rest congruence has error at most $\eta_B$, then

```math
 \|H(p)^2-B^2-|p|^2 I\|\le
 (4.2\eta_B+14e\|B\|)\sum_a|p_a|+
 2.69e\sum_a p_a^2+18e\sum_{a<b}|p_a p_b| .
```

This controls the squared frequencies without assuming an identifiable mass sector.

### Proof

The preceding positive congruence implies $(1-qe)(SS^\dagger)^{-1}\le cI-hA$. Hence $`\|P_{-\sigma}(S^\dagger)^{-1}\|^2\le(v+e)/(1-qe)`$. Also

$$
 S^\dagger(A-\sigma I)S=v^{-1}(A-\sigma I)+F-\sigma E .
$$

Apply this to $P_\sigma$, undo the left factor $S^\dagger$, then project onto $P_{-\sigma}$. The spectral gap from $\sigma$ on that opposite block is at least $2-\delta$. Thus the off-diagonal block $Y=P_{-\sigma}SP_\sigma$ has norm at most $k_\sigma$.

For $X=P_\sigma SP_\sigma$ on its own block the density congruence now gives

$$
 (v-2e-k_\sigma^2)I\le X^\dagger X\le(v+2e)I.
$$

Compressing the $T$ congruence to this block gives

```math
 \|X^\dagger T_{\sigma\sigma} X-T_{\sigma\sigma}\|
 \le\eta+(2M_\sigma k_\sigma+k_\sigma^2)\|T\|.
```

On the expanding block, $`\|X^\dagger T_{++} X\|\ge(1+d_+)\|T_{++}\|`$ by the inverse norm bound. On the contracting block, $`\|X^\dagger T_{--} X\|\le(1-d_-)\|T_{--}\|`$. Either inequality bounds the diagonal block norm by the corresponding quotient above. Empty blocks contribute zero. The anticommutator with $\mathrm{sign}(A)$ keeps just these diagonal blocks, each doubled up to sign. Replacing $\mathrm{sign}(A)$ by $A$ costs at most $`2\delta\|T\|`$. The numerical coefficients follow by evaluating the increasing error factors at $e=0.01$ after factoring out $e$ or $\eta$.

## Converting measurements on spanning waves

Let $U$ be a square invertible matrix of input wave columns and $V=SU$ their measured boosted columns, also invertible. For $J_0=I$ and $J_j=A_j$, write $G_\mu=U^\dagger J_\mu U$ and $`G'_\mu=V^\dagger J_\mu V`$. Let $\mathcal E_\mu$ be each measured $`G'_\mu`$ minus the corresponding Lorentz combination of the $G_\mu$. This equals $U^\dagger E U$ for density and $U^\dagger F U$ for the axial current. Thus measured matrix errors convert to the preceding norm bounds after division by $\sigma_{\min}(U)^2$. In particular an exact zero-speed channel forces $`\|\mathcal E_a\|\ge h\,\sigma_{\min}(U)^2`$. Nearly dependent waves weaken this check.

For a rest matrix inferred from the same waves, let $`D_\mu,D'_\mu`$ be diagonal tables of energy and momentum related by the supplied boost. Define

```math
 R=BU-UD_0+\sum_j A_j U D_j,\qquad
 R'=BV-VD'_0+\sum_j A_j V D'_j .
```

Insert these definitions into $V^\dagger BV-U^\dagger BU$. The ideal current and label terms cancel by the Lorentz identity, leaving a bound

```math
 \eta_B\le\frac{\sum_{\mu\ge0}\|\mathcal E_\mu\|\|D'_\mu\|
 +\|U\|\|R\|+\|V\|\|R'\|}{\sigma_{\min}(U)^2}
```

for $`\eta_B=\|S^\dagger BS-B\|`$. Use the model-related labels in these residuals and count independent label uncertainty in the residual budget. The bounds concern a common linear component space, an affine pencil and calibrated bilinear currents. They do not guarantee that nature supplies such a frame map.
