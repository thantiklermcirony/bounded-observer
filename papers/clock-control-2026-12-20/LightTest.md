# What a radio signal tells us about two tiny meters

[Guide](One-Axis-Is-Not-Enough.pdf) · [Causal device](CausalMeter.md) · [Orientation test](Polarize.md) · [Spherical test](Charge.md) · [Tensor selection](TensorChoice.md) · [Calculation](LightTest.py) · [Numbers](LightTest.txt) · [Lean](LightCone.lean)

A pair of devices can agree with every predicted phase, noise and final kick in the original one-axis experiment and still use the wrong field. The reason has a short mathematical form. For two parallel rank-one stresses, contracting the indices across the devices gives exactly the same answer as first taking each trace. Those measurements see the sum of two coefficients. Light passing the Sun sees a different combination.

**Conditional link between scales.** In the universal, unscreened, massless linear response model specified below, the measured radio-delay coefficient $\gamma$ predicts the normalized covariance of two perpendicular, co-located radial tidal controls on the vacuum,
$$
 \boxed{\rho_{\perp}=\frac{1-5\gamma}{8}} .
$$
Using a window of twice the published Cassini uncertainty and positivity gives
$$
 -0.5\le\rho_{\perp}\le-0.499984375 .
$$
A pure conformal scalar would give $+0.75$ and no leading solar light delay. Requiring only **one visible rotation type** in this model therefore selects the tensor coupling. Allow both sectors and the data give a bound, leaving a continuum of choices.

We assume the fitted solar curvature coefficient represents exactly the same Newton-normalized massless pole that governs the small meters. We use an existing solar measurement. The local vacuum measurement has not been made. The numerical interval is a conditional prediction, not experimental precision already attained on a quantum device.

## 1. Which assumptions do the work?

Use $c=1$, signature $(-,+,+,+)$ and flat four-dimensional spacetime as a reference. Write $\mathcal D$ for the retarded inverse of $-\Box=\partial_t^2-\nabla^2$. We assume the following.

1. Weak sources and readouts are described by conserved symmetric stresses. They couple universally and reciprocally to a single measured metric perturbation through $\tfrac12\int h_{\mu\nu}T^{\mu\nu}$. Light follows that same metric. We consider changes from a fixed reference with no extra incoming classical wave.
2. The response is linear and invariant under translations and Lorentz transformations with no preferred direction. Its long-range part has only a simple massless pole with a regular polynomial numerator, apart from longitudinal terms invisible to conserved tests. No additional regular nonlocal remainder is admitted. Local contact terms require disjoint supports or separate calibration.
3. The propagating residue on conserved probes is positive semidefinite. For the vacuum prediction use the positive-frequency two-point function of that same pole, with a common quantum normalization and no other fluctuating degrees of freedom. Controls are linear, have identical radial and time profiles and are compared in the same rest frame.

These are restrictive assumptions. In particular a spacetime metric and field spectrum have entered. The preparation disk of [ParityRead](ParityRead.md) by itself supplies neither. The result does not settle the [earlier finite boundary balance](BALANCE.md).

**Why only two coefficients?** Between conserved symmetric probes, any free momentum contracted with a probe disappears. Paired momenta contribute powers of the Lorentz square. A positive power cancels the pole, producing only contact terms. A single antisymmetric volume form gives zero with symmetric pairs and only one momentum available, and two such forms reduce to metric products. The remaining pairings are the full contraction and the product of traces. Thus, modulo those qualifications, with $T$ also denoting the trace when unindexed,

```math
 h_{\mu\nu}=8\pi G\mathcal D\left[a T_{\mu\nu}+b\,\eta_{\mu\nu}T\right].
 \tag{1}
```

For a stationary nonrelativistic density write $U=4\pi G\mathcal D\rho$. Then $h_{00}=2(a+b)U$ and $h_{ij}=-2bU\delta_{ij}$. Define $G$ from slow freely falling masses. This sets $a+b=1$. The measured spatial curvature coefficient is $\gamma=-b$, hence $a=1+\gamma$.

**The unresolved direction in the axial data.** At a given four-momentum, let two stresses have the forms $`s\,v^\mu v^\nu`$ and $`t\,v^\mu v^\nu`$. Their two pairings both give $st(v\cdot v)^2$. Therefore (1) is independent of $\gamma$ on these pairs. The conserved axial pulses in [BalanceSheet](BalanceSheet.md) have $v=(k_1,\omega,0,0)$, and translations change only the scalar multipliers. A stationary monopole has support at $\omega=0$ where the same degeneracy holds. Even the spectral loss of coherence for the axial experiment has the same value. For a time-varying mass one must supply a conserved stress before applying this statement.

The scalar endpoint $a=0,b=1$ is a conformal metric response. Its source is the trace. For the conserved axial pulse the scalar charge $-T$ is $(\partial_{11}-\partial_t^2)(QW)/2$, in addition to the stationary mass. Replacing $\partial_t^2$ by $\nabla^2$ changes the retarded solution by a contact term and agrees on the mass shell. This explains the transverse Laplacian in [CausalMeter](CausalMeter.md). The scalar example there does not implement universal coupling to every stress, including light. Compare [scalar models in relativistic detectors](https://arxiv.org/abs/2210.14921) and [universal coupling in scalar gravity](https://arxiv.org/abs/1010.0227).

## 2. What positivity leaves

On a null momentum in direction 3, conservation makes the 0 and 3 rows of the contravariant stress coincide. Every term involving those rows cancels in the Lorentz contraction. The remaining block on the transverse plane is

```math
 S=\begin{pmatrix}x&z\\z&y\end{pmatrix}.
```

For real tests define $`B_\gamma(S,S')=(1+\gamma) S:S'-\gamma\,\mathrm{tr}(S)\mathrm{tr}(S')`$. Then
$$
 2 B_\gamma(S,S)=(1+\gamma)[(x-y)^2+4z^2]+(1-\gamma)(x+y)^2.
$$
Complex tests give absolute squares. The trace and traceless tests can be chosen independently, so positivity is equivalent to $-1\le\gamma\le1$. Put $f=(1-\gamma)/2$. The result is a mixture with Newton-normalized weights $1-f$ for transverse traceless shear and $f$ for the transverse trace. Under rotations about the wave vector the shear pair rotates by twice the angle, whereas the trace does not rotate. Here a single sector means only one of these two rotation types couples to the probes. A single metric or a common propagation speed does not by itself require that.

For an orientation $n$ the transverse block is proportional to $u u^{\mathsf T}$ with $u=n-(n\cdot\hat k)\hat k$. For another orientation $m$ use $v$ similarly. The angular pairing reads
$$
 (1+\gamma)(u\cdot v)^2-\gamma |u|^2|v|^2 .
$$
Identical orientations give $|u|^4$ for every $\gamma$. Resolve the direction of propagation perpendicular to two orthogonal axes and the normalized cross value is $-\gamma$. This last result is different from an unresolved angular average.

For a radial profile let $`c_*=n\cdot m`$. The mean over directions of propagation of $(u\cdot v)^2$ is $`(1+7c_*^2)/15`$, and that of $|u|^2|v|^2$ is $`(6+2c_*^2)/15`$. Expand with the second and fourth moments of a uniform direction, $\mathbb E[\hat k_i^2]=1/3$ and $`\mathbb E[(n\cdot\hat k)^2(m\cdot\hat k)^2]=(1+2c_*^2)/15`$. Divide by the common auto value $8/15$. The radial and temporal integrals cancel for a nonzero finite matched norm. We obtain

```math
 \rho(c_*)=\frac{1+7c_*^2-5\gamma(1-c_*^2)}8,\qquad
 \rho(0)=-\frac12+\frac54 f,\qquad
 \frac{V_{\rm sum}}{V_1}=3+6\rho(0)=\frac{15}2 f .
 \tag{2}
```

Here $V_{\rm sum}$ is the variance of the sum of all three equal-strength orthogonal controls with the same profile. $V_1$ is the variance of one. The factor $15/2$ also appears in the [spherical radiation comparison](Charge.md) by a different calculation.

**How to read the ratio.** Probe the three axes individually, then add their spatial couplings coherently before a single reading. Subtract calibrated non-field noise only with independent controls. For a pure dephasing experiment in a Gaussian vacuum the single-label visibility in the conventions of [Pair](Pair.md) is $\exp(-2V)$. The ratio of the negative logarithms of the two visibilities then equals $V_{\rm sum}/V_1$. Alternatively use both the sum and difference of two orientations. The variance difference is four times their covariance. A common unobserved environment, control-dependent supports or additional degrees of freedom can change the inferred pole. Sections 3 and 4 of [TensorChoice](TensorChoice.md) address the scope of such inferences.

## 3. The independent reading from light

For slow static sources (1) gives
$$
 ds^2=-(1-2U)dt^2+(1+2\gamma U)d\mathbf x^2 .
$$
Along a null path $`dt=[1+(1+\gamma)U]\,dl`$ to first order. Integrating on the unperturbed straight ray gives the gravitational delay. For a point mass the one-way term is

```math
 (1+\gamma)\frac{GM}{c^3}
 \log\!\frac{r_1+r_2+R}{r_1+r_2-R},
```

with endpoint radii $r_i$ and Euclidean separation $R$ in the background chart. The endpoints, motion and propagation medium must be modelled to extract this term from a real radio link.

[Bertotti, Iess and Tortora](https://doi.org/10.1038/nature01997) used Doppler tracking of a Cassini radio link passing near the Sun. Their published fit is $\gamma-1=(2.1\pm2.3)\times10^{-5}$, also discussed in [Will's review](https://link.springer.com/article/10.12942/lrr-2014-4). We use that fit as an input. We have not reprocessed the tracking data. The window of twice the quoted error extends from $-0.000025$ to $+0.000067$ for the offset. Intersect it with the positive-residue range. No new statistical coverage is assigned to this window after the intersection.

| Quantity under the common-pole assumptions | Allowed by this comparison |
| --- | ---: |
| Scalar Newton fraction $f$ | 0 to 0.0000125 |
| Tensor fraction $1-f$ | 0.9999875 to 1 |
| Perpendicular local covariance divided by auto variance | −0.5 to −0.499984375 |
| Sum of three axes, variance divided by single-axis variance | 0 to 0.00009375 |

With only one rotation sector, the two possibilities are $\gamma=1$ or $\gamma=-1$. Only the first is in the window. Without that extra restriction there is no exact selection. The scalar fraction here belongs to the linear metric response. It is not the fraction of energy radiated as scalar waves by any particular astronomical source.

## 4. The link to the Einstein equation

Take the pole part alone in a gauge with (1), trace-reverse $h$ and put $J_\nu=\partial^\mu\bar h_{\mu\nu}$. Conservation gives

```math
 \bar h_{\mu\nu}=8\pi G\mathcal D[(1+\gamma)T_{\mu\nu}-f\eta_{\mu\nu}T],
 \qquad J_\nu=-8\pi G f\,\partial_\nu\mathcal D T .
```

Substituting into the linearized Einstein tensor,

```math
 G^{(1)}_{\mu\nu}=-\tfrac12\Box\bar h_{\mu\nu}+
 \partial_{(\mu}J_{\nu)}-\tfrac12\eta_{\mu\nu}\partial^\alpha J_\alpha ,
```

yields

```math
 \boxed{\frac{G^{(1)}_{\mu\nu}}{8\pi G}
 =(1-f)T_{\mu\nu}-f(\eta_{\mu\nu}T+\partial_\mu\partial_\nu\mathcal D T)}.
 \tag{3}
```

Both terms on the right are conserved. Conservation alone cannot remove the second. If $f=0$ the retarded pole in harmonic gauge obeys the ordinary linear Einstein equation for every conserved source. This holds for the representative with no additional contacts. A separated measurement cannot fix modifications confined to the source. An incoming homogeneous solution must be specified separately.

**Why a complete passage can hide the failure.** Along an affinely parameterized background null ray in a source-free region, the Ricci contraction contributed by the extra term is $`-8\pi G f\,d^2(\mathcal D T)/d\lambda^2`$. Its integral with constant weight vanishes if the endpoint derivatives agree. For a unit profile proportional to the cubic pulse $b_4(\lambda)$ it gives $-1/2$ in the first unit interval and $+1/2$ in the remainder, in units of $8\pi G f$ times the profile amplitude. This example is a window calculation. A plane trace wave realizes the profile locally on a crossing null ray. It is not a calculation of the total time delay, which also depends on the normalization of shear relative to slow-mass attraction.

Thus even a demand for zero net extra focusing through all complete localized passages would miss a trace mode with vanishing endpoint derivatives. An exactly quiet **local** trace reading, with nonzero calibrated strength and the common law above, does remove it. The [compact test](TensorChoice.md) gives another route under different assumptions on locality and frequency growth. No such exact vacuum null has been observed here. [Swept pulses](Sweep.md) test the separate assumption about frequency growth using the continuity of the readout under weakening stresses.

There is also a direct radiation prediction in this class. Repeating the spherical and axial protocols of [Charge](Charge.md) with the same amplitude and temporal profile, a purely tensor response has zero spherical radiation and the scalar ratio is $15/2$. Positive independent sectors add in energy, and the axial normalization agrees. Hence the spherical-to-axial radiated energy ratio obeys the **same** upper limit 0.00009375 as the variance ratio. For the prescribed axial energy of about $`0.02035\,\hbar/T`$, this puts the spherical contribution below $`1.91\cdot10^{-6}\,\hbar/T`$. The estimate requires the commanded stresses, including the control hardware, to be the specified ones.

## 5. How to break the inference

**An additional range.** Add a positive massive scalar coupled to the stress trace at equal unscreened Newton strength. At a radius $r$ from a point source, its extra static acceleration relative to the tensor part is $(1+mr)e^{-mr}$ in natural units. At $mr=100$ this is below $10^{-40}$. But at an emitted frequency $\Omega=100m$ the scalar is propagating. For a wave perpendicular to the axial probe the on-shell trace amplitude from the conserved stress is proportional to $\Omega^2$ at either mass. At fixed frequency the phase-space ratio is $\sqrt{1-m^2/\Omega^2}>0.9999$, for point probes or after dividing out form factors. A long-range measurement can then miss an order-one scalar coupling at short wavelength. This counterexample tests the inference from a single scale. It is not a joint fit to solar, laboratory and other gravity data.

**A different state.** Classical response need not determine the measured noise in an excited state. Excess occupation in one sector can change (2). Instrument noise or distinct couplings to photons and matter also invalidate the link. The oriented classical pulse and spherical emission tests offer separate checks that do not need a quantum vacuum. An observed discrepancy could test any of these assumptions. It would not by itself disprove general relativity.

**What the observer argument has reached.** A restricted family of measurements leaves a precisely described ambiguity even with perfect data. A physically different observation can reduce it. In this case the extra observation is the radio propagation measurement. The argument imports conserved stresses, the metric law, the pole and its universality. Deriving those from finite access, fixing all nonlinear self-couplings and explaining the matter spectrum remain separate tasks. No identification of an optimized boundary entropy with a physical clock was used.

[LightCone.lean](LightCone.lean) checks the displayed contraction reductions, positivity interval, rank-one blindness, angle and window arithmetic, selected recoil margins and related identities. It does not formalize the field representation, statistics or physical interpretation. [LightTest.py](LightTest.py) checks the null basis contractions, empirical interval and counterexamples with exact arithmetic. The [output](LightTest.txt) reports the normalized ratios.
