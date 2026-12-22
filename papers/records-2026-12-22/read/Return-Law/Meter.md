[All studies](../../ORDER.md) · [Original source](../../collection/Return-Law/Meter.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# A propagating meter that retains a sign after full return

[Guide](README.md) · [Stationary meter failure](Fluctuations.md) · [Earlier geometry](../Area-Detector/Room.md) · [Checks](../../collection/Return-Law/meter.py) · [Results](../../collection/Return-Law/meter.txt)

**Result.** The stationary probes of [Fluctuations §7](Fluctuations.md) run into an infinite momentum-flux variance in a specified class of finite-energy states. Here the receiving field propagates. Its own stress enters the metric constraints. A single area-dependent coupling writes a sign, returns exactly to the original constitutive law and leaves a record in the receiver alone. A late local time filter reads it without using the incident field. The spatially smeared **total** momentum flux has finite variance throughout the experiment, including while writing.

This uses a different reduced material law. There is no claim that the stationary probes have acquired a full gravitational completion. We impose the geometry of [Room](../Area-Detector/Room.md) before quantization and do not identify this calculation with the full paired four-dimensional theory.

## 1. A continuous local write with no hidden common switch

Use the same marked Neumann interval $0\le x\le\pi$, area clock $t=R\ge1$, base metric $e^{2\sigma}(-dt^2+dx^2)$ and gravitational coefficient $K>0$. The fields are the input $X$ and a separate propagating meter $q$. In the covariant base action replace the matter terms by
$$
 -\tfrac12|\nabla X|^2-\tfrac12|\nabla q+l(R)\nabla X|^2 .
$$
The norm uses the base metric. In area time put
$$
 l(t)=\tfrac15\sin^4[\pi(t-1)/8]\quad (1\le t\le9),\qquad l=0\quad\text{otherwise}.
$$
Each point samples the local area. No spatial average appears in the interaction. A constitutive law that depends on area is an assumption. The term $`l\,dX`$ is inside a derivative pairing and $dl\wedge dX$ need not vanish, so redefining $q$ to $q+l X$ does not remove the interaction.

For $\phi=(X,q)^T$ the matrix is $M=T^T T$ with $`T=\left(\begin{smallmatrix}1&0\\l&1\end{smallmatrix}\right)`$. The normalized area derivative is orthogonally equivalent to $`t\left(\begin{smallmatrix}0&l'\\l'&0\end{smallmatrix}\right)`$. Since $`|l'|\le3\sqrt3\,\pi/160<0.103`$, its norm is below one. This proves the classical dominant energy condition for arbitrary gradients by [Transfer §1](../Area-Detector/Transfer.md). Both fields have the same null cone. In the area gauge
$$
 P=q_t+l X_t,\quad p=X_t+lP,\qquad
 E=\tfrac12\big[(p-lP)^2+P^2+X_x^2+(q_x+lX_x)^2\big],
 \qquad J=p X_x+P q_x .
$$
The canonical wave equations give $P_t=\partial_x(q_x+lX_x)$ and $p_t=\partial_x[X_x+l(q_x+lX_x)]$. They imply $J_t=E_x$. Both contributions enter $\sigma_t=E/(2K)-1/(4t)$ and $\sigma_x=J/(2K)$. Dropping the field $q$ or treating it as a test with zero stress would change these equations.

The classical evolution is regular on every finite interval by the linear wave estimates below and becomes free after 9. For smooth data the reconstructed classical solution is future causally geodesically complete. Indeed $\sigma_t-|\sigma_x|\ge-1/(4t)$ by the sum of squares. The geodesic estimate in [Lift §5](../Area-Detector/Lift.md) then applies. These claims concern the reduced symmetry branch.

## 2. An exact record, independent of the outgoing signal

Let subscript 0 denote the coefficient of $1/\sqrt\pi$. By the Neumann conditions, $p_0,P_0$ are conserved. Solving the two velocity equations gives, at any $t\ge9$,

```math
 q_0(t)=q_0(1)+(t-1+J_2)P_0-I p_0,\qquad
 I=\int_1^9 l\,dt=3/5,\qquad J_2=\int_1^9 l^2dt=7/80 .
```

The coupling returns, but the sign of the conserved incident momentum is now recorded as a displacement. The input and receiver commute initially. The later receiver depends on the initial input. This does not contradict the return theorem. The skew generator in the triangular frame points along one fixed rotation axis. Its signed integral vanishes and the **front** transport returns to the identity. The kinetic matrices themselves need not commute. The record comes from the longer history behind the front, in a different part of the spectrum.

Use the free launch Gaussian state from [Records §1](../Area-Detector/Records.md) independently for $X,q$ with $\hbar=1$. Translate only $p$ by $\pm g(x)$, where $g$ is the compact profile of [Room §3](../Area-Detector/Room.md) with adjustable integral $G$. Initial excess energy is $3G^2$. Neither $q$ nor $P$ changes at launch. The sign preparations coincide on the entire initial meter algebra. Causal propagation gives identical statistics outside the future of the launch region. Reversing both fields preserves all metric statistics in the quadratic reconstruction. The zero mode in the formula is used to prove a late-time result. There is no local access to the spatial average at launch.

## 3. Read with a local time filter

After the switch all nonzero spatial modes of $q$ have angular frequencies $1,2,\ldots$ in area time. Choose any smooth real spatial smearing $f$ of integral one supported inside the receiving region, and put

```math
 W_c=\frac{1}{2\pi}\int_{c-\pi}^{c+\pi}q(t,f)\,dt,\qquad c\ge9+\pi.
```

The integral exactly removes every nonconstant mode. This identity holds first at cutoff, then for the full smeared linear field. The time box may also be convolved with a narrow even smooth mollifier of integral one, moving its start later to stay beyond the switch. Thus $W_c=q_0(c)/\sqrt\pi$ regardless of region. It takes at least the light travel time around the cover. Separated records of this kind are correlated and cannot be counted as independent launches.

At any such late centre choose a second centre $c+d$, $d>0$. With $h_c=c-1+J_2$ use the single linear test
$$
 Z_c=(1+h_c/d)W_c-(h_c/d)W_{c+d}
     =\frac{q_0(1)-I p_0}{\sqrt\pi}.
$$
This removes the unknown free drift exactly. It is the spectral measurement of one spacetime smearing of the receiving field. Two separate projective readings of the two terms can disturb one another and need not give its law. The displayed test belongs to a finite spatial region over finite time. It acts only on the receiving field long after decoupling. A signed response relative to the prepared zero is assumed.

The sign of $-Z_c$ estimates the launch sign. The mean magnitude is $G I/\pi$ and the variance is $(1+I^2)/(2\pi)$. Even with one unit of extra independent output variance, at $G=40$ the mean exceeds 7.63 and the standard deviation is below 1.104. A Gaussian tail bound gives error below $4\cdot10^{-12}$ with Gaussian output noise. Nonzero modes and the incident field are not accessed in this computation. With $d=h_c$ the weights are exactly $2,-1$ for arbitrarily late $c$. The duration then grows with how long one waited. If $d$ is fixed instead, large weights amplify imperfect timing and read noise. There is no cost-independent claim for real electronics or for a perturbed spectrum.

A second choice is to use $W_{9+\pi}$ alone. Its variance including one unit of added read noise is
$$
 1+[1+I^2+(8+\pi+J_2)^2]/(2\pi).
$$
At $G=160$ the uncorrected mean magnitude is above 30.5 and the Gaussian error below $10^{-10}$. This choice needs no subtraction. It gives a finite-time record with a larger initial energy bill.

**Cost of a terminal decision.** A concrete finite-resolution instrument for $Z_c$ has operations $\sqrt{\Phi(\pm Z_c)}$ as in [Records §3](../Area-Detector/Records.md). On any final free slice $t_f$ its quadrature is $(q_0(t_f)-(t_f-1+J_2)P_0)/\sqrt\pi$. It commutes with all nonzero modes. The added expectation of free kinetic energy is bounded by $1/(8\pi)$, using the squared derivative estimate there. This is an abstract final operation on the global free zero mode. Its algebraic equality to a local spacetime test does not construct a causal local implementation of that operation. It also displaces the position, which a free zero mode does not charge in energy. Section 7 constructs a different instrument for the ideal timing case, including its radiation but requiring outside control.

## 4. What limits a shear write?

For this law, the normalized derivative test requires $|t l'|\le1$. If $l$ starts and ends at zero at $1,T$, then

```math
 |l(t)|\le\min\{\log t,\log(T/t)\},\qquad
 |I|\le(\sqrt T-1)^2 .
```

Integrate on the two sides of $t=\sqrt T$. The piecewise logarithmic tent attains the classical bound. Smooth paths with a little slack approach it, for instance by smoothing in log time inside the interval. Norm bounds on second derivatives and on quantum noise need separate checking for any such sequence. Also $J_2\ge I^2/(T-1)$ by Cauchy–Schwarz.

For the drift-corrected test with added variance $v\ge0$ the Gaussian squared separation in standard-deviation units is
$$
 z^2=\frac{2G^2 I^2}{\pi(1+I^2+2\pi v)}
 \le\frac{2G^2}{\pi}\frac{(\sqrt T-1)^4}{1+(\sqrt T-1)^4+2\pi v}.
$$
This ceiling concerns this particular preparation and observable. It shows why one can have a large history-dependent displacement even with zero net front turn. At large coupling integral the noise of the incident momentum itself eventually dominates. No amount of repeating the same noiseless late quadrature removes that common uncertainty.

## 5. What happens at arbitrarily short wavelengths?

Let $Q$ be counterclockwise rotation, $L=Q(-l/2)T$, $H=L'L^{-1}$, $Z=L\phi$ and $V=H'+H^2$. A prime here denotes area time. Indeed

```math
 H=Q(-l/2)\begin{pmatrix}0&l'/2\\l'/2&0\end{pmatrix}Q(l/2).
```

The antisymmetric part of $T'T^{-1}$ is exactly cancelled. The wave equation is $Z_{tt}-Z_{xx}=VZ$. The leading front in $Z$ is unchanged, and $L$ starts and ends at the identity. Direct expansion of the stress gives
$$
 E=\tfrac12(|Z_t|^2+|Z_x|^2)+\tfrac12 Z^T V Z-\tfrac12\partial_t (Z^T H Z),
 \qquad J= Z_t^T Z_x-\tfrac12\partial_x(Z^T H Z).
$$
Symmetrize each product and subtract its expectation in the **evolved, undisplaced launch state** throughout, with a common mode cutoff. This is a reduced choice of finite part. It preserves $J_t=E_x$ at each cutoff since the matrix coefficient depends only on time. It does not identify the subtraction with a unique covariant prescription.

Here is a uniform estimate for the oscillators. The first three derivatives of $l$ are bounded in magnitude by $0.103,0.124,0.146$ respectively from the cosine expansion and the maximum in §1. The joins are $C^3$. With these bounds called $a,b,c$ one obtains

```math
 \|H\|\le a/2,\quad \|H'\|\le(b+a^2)/2,\quad
 \|H''\|\le(c+3ab+a^3)/2,\quad
 \|V\|<0.07,\quad \|V'\|<0.102.
```

For $n\ge1$ write the positive-frequency mode matrix, $u=t-1$, as
$$
 Z_n=(e^{-inu}\alpha_n+e^{inu}\beta_n)/\sqrt{2n},
 \qquad e^{-inu}\alpha_n'+e^{inu}\beta_n'=0,\quad
 \alpha_n(1)=\mathbf 1,\quad\beta_n(1)=0.
$$
The variation equation is $2in\beta_n'=V(e^{-2inu}\alpha_n+\beta_n)$. Thus $`\|\alpha_n\|+\|\beta_n\|\le e^{0.56/n}<1.76`$ by the integral inequality and both derivative norms are bounded by $`0.88\|V\|/n`$. First $`\|\beta_n\|<0.5/n`$. Integrate the oscillatory term once by parts, using $V(1)=0$ and $`\int\|V'\|\le0.816`$. Uniformly including during the switch,

```math
 \|\beta_n\|\le \frac1{2n^2}
 \left[\frac{0.07(1.76)+0.816(1.76)+0.56(0.07)(0.88)}{2}
                   +0.56(0.5)\right]<0.56/n^2 .
```

In particular the excess energy of nonconstant modes in the undisplaced state after the switch, **relative to the final free vacuum**, is at most $2(0.56)^2\sum_{n\ge1}n^{-3}<1$. The factor 2 counts the fields. This is a second comparison of states, independent of the Wick subtraction used for the metric. The zero momenta are unchanged. These estimates use the adapted canonical pair $Z,Z_t$ inside the switch and coincide with the original pair at both ends. They do not assert that arbitrary instantaneous changes of canonical coordinates are unitarily implementable in a fixed free representation.

For a smooth odd spatial test the pair-creation coefficients of the first term of $J$ are square summable. The two equal-frequency-sign contributions from modes $n,m\ge1$ have only spatial **sum** frequency after symmetrization, since the derivative on each time exponential gives exactly $\pm in$ and the matrix products transpose under interchange. Smooth tests suppress these terms faster than powers of $n+m$. The mixed signs can have difference frequency. Their bound for any fixed integer $j>0$ is

```math
 C_j\sqrt{nm}\,(n^{-2}+m^{-2})(1+|n-m|)^{-j}.
```

Its square is summable for large $j$, by summing first on each fixed diagonal. The same cancellation and bound apply to $(|Z_t|^2+|Z_x|^2)/2$ with an even test. Quadratic terms without derivatives are bounded instead by $C_j(1+|n-m|)^{-j}/\sqrt{nm}$. Move spatial derivatives to the weights. Integrate the total time derivative in $E$ as endpoints or transfer it to a time test. Terms with one zero index decay rapidly and the remaining zero block is finite on each bounded time interval. These estimates give norm convergence on the centered state, uniformly on compact time intervals for the integrated expressions. They also apply on finite occupation vectors since the number-preserving matrices grow at most as $\sqrt{nm}$ times rapid decay in $|n-m|$. The coherent profile has field in spatial $H^2$ and velocity in $H^1$ by the modewise energy estimate below, sufficient for the extra linear terms by Parseval.

Consequently spatially tested flux, integrated energy and the resulting spatially tested logarithmic metric change have finite second moments. A fixed-time energy measurement *during* writing is excluded from this argument. See [Metric §2](../Area-Detector/Metric.md) for the same domain estimates and the restrictions of solving the metric after reduction. In particular finite log variance does not imply control of an exponential of that observable.

For the classical displacement let $`\mathcal E=\int E\,dx`$. Differentiating and using the wave equation and the Neumann ends gives $|\mathcal E'|\le |l'|\mathcal E$, also mode by mode. Hence $\mathcal E\le e^{2/5}3G^2$. With our ordering the mean matter contribution to the **spatial mean** change of $\sigma$ from 1 to $t$ lies between zero and $(t-1)e^{2/5}3G^2/(2K\pi)$. The bound grows with storage time.

## 6. A test with clock error

Use the first normalized receiver profile of [Records §2](../Area-Detector/Records.md), with $\int f^2=7.5$. Choose weights $2,-1$ and $d=h_c$. Allow each centre and each half-width to slip by up to $\epsilon$, independently of the fields. Normalize each box by its actual duration, keeping the weights fixed, with $c\ge9+\pi+2\epsilon$. The residual zero-mode drift coefficient has magnitude at most $3\epsilon$. For every positive integer frequency, each box has gain
$$
 |\sin(n(\pi+\delta))/(n(\pi+\delta))|\le\epsilon/(\pi-\epsilon)
 \quad (|\delta|\le\epsilon<\pi).
$$
Set $A=3\epsilon/(\pi-\epsilon)$. The final free oscillations, the classical energy bound and Cauchy–Schwarz bound the unwanted mean by $`A G\sqrt{6e^{2/5}\,7.5}`$. The positive-mode noise variance is at most $`A^2(1.76)^2\,7.5/2`$ by the mode estimate above and independence across launch modes. Including one unit of independent Gaussian read noise yields

```math
 |\mu|\ge GI/\pi-A G\sqrt{6e^{2/5}\,7.5},\qquad
 v_{\rm tot}\le1+\frac{1+I^2+9\epsilon^2}{2\pi}
                  + A^2(1.76)^2\,7.5/2.
```

For $G=40$ and $\epsilon=0.003$ the lower bound is positive with the intended sign, the ratio exceeds 6.07, and the wrong sign probability is below $7\cdot10^{-10}$ by the one-sided Gaussian bound. Condition first on the clock errors, so no distribution of these bounded slips is required. This is an absolute timing tolerance in the assumed area coordinate. A bias in the weight ratio, a persistent fractional clock-rate error or a distortion of the free mode spectrum is outside this estimate.

## 7. A point receiver with a controlled drive

There is a local implementation in the reduced base for the ideal filter. It needs external control. Fix an interior point $`x_*`$ and denote by $k(t)$ the signed time kernel in §3 with weights $2,-1$. Couple one pointer with $[Y,P_Y]=i$ via $`P_Y k(t)q(t,x_*)`$ in the interaction picture. Use a Gaussian with variances $1,1/4$ and no covariance. This point coupling means a limit of spatial mode cutoffs in the integrated dynamics. It assumes a support at rest and ignores its own gravity.

At each cutoff the time-ordered exponential is

```math
 U=\exp[-iP_Y Q_k+iP_Y^2 F/2],\qquad
 Q_k=\int k(t)q(t,x_*)dt,\quad
 F=\int_{t>r}k(t)k(r)\,G(t-r)\,dt\,dr ,
```

where $`G(v)=v/\pi+\sum_{n\ge1}u_n(x_*)^2\sin(nv)/n`$ and $u_n(x)=\sqrt{2/\pi}\cos(nx)$. Indeed the commutator of the field pair for $t>r$ is $-iG(t-r)$ and all higher commutators vanish. Even part way through the measurement, $\int^t k(r)e^{inr}dr=O(1/n)$ uniformly by bounded variation. Thus the integrated field has square-summable displacement coefficients of order $n^{-3/2}$ and finite expected added field energy proportional to $\sum n^{-2}$. The phase series converges absolutely after the inner time integration by the same estimate. The unitary limit follows by continuity of displacements on finite oscillator vectors and dominated convergence in pointer momentum. The final nonzero-mode displacement vanishes exactly, so $Q_k=Z_c$ even with point sampling. This argument uses time integration before removing the spatial cutoff.

The final pointer position contains a known shear $-F P_Y$. Compensate by reading $Y+F P_Y$ at the end, or applying the inverse pointer phase. In the input state the resulting observable is $Y+Z_c$. Its sign has the error in §3. This Gaussian pointer followed by a sign decision realizes the same two effects as the square-root operations, with a different state change. The residual field kick is $-P_Y/\sqrt\pi$ in the meter zero momentum. Its mean energy cost is exactly $1/(8\pi)$, and the ideal filter has left all nonzero modes unexcited by the probe at the end. Launch excitations may still be present.

This is a driven measurement protocol. Even at finite cutoff a term linear in a free zero position and a conserved pointer momentum makes the instantaneous total Hamiltonian unbounded below during the drive. A positive autonomous source of the schedule, a stable positional reference and stress balance at the support are still needed for a closed gravitational measurement. In particular the stress estimates of §5 apply to evolution *without* this additional probe. The timing tolerance of §6 refers to the finite-width receiver profile, not to a noisy point probe.

## 8. A positive receiver at finite width

The instability in §7 can be removed if we permit a single instrument coordinate to couple to a whole receiving interval. This keeps the width and mode count separate. The field still has infinitely many modes. The single coordinate makes the apparatus spatially extended and idealized. It is **not** a causal model of the internal communication of the instrument.

Use the same $f$ as §6, $c=10+\pi$, $d=h_c$, $a=c-\pi$, $b=c+d+\pi$ and the exact boxes of §7. Here $b<29$ and $b-a<19$. In this section $Q=q(f)$, $Q_0(t)$ is its free evolution from $a$, and $Q_m(t)$ its actual evolution under the instrument. No zero-mode subscript is used for these two symbols. Let $P_Y$ be the conserved pointer momentum as before. During the interval take
$$
 H_{\rm tot}=H_{\rm free}+\frac{(P_Y+m k(t) Q)^2}{2m},\qquad m=10^{-5}.
$$
Both terms are nonnegative with the free oscillator vacuum energies removed. The free zero momenta keep their usual positive kinetic energies. The added square supplies the restoring term missing from the linear drive. Its cost before coupling is $1/(8m)=12{,}500$ for the pointer alone. This choice proves sufficiency, with no claim of minimum cost.

For each box segment the sum of the nonnegative closed quadratic forms defines a lower-bounded Hamiltonian. Their common form domain is dense, containing the finite oscillator states with Schwartz zero and pointer variables. For clarity, the continuum evolution can also be obtained by cutting off only the smearing in the interaction. Its mode coefficients converge in the free one-particle norm, including the velocities integrated over bounded times. In the free interaction picture $Q_0(t)$ is a sum of creation and annihilation operators with uniformly square-summable coefficients, counting the zero and pointer pairs as unit-frequency oscillators for this estimate. On sectors of at most $j$ particles the difference of two interaction polynomials has norm at most $C(j+2)$ times the omitted one-particle tail and the full interaction has norm at most $C(j+2)$. Both increase particle count by at most two. The ordered series on each finite vector converges uniformly for a sufficiently short interval by the simplex factorial bound. The same holds in reverse and with a fixed power of particle number in the estimate. Unitarity and subdivision give the strong limit through all boxes. Equivalently the cutoff Weyl evolutions converge by the linear equations below. On a constant segment the time-independent quadratic on finite vectors with finitely many occupied modes is essentially self-adjoint by the diagonal and pair estimates of [Metric §2](../Area-Detector/Metric.md) with the free diagonal frequencies and a bounded finite-rank one-particle perturbation. For that perturbation its commutator with the frequency cutoffs tends strongly to zero by boundedness on each sector. This identifies the generator with the form sum.

Define $G_f(v)=v/\pi+\sum_{n\ge1}f_n^2\sin(nv)/n$, $f_n=\int f u_n$. Its absolute value is below 14 over the experiment by Parseval. The retarded solution gives the exact feedback law

```math
 Q_m(t)= Q_0(t)-\int_a^t G_f(t-r)k(r)\big(P_Y+m k(r)Q_m(r)\big)\,dr .
```

In particular no assumption of independent back reaction is needed. The free pointer drift and its calculable shear can be removed by measuring the single final quadrature $Y(b)-[(b-a)/m-F_f]P_Y$ with $F_f$ as in §7 using $G_f$. Integrating $Y'=P_Y/m+k Q_m$ gives this observable in launch variables as

```math
 Y(a)+Z_c+\mathcal R,\qquad
 \mathcal R=-m\int_{a\le r<t\le b}k(t)G_f(t-r)k(r)^2 Q_m(r)\,dr\,dt .
```

The linear dynamics preserve Gaussian statistics. The correction may be correlated with the record. We use the triangle inequality throughout.

Write $`\|A\|_\psi=\sqrt{\langle A^\dagger A\rangle}`$ in either sign preparation with its independent pointer. For $G=40$, $`\sup_t\|Q_0(t)\|_\psi<360`$. Indeed the zero-mode mean is below 8 in magnitude and its deviation below 12 by §2. The nonconstant mean is at most $\sqrt{7.5\cdot6G^2e^{2/5}}<328$ by energy, and its deviation is at most $1.76\sqrt{7.5/2}<4$. With $\int |k|=3$, $\int k^2=5/(2\pi)<0.8$ and $`\|P_Y\|_\psi=1/2`$,

```math
 \sup_t\|Q_m(t)\|_\psi\le\frac{360+21}{1-14(0.8)m}<382,\qquad
 \|\mathcal R\|_\psi<3(14)(0.8)(382)m<0.129 .
```

The induced field excitation has finite energy too. For the retarded field alone the norm of the pair of velocity and spatial derivative is bounded by $`\|f\|_2\int|k|(\|P_Y\|_\psi+m|k|\|Q_m\|_\psi)\,dt`$ by the free energy propagator. Interference with the original field is finite by Cauchy–Schwarz on its finite free excitation energy, using annihilation operators for the nonconstant modes. The finite mode bounds are uniform.

The corrected reading has signed mean magnitude above $7.63-0.129$ and standard deviation below $1.104+0.129$. Its ratio exceeds 6.08 and the error is below $7\cdot10^{-10}$. This calculation uses exact times. It does not combine two separate error budgets from §§6 and 8. The price includes a large kinetic preparation and a large final calibration coefficient, $(b-a)/m-F_f$. An unaccounted error in that subtraction can overwhelm the signal. A positive quadratic Hamiltonian here solves the stability problem for a chosen extended instrument. Prescribing its switches, its internal response and its coupling to the metric still prevents interpreting this as a complete physical observer.
