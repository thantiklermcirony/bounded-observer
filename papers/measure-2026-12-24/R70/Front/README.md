# Can the clocks themselves have a strict signal front?

**R70 · Daniel John Murray · Bounded Observer programme**  
[Earlier contact](../../R69/Contact/README.md) · [Homogeneous gravity](../../R69/Stress/README.md) · [Age experiment](../../R68/Ages/README.md) · [Calculation](check.py) · [Output](results.txt) · [Lean](Front.lean) · [Compiler](Lean-log.txt)

Even with the interaction removed, the positive square-root evolution used for the clocks in R69 has a spatial tail at arbitrarily early times. Bounded group velocity does not prevent this. There is a way to keep the free clock signal while obtaining a strict front. It changes what must be present in the wave.

**Conditional result.** Replace the two free dispersions by local two-component first-order equations, retaining the periodic launch packet, two mass offsets and a homogeneous metric sourced by the new wave. At the first central crossing the complex clock coherence differs from the unit phase of the cold reference ages by less than $4.35\times10^{-13}$ in norm. The combined projection weight outside the two positive branches lies between $2.5274\times10^{-17}$ and $2.5280\times10^{-17}$ throughout the trip. Both frequency signs are kept. Projecting one away at each time would invalidate the front argument.

This is a free propagation and state-distinguishability result. It does not supply an interacting, positive-energy theory of matter. The relative-coordinate contact of R69 is removed, including its pointer. The final comparison assumes access to both excitation outcomes with calibrated local phases.

## 1. An explicit failure before the clocks meet

On a unit circle with $a=1$ write $q=-i\partial_\xi$ and $T_m=\sqrt{m^2+q^2}$. Although every mode has speed magnitude $|q|/\sqrt{m^2+q^2}<1$, a compact scalar packet spreads outside the light cone. Consider the relative operator $H=T_1+T_2$, a smaller-mass demonstration of the same issue. Put

```math
 g_d(\xi)=\sqrt{8/(5d)}\cos^3(\pi\xi/(2d))\,\mathbf1_{|\xi|\le d},
 \quad f=g_{1/16},\qquad b=f(\xi-1/4).
```

Their supports are separated by $1/8$. The scalar identity $`\sqrt z=(2\sqrt\pi)^{-1}\int_0^\infty(1-e^{-tz})t^{-3/2}\,dt`$ follows by integration by parts. Applying it mode by mode and using disjoint supports yields

```math
 -\langle b,T_m f\rangle=
 \frac1{2\sqrt\pi}\int_0^\infty e^{-m^2t}t^{-3/2}
                       \langle b,e^{t\partial_\xi^2} f\rangle\,dt>0 .
```

The circle heat kernel is the sum over translates of $(4\pi t)^{-1/2}e^{-\xi^2/(4t)}$, as verified by its Fourier coefficients. Keep just the central image and the heat times $1/32\le t\le1/16$ in the $m=1$ term. Distances in that image are at most $3/8$. A lower bound for $-\langle b,Hf\rangle$ is $`16\|f\|_1^2\exp(-1/16-9/8)/(4\pi)`$.

The norm of the remainder after the linear term in $e^{-isH}f$ is at most $`s^2\|H^2 f\|/2`$, with $`\|H^2 f\|\le2(5+2\|f''\|)`$ by the mode inequality $(x+y)^2\le2(x^2+y^2)$. At $s=10^{-6}$ the [enclosed lower bound](results.txt) on the remote test amplitude exceeds $2.41\times10^{-8}$, even though a relative front of speed two could have travelled only $2\times10^{-6}$. This is a property of scalar position amplitudes. It does not by itself construct a faster-than-light communication protocol in a field theory.

There is a general obstruction at all masses on a static circle. If the positive-frequency solution vanished on an open spatial arc during any open time interval, its pairing with every test function in the arc would vanish there. Each pairing is bounded analytic in the lower time half-plane and continuous up to the real axis by summability of the paired Fourier coefficients. Reflection across that zero boundary segment and the identity theorem make it zero at all times. Time-averaging against each frequency isolates the corresponding $n,-n$ eigenspace because the positive energies increase strictly with $|n|$. Its trigonometric polynomial then vanishes on the arc, hence everywhere. A nonzero packet cannot satisfy this condition. The same argument works for a single projected positive Dirac band. It does not assume a large tail.

## 2. Give each carrier a local equation

Use units and the homogeneous metric of [Stress](../../R69/Stress/README.md) with $s=t/L$, $\alpha=\log a$, $\beta=\log b$ and $A=\alpha'$, $B=\beta'$. The two positions $x_i$ have period one. The spinor norm uses comoving volume after absorbing the homogeneous volume factor. For a carrier of mass parameter $m$ choose

```math
 i\partial_s\psi=(-i a^{-1}X\partial_x+mZ)\psi,
 \quad X=\begin{pmatrix}0&1\\1&0\end{pmatrix},\quad
 Y=\begin{pmatrix}0&-i\\i&0\end{pmatrix},\quad
 Z=\begin{pmatrix}1&0\\0&-1\end{pmatrix}.
```

These matrices act on propagation components, separately from the two-level excitation of each carrier. The mass operator is diagonal in its own carrier's excitation basis. Use the sum of the two generators on distinct position and spin factors. On a prescribed metric each carrier propagates independently.

The density $\rho_\psi=\psi^\dagger\psi$ and current $J=\psi^\dagger X\psi/a$ obey $\partial_s\rho_\psi+\partial_x J=0$, $|J|\le\rho_\psi/a$. For a packet initially supported on an arc, move both ends outward at speed $1/a$. The derivative of the probability outside the growing arc is bounded above by zero by the endpoint flux inequality. Nonnegativity and the zero initial exterior probability prove exact support up to the first wrap. On the cover this statement extends to all times with periodic images. It also applies to a compact change of initial data on a common prescribed metric.

For two coordinates, integrate over the spectator coordinate for each separate front. In the zero-total-momentum sector $\xi=x_1-x_2$ the current is $\psi^\dagger(X_1-X_2)\psi/a$, so the relative front travels at most $2/a$. This does not permit either individual carrier to exceed the light speed. The homogeneous source treats the centre as uniform, so its packet is compact **in separation only**. For compact absolute launch on a prescribed background one may instead multiply separate local envelopes. That changes the total momentum distribution and the source estimates below would need rechecking.

**A compact launch has a cost.** On the static circle, if a nonzero compact Dirac launch had only the positive frequency band, its scalar positive evolution would have to preserve an open exterior arc for a short interval by the flux estimate. Section 1 forbids this. Quantitatively the scalar evolution applied to that same spinor agrees with the Dirac evolution on the positive band. On the complement their difference has operator norm at most two. Thus any scalar test amplitude $r$ outside the Dirac cone forces at least $|r|^2/4$ negative-band weight in that preparation. For a pair use the complement of the joint positive band. This argument concerns the full static spectrum, with no interaction.

The exact front is a statement about matter evolution for a given scale history, including each history produced by our homogeneous source. Homogeneous feedback cannot decide how a localized change to the stress propagates gravitationally. Comparing different initial data that induce different homogeneous metrics is not a causal domain-of-dependence proof for full gravity.

## 3. Compact launch without projecting away a frequency sign

Take $P=2^{34}$, $d=1/128$, offsets $\Delta=5$, signs $\sigma_1=1,\sigma_2=-1$, and reference masses $r_i=iP$ for $i=1,2$. Use labels $j=\pm1$ for the two locations of the shared excitation. For carrier $i$ set $m_{ij}=r_i+\sigma_i j\Delta$, physical momentum $u_i=\sigma_i q/a$ and $E_{ij}=\sqrt{m_{ij}^2+u_i^2}$. The paired momentum $q=2\pi n$ is discrete. Define the real rotation $R(\theta)=\exp(-iY\theta/2)$, $\theta_{ij}=\arctan(u_i/m_{ij})$. The two-level generator is $E_{ij}R(\theta_{ij})ZR(\theta_{ij})^\dagger$.

At launch use the same upper central spinor $R(\arctan(\sigma_i P/r_i))|0\rangle$ for both excitation alternatives. Tensor the two spinors with $e^{iP\xi}g_d(\xi)$ and the symmetric shared excitation. This envelope vanishes near the chart seam, so the state is periodic even though $P$ is not a lattice momentum. There is no nonlocal momentum filter. An initially entangled excitation is an input. A manuscript claiming autonomous preparation would have to account for the source of that entanglement.

Use the Fourier probabilities of the packet as the distribution of $q$. Differentiation on the circle gives

```math
 \mathbb E q=P,\qquad
 \sigma=\|q-P\|_{L^2}=\frac{3\pi}{2d\sqrt5},\qquad
 F=\|q-P\|_{L^4}=\frac{\sqrt3\pi}{2d}.
```

The fourth moment follows from the norm of the second derivative of the envelope. The initial state is close to a positive branch yet has the negative components needed by compact preparation.

## 4. A uniform bound on branch mixing

For $0\le s\le1$ use $`0\le A\le A_*=0.009`$, $`|A'|\le C_*=0.00026`$. We justify these bounds for the coupled source below. Write $b_i=r_i-\Delta$. In the rotating basis, propagation with the two dynamical phases removed has an off-diagonal generator of norm $|\theta'|/2$, with oscillatory factors $`\exp(\pm2i\int E\,ds)`$. We have

```math
 |\theta'|\le A_*/2,\quad
 |\theta''|\le(C_*+A_*^2)/2,\quad |E'/E|\le A_* .
```

Indeed $\theta'=-A\sin\theta\cos\theta$. In the integral equation for the residual unitary, integrate the oscillatory factors by parts dividing by $\pm2iE$. The two boundary terms cost at most $`A_*/(4b_i)`$. Differentiating the coefficient, the denominator and the remaining unitary costs at most $`(C_*+2A_*^2)/(8b_i)+A_*^2/(32b_i)`$ in one time unit. The off-diagonal matrix with the divided phases has norm given by one entry. This controls operator norm without a sum over modes. Thus the exact propagator differs from the dynamically phased instantaneous transport by at most

```math
 \lambda_i=\frac{A_*/4+(C_*+2A_*^2)/8+A_*^2/32}{b_i}.
```

The half-angle difference from the common central spinor at any fixed time is at most $(|q-P|+\Delta)/(2b_i)$ by the derivatives of $\arctan(u/m)$. In particular the actual instantaneous lower-branch amplitude is bounded by

```math
 r^-_i(q)=\frac{|q-P|+\Delta}{2b_i}+\lambda_i .
```

Writing $`l_{pi}=\|r^-_i\|_p`$ with the triangle bound using $\sigma$ or $F$, the union of the two negative-branch probabilities is at most $\sum_i l_{2i}^2<8.0\times10^{-17}$. For comparison, the norm distance to the scalar wave multiplied by both common instantaneous central spinors is bounded by $\sum_i[(\sigma+\Delta)/b_i+\lambda_i]<2.4\times10^{-8}$. The estimates are uniform in the time interval. There is no claim that the first-quantized generator is bounded below.

### How small is the lower branch in the actual launch?

The earlier bound used only rough angles. For this specific packet a two-sided estimate is possible. At launch let $c=\cos(\theta_{ij}(0)-\theta_{ic}(0))$, where the subscript $c$ denotes the central spinor. By the determinant of the two planar energy vectors, the lower probability for a mode is
$
 \frac{1-c}{2}=
 \frac{r_i^2(q-P-\sigma_i j\Delta/i)^2}
 {2(1+c)\,(r_i^2+P^2)\,E_{ij}(0)^2}.
$
The displayed quotient is used on the central band $|q-P|\le b=10^6$. There $c\ge1-((b+\Delta)/b_i)^2/2$, and we enclose $E_{ij}(0)^2$ between $(r_i\pm\Delta)^2+(P\pm b)^2$. The mean of the shifted squared momentum is exactly $\sigma^2+(\Delta/i)^2$. Its part outside the band is at most $T=(1+\Delta/b)^2 F^4/b^2$, using the fourth moment. The earlier angle estimate bounds the missing probability by $T/(4b_i^2)$ at launch.

Take square roots of the lower and upper launch probabilities, subtract or add $\lambda_i$, then square again. This step transports branch amplitudes, so it remains valid at every time up to $s=1$ on the stated metric box. At fixed mode and excitation label the two spins have product evolution. The weight in both lower factors is at most $l_{41}^2l_{42}^2$ by Cauchy–Schwarz. Subtract that possible overlap in the lower union bound to obtain the interval in the opening statement. The number is specific to the selected preparation. It is not a lower bound for arbitrary clocks.

## 5. What survives when spin and position are not read?

Let $Z_D=\langle\Psi_-,\Psi_+\rangle$ be the overlap of the two normalized conditional waves, including their propagation components. For scalar energies on the same metric write $`\Omega(q)=\int_0^s\sum_i(E_{i+}-E_{i-})\,dr`$ and $Z_{\rm sc}=\mathbb E e^{-i\Omega(q)}$.

An important improvement over bounding the vector norm is available for the overlap. Remove the positive dynamical phase from the adiabatically transported spinor and compare with the common instantaneous central spinor. Let the absolute half-angle discrepancies at the two ends be $c_0,c_s$. The component orthogonal to the common spinor has magnitude at most $c_0+c_s$. Its parallel coefficient differs from one by at most $(c_0+c_s)^2/2$, from the cosine product and the sine product carrying the negative-branch phase. This uses a continuous real eigenbasis. Taking the inner product of the two alternatives, then telescoping over carriers and adding the exact transport errors, gives
$$
 |Z_D-Z_{\rm sc}|\le\sum_i
 \left[2((\sigma+\Delta)/b_i)^2+2\lambda_i\right].
$$
There is no term linear in the small spin mismatch.

Define $M_k=\sum_i b_i^{-k}$. The central proper ages are $`U_i(s)=\int_0^s r_i/h(r_i,P)\,dr`$, where $h(m,q)=\sqrt{m^2+q^2/a^2}$. A centred mass difference gives $|\Omega(P)-2\Delta(U_1-U_2)|\le\Delta^3 M_2$. Also $|\partial_q\Omega|\le2\Delta M_1$, $|\partial_q^2\Omega|\le4\Delta M_2$. These follow from $|\partial_m^3 h|\le3/m^2$, $|\partial_m\partial_q h|\le1/m$ and $|\partial_m\partial_q^2 h|\le2/m^2$. Taylor-expand the **complex exponential** at $P$. The linear term vanishes by $\mathbb E q=P$. Hence
$$
 |Z_{\rm sc}-e^{-2i\Delta(U_1-U_2)}|
 \le \Delta^3 M_2+\frac{\sigma^2}{2}\left[4\Delta M_2+(2\Delta M_1)^2\right].
$$

## 6. Coupling the free spinor wave back to the homogeneous geometry

As in [Stress](../../R69/Stress/README.md), use the expectation of the actual generator for the density and its negative log-scale derivative for the longitudinal pressure. For a single mode write $(x,y,z)=(\langle X\rangle,\langle Y\rangle,\langle Z\rangle)$, $H=mz+ux$, $K=ux$. Direct differentiation gives
$$
 H'=-AK,\qquad y'=2mx-2uz,\qquad
 K-\frac{u^2}{E}=\frac{u^2}{E^2}(H-E)+\frac{mu}{2E^2}y'.
$$
The pressure can have a term linear in the negative amplitude. The last identity makes it a derivative with a small integrated effect. This avoids replacing the stress by the positive dispersion by assumption.

Use $D=2^{-14}$, $V=ab^2$, $\rho=D\mathbb E\sum_i H_i/(PV)$, $p=D\mathbb E\sum_i K_i/(PV)$, transverse pressure zero and the R69 expanding homogeneous equations. The expectation includes equal weights of the two excitation labels. Each mode has zero total spatial momentum. Spin evolution conserves mode probabilities, so the initial second and fourth moments suffice throughout. The prescribed-metric propagators are finite-dimensional unitary matrices mode by mode. A difference between two log-scale histories changes each spinor by at most a constant times $|q|$ times their integrated difference. The finite second moment then gives locally Lipschitz expectation estimates and local existence by iteration of the integrated metric equations.

At launch the average generator and pressure are **exactly** their cold reference values. Each initial spin is aligned with the central positive eigenvector, the opposite offsets average to zero and $\mathbb E q=P$. This fixes the same initial metric and directional rates as the cold trajectory.

Here are absolute errors before dividing by $P$, at the actual metric:
$$
 B_0=(\sigma^2+\Delta^2)/P,\qquad
 B_-=\sum_i 2(r_i+\Delta+P+\sigma)l_{4i}^2.
$$
The positive energy error compared with the central masses and momenta is at most $B_0$, and the corresponding positive pressure error at most $9B_0$. The first-order Taylor terms cancel in the ensemble. The Hessian norm of $h$ is at most $1/m$ and that of $u^2/h$ is at most $9/m$, by differentiating the product and using $a\ge1$. The error from $H-E$ is bounded by $B_-$ using $|H-E|=2E|\psi_-|^2$ and Cauchy–Schwarz. For instantaneous pressure the off-diagonal contribution in the energy basis is at most $\sum_i2(P+\sigma)l_{2i}$. Together the normalized residuals are below $10^{-6}$.

Bootstrap $0\le\alpha,\beta\le0.01$, $`0\le A,B\le A_*`$ and $`|A'|,|B'|\le C_*`$. The estimated sources give $\rho>p>0$. Each directional rate is bounded above by its initial value plus $2.5D$, below by the initial value times $`\exp(-3A_*)`$, and the absolute derivative below $`\max(3A_*^2,2.5D)`$. These close the strict inequalities in the [interval check](results.txt). The volume and rate bounds continue the solution through $s=1$.

For the gravity comparison integrate the pressure torque term with coefficient $mu/(2E^2 V)$. Its absolute value is at most $1/4$ and the absolute derivative at most $`4A_*/4`$, since $|u'|=A|u|$ and $`V'/V\le3A_*`$. The initial $y$ is zero. At all later times $`|y|\le2r^-_i(q)`$ since the instantaneous rotation preserves $Y$. Integration by parts bounds the torque contribution in any interval from launch by $`\sum_i l_{2i}(1+4A_*)/2`$. Thus a common bound on the **integrated** source errors, with the volume factor included and before multiplying by $D$, is

```math
 \varepsilon=\frac{9B_0+B_-+\sum_i l_{2i}(1+4A_*)/2}{P}.
```

The comparison of the two directional rate equations with the cold solution now gives a supremum difference in both rates and log scales at most
$$
 G=\frac{D\varepsilon}{1-0.06-10D}<1.83\times10^{-19}.
$$
Indeed the initial difference vanishes, the quadratic rate terms cost at most $0.06G$, and the central source evaluated on the two different metrics costs at most $10DG$, by the [same derivative bounds](../../R69/Stress/README.md). Only the signed integrated residual is needed in these equations.

## 7. The retained signal and its price

Define the central crossing by $`\int_0^s v(a(r))\,dr=1`$ as in R69. The velocity exceeds 1.13 throughout this interval. Each central age rate changes by at most $G$ on a shared time slice, and the crossing shifts by at most $3G$. At the respective crossings the additional phase error is below $50G$. Combining Sections 5 and 6 bounds the error in the complex coherence compared with the cold central phase by less than **$4.35\times10^{-13}$**. This compares two exact model quantities. The [printed cold trajectory](results.txt) is a floating-point illustration with fewer digits.

Separate local measurements in the symmetric excitation basis, compared later by a conventional signal, give the probability of unequal signs $`(1-\mathrm{Re}\,Z_D)/2`$, approximately **0.5280465** at that reference event. Each single-carrier result is a fair coin. No information is available from one marginal alone. The readout assumes matched phase references and a specified interrogation slice. The continuously active R69 gate and the cost of implementing these measurements are outside this estimate.

The strict matter front comes with a real cost. Both signs of the frequency spectrum are used. The first-quantized generator is unbounded below and the small negative weight is only certified for this prepared free example. The expectation source is positive on the calculated history. It is not a positive-energy many-body vacuum or a theory of local gravitational backreaction. A relativistic field description must distinguish local observables from single-particle position projections. Replacing the dispersion also leaves the separate question of how an interaction is transmitted between two positions.

[Lean](Front.lean) proves the flux and exterior-probability implications, spin algebra, work and pressure identities, and scalar bounds. The front continuity equation, analytic obstruction, operator comparison and existence estimates are written arguments. [The calculation](check.py) uses interval arithmetic for the constants. Direct Fourier propagation at small masses and 15 time-dependent spinor tests are diagnostics. A finite Fourier grid alone could never prove an exact spatial front.
