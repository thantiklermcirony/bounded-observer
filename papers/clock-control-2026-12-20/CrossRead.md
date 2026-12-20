# Two ways of reading the same spherical disturbance

[Guide](What-the-Pulses-Measure.pdf) · [Conserved paths](Diamond.md) · [Echo](Radar.md) · [Reaction](Reciprocal.md) · [Source](MixedSignal.md) · [Proofs](Diamond.lean) · [Arithmetic](Diamond.py) · [Output](Diamond.txt)

A pulse sent out from a falling clock and a phase stored in three separate places can both respond to the same moving body. Do their answers still agree about the strength of the disturbance once the returning light and the supporting stresses are included?

**[P] A joint prediction in the specified model.** The early-minus-late phase slope per unit stored energy is **positive** for the positive source sign and nonzero scalar fraction. The falling clock's full round-trip time slope is **negative**. In the negligible radar recoil limit their ratio is between $-3.483$ and $-3.482$. The common prefactor from the loading and scalar fraction cancels. The bounded coefficients can still depend weakly on the fraction through the background and dynamics. At the pure Einstein endpoint both signals vanish, so there is no ratio.

Here and below the incident signal is linear in the material displacement of [MixedSignal](MixedSignal.md), with zero initial scalar disturbance. The phase is the mixed action coefficient at zero detector loading. The echo is a test-body derivative. We work with the same radial dynamics for each measurement. Neither experiment has been performed.

## 1. Follow the energy everywhere

Use the spherical equilibrium and prepared motion of MixedSignal. Work with Killing energy, the energy referred to the static background time at infinity. Let $x$ denote optical radius, with $dx/dr=e^{\Lambda-\nu}$, $x(0.66)=0.66$. Use the [three-step circuit](Diamond.md) with columns at $x=0.66+jd$. Fix $d=1/5$ and event times

$$
 t_j=0.56+j d,\qquad j=0,1,2,3.
$$

Each flight is a spherical radial light shell of Killing energy $D/2$. Each wait is a stationary thin shell of energy $D$. The active input has energy $2D$ per branch. Each launch, absorption or mixing operation is taken to act coherently across the shell. This is an ideal radial sector. A phase for a whole shell cannot be assigned to one local angular detector without additional physics.

Use the conventions of [Reciprocal](Reciprocal.md). On a flight of direction $\epsilon=\pm1$ at $r=r(t)$ use

```math
 LE\,dV=(D/2)\delta_{r(t)},\quad
 J=\epsilon E,\quad P=E,\quad Q=0,\qquad
 \dot r=\epsilon e^{\nu-\Lambda}.
```

This solves both conservation laws (1) there on the open leg, equivalently propagation of radial null dust. For a wait use $`LE\,dV=D\delta_r`$, $P=J=0$ and

$$
 2Q=E\frac{r(\nu'+s')}{1+rs'} .
$$

This tangential pressure precisely holds the shell at fixed radius. It is small and positive. For a kinetic realization on the static background one can distribute massive particles uniformly over circular orbits in all tangential directions with squared local speed $2Q/E$. The radial geodesic equation for lapse $e^{\nu+s}$ and physical radius $re^s$ gives that speed by taking the ratio of their logarithmic derivatives. This is a realization of the stationary stress only. Reversible loading of the distribution is an extra requirement.

At a vertex the local incoming and outgoing energies differ from the Killing energies by the **same** factor $e^{-\nu-s}$. The two opposite momenta cancel. Thus the distributional endpoint terms of energy and radial momentum in (1) vanish, and the tangential momentum is zero on both sides. Positive stress histories are glued without negative energy or a stationary mirror taking an omitted impulse. At the final mixer compare paths to the same output. The common input and output segments cancel in the difference.

The signed history has support at $x$ between $0.46$ and $0.86$ for duration $0.60$. The common incoming and outgoing paths reach $0.26$ and $1.06$ and stay outside the material body throughout this circuit. The actual radii of the flanks differ from $0.46,0.86$ by less than $k=10^{-32}$ from the bound on $dx/dr$ in [RadialEnergy](RadialEnergy.md). The experiment moves the compensating energy over a finite distance. It respects the small-cell obstruction in [Sealed](Sealed.md).

## 2. Evaluate the full reciprocal coupling

Use (5) of Reciprocal on the signed stress A minus B. Radial light has zero **local** coefficient. Its energy still enters the cumulative term in that equation. Each wait has local weight given by (6) there, within $kD$ of $-D$. The mean and the reaction use the same coupling. We do not add a port to a solved gravitational field.

Write $b=\sqrt\sigma$ and $\beta=b\beta_N$, with $\sigma$ the scalar fraction of weak attraction. At positive fraction the scalar perturbation is $f=b(g+e)$ by [MixedSignal, section 3](MixedSignal.md). The sign is $z=\pm1$. The four waits at the centre, inner flank and outer flank give the leading coefficient

```math
 \begin{aligned}
 M_0=z\bigg[&\int_{t_0}^{t_1}g(t,0.66)\,dt
          +\int_{t_2}^{t_3}g(t,0.66)\,dt\\
          &-\int_{t_1}^{t_2}[g(t,0.46)+g(t,0.86)]\,dt\bigg].
 \end{aligned} \tag{1}
```

For the comparison solution the signed primitive $`z\int_0^t g(s,r)\,ds`$ is zero before $t-r=-0.05$. After $t-r=0.05$ it is $A\sin(2\pi(t-r))/r$ with $`A=\sqrt\pi\,\mathrm{sinc}^6(\pi/60)/2`$. This follows from the radial retarded integral in MixedSignal. The free part from the changed initial condition has zero primitive at these endpoints. The relevant retarded times are $-0.1,0.1,0.3,0.5$. At the outer flank the retarded interval matches the centre's first one. At the inner flank it matches the last. Hence

$$
 M_0=A\left[\left(\frac1{0.66}-\frac1{0.86}\right)\sin(\pi/5)
  +\left(\frac1{0.46}-\frac1{0.66}\right)\sin(2\pi/5)\right]
 =0.7367642303\ldots .
$$

If the amplitude did not fall with distance, the two differences would vanish. [Diamond.py](Diamond.py) encloses this expression by rational bounds on $\pi$ and alternating series. It also integrates the initial-value source $3P+\Delta P/\Omega^2$ directly with two resolutions.

**Errors at positive fraction.** The estimate on $`e_I(t)=\int_0^t e\,dt`$ in MixedSignal holds at every upper endpoint $t\le5/4$. Each of eight endpoint evaluations has absolute error below $10^{-6}/\sqrt{4\pi\cdot0.45}<5\cdot10^{-7}$. The local mass corrections and replacing the actual radii in the comparison primitive cost less than $10^3 k$ together. The primitive and its radial derivative are bounded by 50 there directly from the sine formula, with the retarded times more than 0.04 from either edge of the front.

For the cumulative term the total variation of the signed energy is at most $4D$. Equation (7) and the preceding kinetic dual estimate in Reciprocal apply to the whole difference, including light. The kinetic norm of $g+e$ is below $2\cdot10^9$ at each time. This follows from the support and gradient estimate on $g$, and the kinetic error bound from the sine propagator in [Radar, section 3](Radar.md). Thus the normalized cumulative correction is below $0.60\cdot0.27 k\cdot2\cdot10^9$. We have allowed $5\cdot10^{-6}$ for all errors in (1).

With $\delta\Phi$ the action slope and the orientation as in Diamond,

```math
 \boxed{\frac{z\,\delta\Phi}{D\beta_N}=\sigma M,\qquad
               0.73675<M<0.73678.} \tag{2}
```

One factor $b$ comes from emission, the other from detection. At zero fraction there is neither an exterior spherical metric perturbation from the specified material motion nor a direct scalar coupling. The coefficient interval describes positive fractions. The experiment is sensitive to radial spreading. It is not a detector of a longitudinal plane profile at this order.

## 3. Test the ratios without dividing noisy numbers

Use the same signed material loading, with a common multiplicative scale, in separate experiments. Form slopes odd under reversing the sign, using calibrated outputs. Use the actual full round trip for the echo. Orient each reading to be positive for the same loading. The following intervals multiply one common scale $A_s\ge0$, which includes $\beta_N\sigma$. These are implications of the named model for the specified experiments.

| Reading | Input beyond the common source | Lower | Upper |
|---|---|---:|---:|
| $P$, early-minus-late phase divided by $D$ | Three stores and reciprocal stress | 0.73675 | 0.73678 |
| $R$, negative echo duration slope | [Radar](Radar.md), effective return 1.25, limit of zero recoil | 0.211569 | 0.211573 |
| $J$, summed momentum marks | [Reciprocal, section 5](Reciprocal.md), neutral pressure setting | 0.8740 | 0.8742 |

For $A_s>0$ this gives $`3.482<P/R<3.483`$, $`4.130<J/R<4.133`$ and $`0.8427<P/J<0.8431`$. The raw signed timing slope has the opposite sign. For a finite recoil speed up to 0.1 the second lower endpoint must fall to 0.17560 and the tight ratios involving $R$ no longer apply. The momentum marks use an extended pressure-bearing material which is allowed to move. Their weighted sum cancels the first-order displacement term. This is a different classical way to make the comparison. It requires reading and collecting local marks.

**[H] A common loading fits all three.** For data intervals $[l_i,h_i]$ and the positive coefficient intervals $[a_i,b_i]$ in the table, reject that common-scale description if

$$
 \max(0,\max_i l_i/b_i)>\min_i h_i/a_i . \tag{3}
$$

Indeed one scale meets the independent interval constraints exactly when the scaled intervals all intersect their corresponding data intervals. Uncertainties must cover gain, bias, source variation, collection, extrapolation to zero loading and departures from test motion. Include simultaneous statistical coverage. The interval condition is necessary for the full model. The coefficients could be dynamically correlated so passing it is insufficient. It admits zero if all three data intervals contain zero. Independent uncontrolled gains can defeat the test. The [checks](Diamond.py) include consistent, incompatible and unresolved synthetic cases. Radar gives a separate two-time test using a single receiver.

## 4. How costly is a binary read?

Add the Gaussian ground representation and a coherent source displacement in the positive quadratic radial theory. Assume the two prescribed histories, no other branch information, a calibrated reference phase, and a final ideal mixing of the pair and the store. In the overlap of the two branch evolutions the sign-dependent phase is the linear action on the displacement. The remaining commutator and common-drive phases are independent of the sign by linearity and the central commutator. Work with a common regularization of thin shells and subtract such phases before taking the limit. This does not establish an unregularized self-energy of a singular device.

From Reciprocal, section 4, the integrated standard deviation of the source difference, before multiplying by $\beta D$, is bounded by

$$
 \sqrt V\le
  \sum_{r\ \mathrm{in\ four\ waits}}\frac{(1+k)\sqrt{0.2}}{\sqrt{0.99\cdot4\pi r}}
 +0.11 k <0.64 .
$$

This adds standard deviations without assuming independent fluctuations. With $\lambda=D\beta_N=1.6$ the calibrated mean sign score at the nominal loading in the quadratic model is

$$
 S=\exp(-\lambda^2\sigma V/2)\sin(\lambda\sigma M).
$$

At $\sigma=1$ this exceeds 0.54. The pure scalar endpoint fails the [light comparison](LightTest.md). At the illustrative $\sigma=1/80000$ the score lies between 0.000014734 and 0.000014736. No lower bound away from zero is uniform in $\sigma$. The large-signal screen of [Reference](Reference.md) cannot resolve this entire family.

The construction removes the missing momentum from a pair of ideal paths and includes the supporting pressures and their effect on the linear field. It does not construct a causal material implementation of a shell-wide coherent exchange. [The separate collision model](Collision.md) uses a finite-range interaction with an extremely short spatial modulation and a different carrier space. Joining it to these histories would require constructing their occupancy transformations, the field response of the gates, path overlap, preparation, finite receiver loading, nonlinear errors and a record that persists. The three slopes and the binary scores are theoretical. They do not constitute evidence that a scalar force exists.
