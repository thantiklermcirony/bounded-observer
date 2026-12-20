# When does the geometry of a clock also respond to matter?

[Illustrated guide](What-Pays-for-the-Field.pdf) · [Matter and access](MatterInput.md) · [Errors](FieldError.md) · [Exact elimination](JointLaw.py) · [Output](JointLaw.txt) · [Lean](FieldLaw.lean)

A calibrated clock tells us how matter moves. The reverse question is what motion and light can tell us about the response of the clock geometry. We give a selection theorem with a finite list of directions at each background. The calculation allows smooth dependence of the material stress on all twenty curvature components and all six field components, including products between them.

**[P] In the specified class the only source equations are the Einstein and Maxwell equations with constant coefficients, including a possible cosmological term.** Degenerate coefficients require separate source tests. The result is local on the tested open domain. It does not derive this class from boundedness, claim priority for the equations or confirm the premises in nature.

The [collision result](Reversal.md) requires an energy surface, enough elastic deflections, reversal for each moving laboratory and a finite speed bound. A common calibration across changes requires [fixed mass ratios](Drift.md). Those conditions allow a common metric for massive particles. They leave its response open. Here we supply three spatial dimensions and select one additive charge. All axes and references to speed use the calibrated matter metric.

## 1. Exactly what is assumed

Use signs $(+---)$ and time first. The canonical phase of a charged leg is $`-m\,d\tau-qA_\mu dx^\mu`$. Our $q$ is the negative of the label multiplying $+A$ in [the transfer convention](ChargeRoutes.md). Put $F=dA$, $H_{\mu ab}=\nabla_\mu F_{ab}$ and $M^\nu=\nabla_\mu F^{\mu\nu}$. Thus the cyclic sum of $H$ vanishes. Varying the leg gives $`m\nabla_u u^\nu=qF^\nu{}_\rho u^\rho`$. Add the material stress and charge of the legs, including reaction products, to obtain

```math
 \nabla_\mu T^{\mu\nu}=F^\nu{}_\rho j^\rho,\qquad \nabla_\rho j^\rho=0. \tag{1}
```

This is the matter coupling input. We need only the first equality for the selection. Matter includes all stores of momentum apart from the field response counted below.

**Local output variables.** In local inertial components take

$$
 T^{\mu\nu}=P^{\mu\nu}(g,R,F),\qquad j^\rho=J^\rho(g,R,F,H). \tag{2}
$$

$P$ is symmetric and $C^3$, $J$ is $C^1$. These are local, frame-equivariant functions with no additional axes, external fields or explicit place dependence. $R$ is the Riemann tensor of the clock metric with the Levi-Civita connection. No field action, polynomial dependence, prescribed trace, linear constitutive law, scale symmetry or parity assumption enters. Equation (2) is restrictive. Material stress is read from the metric through second derivatives, from the potential through first derivatives. Separate scalar forces, independent connections, nonlocal memory and stress depending on derivatives of $F$ lie outside (2). Even an interaction giving only second-order equations can violate this split.

**Domain and source access.** At fixed inertial $g$ use a connected open domain of $(R,F,H)$ in their algebraic spaces. For each triple require at least one compatible local solution through the derivative of the stress equation and the value of the current equation. That is, there is a metric third derivative and matter data agreeing with (1) and (2) through these orders. No freedom to set the third derivative arbitrarily on solutions is assumed. One could instead require the corresponding balance as an identity on all trial fields. A single trajectory, one vacuum solution or a set with fixed field invariants has no such interior.

**Metric test.** For a covector $k$ and symmetric amplitude $h$ let

```math
 Q(k,h)_{abcd}=k_a k_c h_{bd}-k_b k_c h_{ad}-k_a k_d h_{bc}+k_b k_d h_{ac}.
```

This is the highest derivative curvature change, up to a common sign and factor. Require reciprocity of the mechanical response on each of twenty wave normals,

$$
 b : D_RP[Q(k,h)]=h : D_RP[Q(k,b)] . \tag{3}
$$

Here the pairing contracts covariant strain against contravariant stress. Only the case $b=k\otimes z+z\otimes k$ is needed. Use four coordinate covectors, the twelve sums and differences of two different basis covectors with first coefficient positive, and the four sums of three. Use all strain components by linearity. The probes include nonpropagating variations. [MatterInput](MatterInput.md) explains the work assumption behind (3) and gives an alternative with seventeen streams and a rank condition.

**Light test.** At fixed $g,R,F$ ask for two transverse amplitudes on each of seven matter-null covectors. Write $k=(|\mathbf n|,\mathbf n)$ in a local matter frame. Use the six signed spatial axes and $(1,2,2)$. Take $a=(0,\mathbf a)$ with $\mathbf n\cdot\mathbf a=0$. Require

$$
 D_HJ[k\otimes(k\wedge a)]=0 . \tag{4}
$$

These are jumps in the derivative of the field which cost no principal current. The field itself is continuous. The highest derivative part of $dF=0$ holds automatically. We require these specific tests throughout the open domain in a fixed local frame or in every frame. A different adaptively chosen list at each background cannot be differentiated as a fixed test. The jump condition is compatible with fixed curvature because (2) contains no $H$ in $P$. It requires a local field response to a variation, beyond a measurement of one travel time. [MatterLight](MatterLight.md) relates the assumed polarizations to impulses seen by moving probes.

## 2. Why the balances fix a response

At fixed metric write $P_R$ and $P_F$ for derivatives. Since $Q(k,b)=0$ for the above $b$, symmetry and (3) imply

$$
 k_\mu P_R[Q(k,h)]^{\mu\nu}=0. \tag{5}
$$

This is cubic in $k$. The four axis samples fix all pure cubes, each pair of sums and differences fixes the two mixed monomials on that pair, and each triple fixes its last distinct product. Thus (5) holds for every $k$. In normal coordinates $\nabla R$ is linear in metric third derivatives. Any third derivative is a sum of symmetric cubes in the derivative slots times amplitudes $h$ by polarization. Hence the entire curvature part of the divergence of $P$ is zero. We have used the pointwise highest derivative, with $P_R$ evaluated on the actual background. A derivative of this coefficient does not appear in the first chain rule.

For each accessible triple (1) therefore gives, with $H_\mu$ the two-form in slot $\mu$,

```math
 \sum_\mu P_F[H_\mu]^{\mu\nu}=F^\nu{}_\rho J^\rho . \tag{6}
```

Differentiate in the direction (4). Openness matters at this step. The result is

$$
 k_\mu P_F[k\wedge a]^{\mu\nu}=0 . \tag{7}
$$

Thus light and mechanical comparisons are separate homogeneous constraints on the first derivative of the **same** tensor. No choice of inverse of $F$ has entered.

## 3. The finite rank proof

Use lexicographic antisymmetric index pairs $(01,02,03,12,13,23)$ for $F$. For $R$ take symmetric pairs of these, deleting $(03,12)$ and substituting $R_{0312}=R_{0213}-R_{0123}$ by the first Bianchi identity. List symmetric output components in lexicographic order starting with $00$. All entries below are rational linear equations in derivatives at one event. The program [JointLaw.py](JointLaw.py) generates them, reduces by exact fractions and checks the proposed surviving tensors by substitution. The key counts are

| Unknown | Number | Rank | Freedom |
|---|---:|---:|---:|
| $P_R$ in (5) | 200 | 190 | 10 |
| $P_F$ in (7) | 60 | 54 | 6 |
| Derivatives of those 16 coefficients in 26 slots | 416 | 415 | 1 |

For reproducibility, each row in either of the first two systems is indexed by the probe and output index $\nu$. For the probe variation $X$ enter $k_\mu X_i$ in column $`(i,\{\mu,\nu\})`$ for each input slot $i$ and each $\mu$. For the third, choose kernel bases by setting one free coordinate to one and the rest to zero, then solving for the pivots. Write the combined list of ten plus six linear maps as $B_r$. They are constant in the chosen frame. For each input slot $a$ the derivative of the first derivative has coefficients $c_{ra}$. Equality of mixed derivatives gives one ten-component row for each unordered pair of distinct slots,

$$
 \sum_r [c_{ra} B_r(e_b)-c_{rb} B_r(e_a)]=0 . \tag{8}
$$

This is a small linear algebra computation, independent of any measured coefficients. Rank 415 covers **all** cross effects between field and curvature in this model. [FieldError](FieldError.md) gives an absolute tolerance calculation for these same rows.

The surviving second derivative belongs to the tensor

```math
 S^{\mu\nu}=-F^{\mu a}F^\nu{}_{a}+\tfrac14 g^{\mu\nu}F_{ab}F^{ab}.
```

Indeed $S^{00}$ is half the sum of squares of the six field components. The differential Bianchi identity for $F$ gives

```math
 \nabla_\mu S^{\mu\nu}=-F^\nu{}_\rho M^\rho . \tag{9}
```

To check the sign, in the derivative of the first term the part $-F^{\mu a}\nabla_\mu F_{\nu a}$ with $\nu$ lowered equals $-\tfrac14\nabla_\nu(F^{ab}F_{ab})$ by cyclicity. This cancels the derivative of the trace term. For a null transverse probe, $k_\mu(k\wedge a)^{\mu\nu}=0$. Thus $S$ passes (7) and is independent of $R$. Its Hessian is nonzero. This identifies the single direction in (8).

**Why the coefficient is constant.** Write $D^2 P=-c D^2 S$. The Hessian of $S^{00}$ in field variables is the identity and it vanishes in curvature slots. For any input coordinate $a$ choose a field coordinate $i\ne a$. Commuting $\partial_a\partial_i^2 P^{00}$ with $\partial_i\partial_a\partial_i P^{00}$ gives $\partial_a c=0$. On the connected domain $P+c S$ is affine in the 26 inputs. This proof does not require that the open domain reach zero field.

**What survives a change of frame?** Local equivariance of the affine residual on an open set implies separate equivariance of its constant and linear parts, by equality of affine coefficients. Differentiate the three rotations and three boosts of the matter frame. The generator associated with $`i<j`$ has entries $L_{ij}=1$, $L_{ji}=-g_{ii}g_{jj}$ on a covariant index. Use the negative transpose on each contravariant output index. Apply the sum over input slots and subtract the output action. The exact calculation gives ranks 9 on the 10 constants, 6 on the 6 remaining field maps and 9 on the 10 curvature maps. The metric inverse and the Einstein tensor $G^{\mu\nu}=R^{\mu\nu}-g^{\mu\nu}R_{\rm sc}/2$ are nonzero solutions in their respective slots. Use $R_{bd}=g^{ac}R_{abcd}$. The contracted Bianchi identity gives $\nabla_\mu G^{\mu\nu}=0$. Equivariance excludes the entire linear field term.

## 4. The resulting equations

We have proved
$$
 T^{\mu\nu}=\alpha G^{\mu\nu}+\beta g^{\mu\nu}-c S^{\mu\nu}.
$$

Equations (6) and (9) give $`F^\nu{}_\rho (J^\rho-c M^\rho)=0`$. Antisymmetric four by four matrices of full rank are dense since their determinant is a polynomial nonzero at some field values. On the open domain continuity therefore gives $J=c M$ even at pure electric, magnetic and null fields. No division by a vanishing field invariant is used at those points.

For $\alpha c\ne0$ these are precisely

$$
 \boxed{\quad G^{\mu\nu}+\Lambda g^{\mu\nu}=\kappa(T^{\mu\nu}+c S^{\mu\nu}),
 \qquad c\nabla_\mu F^{\mu\nu}=j^\nu,\qquad dF=0,\quad}
$$

where $\Lambda=\beta/\alpha$ and $\kappa=1/\alpha$. Conversely these expressions satisfy both direction tests, the force balance and charge conservation. Reciprocity for $G$ follows from the symmetric principal pairing (expand the two Ricci contractions of $Q$), and $S$ has no metric second derivatives. This converse concerns the local identities. It cannot guarantee which sources a particular substance can supply.

A nonzero current somewhere requires $c\ne0$. A stress change at fixed $g,F$ under a curvature change requires $\alpha\ne0$, as does the full metric gradient access of [MatterInput](MatterInput.md). Positive field energy relative to the material convention selects $c>0$ and attractive weak gravity with the usual curvature convention fixes the sign of $\kappa$. There is no numerical prediction for either normalization or $\Lambda$. Adding a constant vacuum energy to the material changes the inferred cosmological term.

## 5. What this does and does not replace

[The wave and matter test](WorkAccess.md) gives an alternative to mechanical reciprocity. [Hidden modes](HiddenMode.md) test the derivative limit. [A pause in curvature](SkyPause.md) asks when a broader scalar law would itself be identifiable.

The metric-only result is consistent with [Lovelock's theorem, Navarro, theorem 5.3](https://arxiv.org/pdf/1306.4354#page=20). [Navarro and Sancho](https://arxiv.org/abs/1201.3504) characterize electromagnetic energy using naturality, scaling and a divergence condition. [Hehl, Itin and Obukhov](https://arxiv.org/abs/physics/0610221) discuss extraction of a metric light cone under local linear constitutive assumptions. Our calculation uses the finite directional identities (5) and (7), then equality of mixed derivatives of a joint stress map on an open domain. These are different hypotheses. No general priority claim is made.

* [Two expanding skies](TwoSkies.md) have identical metric and curvature at the comparison event and different matter densities under one higher-derivative law. This illustrates what fails if extra metric history can enter.
* Dropping the optical premise allows [nonlinear electromagnetic examples](ConeLight.md) which can pass a comparison between polarizations. A light cone and an observed absence of splitting are different information.
* Allowing field derivatives in the stress admits further interactions. The [curvature coupling test](MixedWave.md) eliminates one such interaction under additional conditions. It does not classify all extensions.
* A second gravitational variable invalidates (2) unless its value and necessary derivatives are fixed by the retained variables. The [two-field body](TensorBody.md) and [binding test](BoundStars.md) describe ways a new source can survive or be seen.
* The [closed instrument](InsideRig.md) gives no principle requiring the metric response or the optical access here. The inference from the positive record law alone remains open. This route neither assumes nor derives stationarity of an entanglement minimum.

The finite matrices are exact arithmetic checks and a reproducible part of the proof. [FieldLaw.lean](FieldLaw.lean) checks abstract algebraic implications including the two routes to balance, the null probe identity, the normalization step and constancy of the coefficient. It does not encode the entire rank calculation, the existence of physical probes or the continuum argument. No new field measurements are claimed.
