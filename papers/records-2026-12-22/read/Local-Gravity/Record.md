[All studies](../../ORDER.md) · [Original source](../../collection/Local-Gravity/Record.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# A record with the right average and a calculable spread

[Guide](README.md) · [Calibration theorem](Calibration.md) · [Numerical checks](../../collection/Local-Gravity/checks.py) · [State preparation](Preparation.md)

The classical clock comparison gives a particular spacetime weight. Apply it directly to the corresponding *quantum* source in the frozen propagation problem. This produces a fluctuating observable. Its average agrees with the first surviving response of the clock for the preparations below. Identifying its spectral outcomes with the records of a gravitational apparatus is a further hypothesis.

## 1. From the classical calculation to a field observable

Use the two windows, smooth switches and positive square of [Turning](../Clock-Tail/Turning.md). The instrument is fixed throughout each comparison. Write $\beta=m^{-2}$ and $d_m(s)=I-(s+1.5)E_0$. The unit solution of the frozen flat wave equations starts with a signal plateau of one and unexcited probes. The source $J$ for the active clock integrates in space to $-E'(t)$. The first nonzero interior weight in the balanced geometry is $s+t$. Thus

```math
 \int (s+t)J(t,y)\,dt\,d^3y=d_m(s).
```

The weight follows from the [curvature calculation](../Clock-Tail/Curvature.md). Its use here is restricted to that leading term. The probe design is unchanged at time three. Read at $s=7$, where $d_m$ is bounded away from zero in either design.

On the same frozen equations use the full linear quantum multiplet, with commutator normalized by $\eta$. Keep the selected mode and reference prescription of [Excess](Excess.md) on the flat initial slice. Use Wick ordering with respect to that centred quasifree reference. Consider the symmetric Wick product

```math
 \widehat{\mathcal D}_s=\int (s+t)
 :\widehat\psi\,\partial_t\mathbf g(t,y)\cdot
 (\widehat\chi-\beta\mathbf g(t,y)\widehat\psi):_*
 \,dt\,d^3y . \tag{1}
```

The smearing coefficients are smooth and compactly supported in spacetime, inside the causal past of inspection. No pointwise variance of a quantum stress is used. A candidate reading in clock units is $`H^3\widehat{\mathcal D}_s/(8\pi)`$. Promoting this coefficient does not constitute a controlled operator expansion of a fluctuating metric.

## 2. Why (1) defines a spectral law in this example

Start with the ordinary massless and massive Minkowski vacua before switching, propagate in the smooth matrix potential and split off the selected canonical pairs by the finite smooth projections of [Fluctuations](Fluctuations.md). The additional pair in [Locality](Locality.md) can be split off too. Realize the remaining fields by the projected free initial data on the original Fock space and take independent oscillator factors. Working in this enlarged representation allows a mixed restricted complement. It leaves the two-point singularity Hadamard. For context on the general operator problem see [Sanders on Wick squares](https://arxiv.org/abs/1010.3978). Here we use the following direct estimates for this derivative-free quadratic.

* The kernel creating a pair is Hilbert–Schmidt. Its squared norm is the vacuum contraction of two smeared Wick products, a finite sum of spacetime pairings of products $W_{ik}(p,q)W_{jl}(p,q)$ of two-point distributions. Both factors have the same positive-frequency wavefront orientation. Their product is defined by the wavefront product criterion. In particular this is not a pointwise integral of $|W|^2$. Equivalently regularize the fields in the two factors separately. The mixed inner products converge to the same pairing as both regularizations are removed, so the pair vectors are Cauchy.
* The one-particle part is bounded. The positive-frequency solution map from the free momentum $L^2$ space to $L^2$ on a compact spacetime slab is bounded. At high momentum use spatial Plancherel and the multiplier $(2\omega)^{-1/2}$. At low momentum use Cauchy–Schwarz and local integrability of $1/\omega$ in three spatial dimensions, including the massless case. Propagation in the bounded compact potential preserves the local estimate by Duhamel's formula on a larger causal slab, using $`\|\sin(t\omega)/\omega\|\le |t|`$ and iteration. Finite smooth projections add bounded finite-rank maps. Sandwich the compact multiplication matrix between this map and its adjoint.
* On the $k$-particle sector the number-preserving, creation and annihilation pieces therefore have norm at most $C(k+2)$ each. They change particle number by at most two. On vectors supported through $k$ the same bound holds with a fixed enlarged $C$. Iteration bounds the $`r`$th power by $C^r\prod_{j=1}^r(k+2j)$ times the initial norm. Finite-particle vectors are analytic for small positive radius. Nelson's analytic vector theorem gives essential self-adjointness there.

These estimates concern the specified free initial representation and subsequent linear field evolution. They supply a spectral probability law. They do not construct a causal physical device performing the spectral measurement of a spacetime integral.

## 3. Exact separation on the switch support

The coefficient of the signal position $Q$ there is the unit classical solution times $x$ by linearity and finite propagation. Its conjugate partner is absent, and the idle species never enters (1). All other terms of the multiplet are $\sqrt\eta$ times independent complementary fields. The complementary projection is fixed because the two reciprocal scalings in the selected symplectic pair cancel. Inserting this decomposition gives exactly

```math
 \widehat{\mathcal D}_s
 =x^2 d_m(s)(Q^2-\tfrac12)+x\sqrt\eta\,Q\,\mathcal L_s+\eta\,\mathcal B_s . \tag{2}
```

Here $\mathcal L_s$ is a centred linear smear and $\mathcal B_s$ a centred Wick quadratic, both independent of $x,\eta$ in the specified representation. Their coefficients are obtained by the cross and complementary terms in (1). The subtraction of $1/2$ is the reference variance. It is essential to the proposed test.

In $|n,2-n\rangle$ with the complementary vacuum, the mean in (2) is exactly $x^2 n d_m(s)$. The centred terms send the complementary vacuum to orthogonal sectors with zero, one and two complementary particles. Thus with $\nu=\eta/x^2$, $d=d_m(s)$ and $`R_\nu=\widehat{\mathcal D}_s/(x^2d)`$,

```math
 \mathrm{Var}_n R_\nu =
 \frac{n^2+n+1}{2}
 +\frac{\nu(n+1/2)}{d^2}\|\mathcal L_s\Omega\|^2
 +\frac{\nu^2}{d^2}\|\mathcal B_s\Omega\|^2 .
```

The first term is from transitions $n\mapsto n\pm2$ with squared amplitudes $n(n-1)/4$ and $(n+1)(n+2)/4$. At fixed $n$ this part survives even at vanishing $\nu$.

On the common finite-particle core $R_\nu\to R=Q^2-1/2$ in vector norm. This core is also a core for $R$ by the same analytic estimate. It gives strong resolvent convergence by applying the resolvent identity first to $(R-i)$ of core vectors and then using density and the uniform resolvent bound. Spectral probabilities converge on intervals whose endpoints carry no mass under $R$. The oscillator position laws here have densities, so any finite threshold qualifies.

## 4. Two preparations with the same *entire* two-point data

Use the pure $|1,1\rangle$ and the equally weighted mixture of $|0,2\rangle$ and $|2,0\rangle$. Both have one excitation per mode on average and vanishing cross moments. Their first and second field moments coincide, including the initial velocities. [Equation (1) of Excess](Excess.md) gives the same mean geometry for both. In contrast, the candidate limiting record has the following laws.

| Preparation | Mean | Variance | Probability of $R>0$ |
|---|---:|---:|---:|
| $n=0$ | 0 | 0.5 | 0.317311 |
| $n=1$ | 1 | 1.5 | 0.801252 |
| $n=2$ | 2 | 3.5 | 0.801252 |
| Equal endpoint mixture | 1 | 3 | 0.559281 |

For the mixture include the variance of the two means. At finite $\nu$ its variance exceeds that of $|1,1\rangle$ by **exactly $3/2$** in the normalized observable, since the two complementary corrections in (2) agree after averaging. This prediction concerns the frozen observable. A genuine gravitational record can carry further noise or obey a different law.

For the limiting probabilities put $z=\sqrt2 q$, and write $\phi$ for the standard normal density. The three signal densities in this variable are $\phi,z^2\phi,(z^2-1)^2\phi/2$. Integrating over $|z|>1$ gives the vacuum tail $p$ and $p+2\phi(1)$ for either excited number state. The **equal-mean contrast** is therefore
$$
 P_1(R>0)-P_c(R>0)=\phi(1)=1/\sqrt{2\pi e}.
$$
Equation (2) yields the limit for the full frozen multiplet. [Calibration](Calibration.md) gives a second derivation of the limiting observable and an operational test with a finite local smear. [Patch](Patch.md) explains why it would be wrong to insert an exactly known global quadrature into the local initial geometry.
