[All studies](../../ORDER.md) · [Original source](../../collection/Clock-Tail/Centre.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# A decision made at one place

[Guide](README.md) · [Self-consistent expansion](Scale.md) · [Classical equations](Curvature.md) · [Earlier distributed meters](../Quantum-Trace/Cells.md)

Previously the working clock's energy transfer was visible on a large surrounding shell. Here both clocks, both probe values and the memory meet at **one comoving point**. The propagating fields do the collection.

**Existence result in the homogeneous quantum model.** For each positive failure tolerance there are positive finite choices of expansion scale, signal band, spatial cutoff, field normalization and radius such that the same register identifies both signs and which instrument operated, for either design and every signal in the band. The guarantee is for one inspection anywhere from harmonic time 3 to 4. An initially calibrated second field, the metric model, the apparatus location, the gates and a prepared memory are supplied. Existence does not give practical resource sizes.

## 1. Use a point receiver

Choose $y=0$ on the initial comoving grid. In the **design calculation** use a unit point measure at the origin instead of the output weight $h$. This changes the switch in both instruments. [Bound, section 2](../Autonomous-Reader/Bound.md) only needs the backwards kernel of that measure in the interaction windows. Every source there is strictly timelike to the receiver. The point kernel there is a smooth massive tail. All estimates obtained by averaging uniform bounds still apply. The inverse iteration gives a smooth switch, and the flat frozen probe response is exactly $x$ at this point. The bounds in [Price, section 3](../Autonomous-Reader/Price.md) apply unchanged. Quantum readout uses only finite modes.

The two masses are $1/2,2/3$ with their respective switch functions. Set $0.9b\le |x|\le b$ with $b>0$. At the point, using normalized fields, take
$$
 M_i=-216\pi\chi_i,\qquad C=T,\qquad
 D_H=-40\pi(T-S)/H^2,\qquad B=D_H-0.00465 M_1^2.
$$
These operators commute as functions of equal-time field positions. The device knows $H$ and the band $b$, but not the individual input, probe mass or expected bit values.

## 2. Compare along the actual expanding geometry

For each solution of [Scale](Scale.md), freeze only its **actual scale-factor history for the comparison**, and evolve the fields without the register. The state comparison uses the same history on both sides. Substituting a second solution of the nonlinear Friedmann problem into a unitary difference formula would be invalid. Equation (3) of Scale already controls the stress with the register included.

Consider first the classical continuum solution on this history. The passive clock equals $\tau$ exactly. The quantity $(T-S)/x^2$ obeys the inhomogeneous massless equation with the normalized source $J$ of [Curvature, equation (1)](Curvature.md). The compact source is entirely timelike to the centre over a fixed neighbourhood of time 3. The spatial periodic copies are out of reach through time 4. Uniform estimates in [Scale](Scale.md) give the flat frozen sources in the small expansion and small signal limit. The scale factor approaches one uniformly, with $a_{\sigma\sigma}/(aH^2)$ approaching $1/5$ by (4) there. The conformal wave formula gives

```math
 \frac{T-S}{H^2x^2}=\frac1{40\pi}\int J_0\,d\tau\,dy+o(1)
 =-\frac{E_0}{40\pi}+o(1) .
```

The direct light-cone term is absent. The first interior term is the convolution of two massless kernels with one insertion of $a_{\sigma\sigma}/a$, and higher terms are bounded by a convergent series starting at order $H^4$. This computation does not differentiate the curvature remainder. It is uniform on the central time neighbourhood. The probe ratio $M_i/x$ tends to one at time 3 and is close to one in a sufficiently short window by continuity. $T-\tau$ is uniformly $O(b^2)$ on the whole slab.

Choose spatial projection accuracy **after** fixing $H$ and the nonzero band. The classical Galerkin point values converge uniformly to the continuum values at the same metric. We may require absolute error arbitrarily small compared with $H^2b^2$ for both clocks. At fixed $N$ point evaluation costs at most $(2N+1)^{3/2}/48^{3/2}$ times the spatial $L^2$ error. Therefore by (3) in Scale the quantum comparison errors in the point fields tend to zero with $L$ at fixed $N$, uniformly in time. These assertions hold for each design and sign.

## 3. Specify the memory

Use a smooth step $r_d$ from zero at and below $-d$ to one at and above $d$, taking values between zero and one. Set

```math
 S_i=r_{b/2}(M_i)\ (i=1,2),\quad
 S_3=r_{10^{-6}b^2}\big(D_H-0.00465\,\mathrm{clip}_{2b}(M_1)^2\big).
```

Use smooth bounded clipping equal to its input on $[-1.5b,1.5b]$ and constant outside $[-2b,2b]$. This ensures globally bounded first derivatives. Let $P_j=(1-X_j)/2$ on the corresponding register bit, with $X_j$ the Pauli flip. Prepare $|000\rangle$.

Choose a nonnegative smooth window $k$ of integral one supported in $(3-2d,3-d)$, for small positive $d$. Let $a_0$ be the homogeneous zero-signal solution at the chosen $H$ with two clocks. Prescribe the proper energy

```math
 W=\pi\,\frac{k(C)}{a_0(C)^3}\sum_{j=1}^3 S_j\otimes P_j. \tag{1}
```

Only the values of $a_0$ within the window are used. This fixed function compensates for the reference lapse. All inputs are at the same centre. For finite $N$ the operator and its configuration gradient are bounded as required in Scale. The passive field is free of the two probe switches, but it also feels the final memory interaction.

## 4. The error can be made arbitrarily small

The desired bits are $s_1=s_2=\mathbf1_{x>0}$ and $s_3=\mathbf1_{m=1/2}$. They enter the proof only. The comparison evolution has the unassisted quantum fields along the actual metric and a register driven by $\pi k(\tau)\sum s_j P_j$. Its final bit values are exact because $\exp(-i\pi P_j)=X_j$.

At the centre the limiting normalized discriminator $B/x^2$ at time 3 exceeds $0.004707-0.00465$ or is below $0.004514-0.00465$, respectively. These inequalities and the sign margins are strict. Choose $d$ so that they still leave room for the ramps across the write window in the flat limit. For example keep $|M_i/x-1|<0.001$ and $|D_H/x^2-E_0|<0.00002$ there. Then the absolute margin is above $0.00002 x^2>10^{-6} b^2$. This choice is possible by the uniform tail and probe limits, taking the parameters in the order specified in Scale.

Put $F(c)=k(c)/a_0(c)^3$ extended by zero. Let $\Phi_\tau$ be the comparison field state. Against any unit comparison register vector, the generator difference is bounded in norm by

```math
 3\pi\left[
 a^3\mathrm{Lip}(F)\|(C-\tau)\Phi_\tau\|
 +k(\tau)|a^3/a_0(\tau)^3-1|\right]
 +\pi k(\tau)\sum_j\|(S_j-s_j)\Phi_\tau\| . \tag{2}
```

This uses commutation of the field positions. The first term is small over the whole interval because $d$ is fixed before reducing $b$, increasing $N$ and increasing $L$. It includes all leakage outside the intended window. The second is small by metric convergence. In the last term the deterministic classical values are on the correct flat parts of the smooth ramps. At fixed $H,b$ these effects are globally Lipschitz with finite constants, so point rms convergence makes their contribution small. The pointwise estimates are uniform in the two hypotheses and the band.

By variation of constants the integral of (2) bounds the joint state distance. This uses the exact unitary with the memory as the propagator on the left. Thus the probability of any incorrect bit is bounded by the square of this integral. It can be made smaller than any fixed tolerance. At time 3 the field values can be inspected as well. For example the probability of either signed probe being in error by more than 1% of $|x|$ also tends to zero, by the fixed margins, the rms bound and the same state comparison.

## 5. Which conclusions depend on which limits?

At fixed $H>0$ the argument also works whenever the limiting small-signal homogeneous calculation at time 3 has strict margins for both signs and the comparison. In that case first choose $d$ using continuity at that $H$. The relevant comparison is to $a_0$. At fixed $H$, as $b$ tends to zero in the ordered regime, the Friedmann equation of Scale tends uniformly to
$$
 a_\tau/a=H\sqrt{(2+3a^4)/5}.
$$
This follows from the energy component bounds there. Ordinary continuous dependence gives $a\to a_0$ in $C^1$. The continuum fields divided by $x$ and clock difference divided by $x^2$ converge to the frozen calculation on $a_0$ by the same differentiated wave argument. No division by variable $H$ is needed in this version.

The extra clock has to be initialized alongside the first. The reference law and comoving location are specified. The phase gate is calibrated to the nominal background, and the large derivative as $H$ or $b$ decreases is paid for by the order of resource choices. The Fourier cutoff smears a point in canonical coordinates. We have removed the room-wide readout from the Hamiltonian, while strict causal support holds only for the comparison continuum waves. The scale-factor constraint itself still uses a spatial average. The result supplies no full quantum Einstein equation or cutoff removal at fixed resources.

### A fixed expansion interval for the limiting signs

We need both signed probe ratios to lie strictly between $0.5/0.9$ and 1.5, and the intended signed discriminator divided by $b^2$ to exceed $10^{-6}$ uniformly across the band in the limiting solution. [Finite](Finite.md) applies also with a unit point measure after recalculating the inverse. The bounds on $h$ there use positivity, support and normalization, and the retarded formula includes zero separation. For $`0<H\le1/7500`$ it gives $|M_1/x-1|\le28H$ in the limit and separation from 0.00465 by at least 0.00001 in the ratio. Multiplying by $0.9^2(1-28H)^2$ leaves more than the required margin.

For the second probe extend the force comparison of Finite §4 through time 1.5. Relative delay increase is at most $1.51H$ on this interval by integrating $(1-2Ht)^{-1}$. The absolute increase is at most $2.27H$. The kernel weight ratio differs from one by at most $10.6H$. Using the flat force and derivative bounds there, the maximum component error obeys

```math
 e(t)\le\int_0^t(t-s)(0.61e(s)+18H)\,ds
```

since $(1+10.6H)(0.6e+6.5(2.27H))+10.6H(0.216)+2H^2\le0.61e+18H$. This gives $e<24H$ by the hyperbolic cosine series. The flat signal is above $0.91$, so the relative signal error is below $27H$. For the late kernel the squared-delay growth is at most $9.03H$ in relative units, by the same average with $t+3\le4.5$. In the factor after extracting the squared mass, use absolute changes $4.52H$ for the delay and $7.8H$ for the potential. With the flat lower bound $1/2$ and $7.54H$ for the endpoint scale factor change this gives relative kernel error below $33H$. The absolute integral of the flat signed probe-two integrand is at most $1+2(1.09)(2.324)(0.135)/4.57<1.15$ by the cross bound in Price and positivity in the second window. Thus the second gain differs from one by at most $1.15(33+27+33(27)/7500)H<70H$ in the limit. This verifies the sign and clipping margins. The explicit range concerns the nominal expansion. The amplitude, cutoff and normalization choices remain existential.

## 6. A second design reads only which clock is ahead

[Turning](Turning.md) permits a different apparatus with no threshold using either analogue amplitude. Take initial passive slope $\sqrt2$. In Scale use $`E_*=3V`$ and $H^2=8\pi L^2\ell_P^2/R^2$. Run until time 8. The existence estimate now uses $a\le1.02$, $\widetilde a\le\exp(8H\sqrt{1.1(1.02)^6})<1.01$ for $H\le0.001$. The remaining energy comparisons hold with changed constants on this fixed interval. A radius-48 period does not return a disturbance to the centre during the experiment.

In the ordered regime $H\downarrow0$, $b^2/H\to0$, the continuum fields along the actual scale-factor history obey the cubic formula of Turning. To see the extra order, choose projection and quantum errors in the **normalized energy components** to be $o(H)$, possible at fixed $H,b$ before decreasing them. Then (2) of Scale gives
$$
 a_{\sigma\sigma}/(aH^2)=\tfrac12(1-a^{-4})+O(b^2)+o(H)
 =2H\sigma+o(H).
$$
Here $a=1+H\sigma+O(H^2+Hb^2)+o(H^2)$ follows from (1) of Scale. The massless two-cone convolution has midpoint time $(\sigma_o+\sigma_e)/2$. Dividing the resulting difference by $H^3x^2$ yields (1) of Turning, uniformly during the late window. For the actual point readings choose the spatial error and the quantum comparison rms errors $o(H^3 b^2)$. No Taylor expansion of a quantum metric is invoked.

Use two fixed, nonnegative smooth functions $k_1,k_2$ of integral one with supports respectively just before 3 and inside $(6.5,7.5)$. Let

```math
 W=\pi k_1(T)(S_1P_1+S_2P_2)
   +\pi k_2(T)\,r_{10^{-5}H^3 b^2}(T-S/\sqrt2)P_3 .
```

Use the sign effects of §3 and take the early window narrow enough for the two sign margins. No reference lapse correction is needed in this limiting version since $a^3\to1$. The limiting normalized difference has magnitude above $0.001$ after allowing small errors, so the dimensional inequality $0.001(0.9)^2/(8\pi)>10^{-5}$ leaves room for the final ramp. By the same unitary comparison (2), the early signs and late decision are written with arbitrarily high probability at finite choices of the resources and can be inspected once between 7.5 and 8.

**Readout cost.** The sign rule itself only needs the order of the two readings. The comparison precision must be chosen in advance, and its required scale now shrinks cubically with expansion. The synchronized preparation of two clocks is a substantial assumption. The device and background change when the passive slope is changed. This does not convert a single measurement into two settings of the same world.
