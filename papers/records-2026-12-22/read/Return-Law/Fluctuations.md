[All studies](../../ORDER.md) · [Original source](../../collection/Return-Law/Fluctuations.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# A detector that does not need two quantum fields to agree exactly

[Guide](README.md) · [Paired classical model](../Area-Detector/Lift.md) · [Original sign experiment](../Area-Detector/Records.md) · [Calculations](../../collection/Return-Law/fluctuations.py) · [Results](../../collection/Return-Law/fluctuations.txt)

**Question.** The preceding classical construction paired a scalar with the orbit component of a two-form. Can a quantum observer read the message when the two members fluctuate independently and the clock that keeps them together also fluctuates?

**Result for the quadratic fluctuation theory.** The independent differences do couple to the material clock. Their contribution to the linear response of a particular receiver cancels exactly. It reads a change in the sum of each pair using local field strengths. The change is measured between two intervals in which the classical signal is stationary at the receiver. This removes the first-order timing error too. Two separate finite-width meters can store the sign with probability of either error below $10^{-9}$ in the specified preparation. The calculation includes the wave sent out by one meter acting on the other. Section 7 finds a failure if these terminal probes are themselves used as quantum sources of gravity. The stationary pointer continuum has finite reading noise and finite kinetic energy but a divergent smeared momentum-flux variance. No difference field or conjugate momentum is set sharply to zero.

**A separate weakness remains.** With the original clock coefficient $k=1$, a necessary lower bound on the uncertainty of its absolute reading exceeds the timing tolerance in this experiment. A perturbative prediction for a well-timed physical switch at that value would be unreliable. We give a different, costly choice of coefficients for which the linear smoothed clock error and first-order change of the gravitational clock rate are both small. The geometry and the entire orbit-invariant matter sector of the paired example are treated to first order in fluctuations. Controlling the full higher-order quantum stress, nonlinear timing, the suspension of the meters and additional nonsymmetric degrees of freedom remains open.

## 1. Keep both members of the pair

Use [Lift §§1–3](../Area-Detector/Lift.md) before imposing the paired solution. Retain the marked glide, equal transverse metric factors, area gauge $t=R$, period $2\pi$ on the cover, and Neumann interval $x\in[0,\pi]$. This symmetry sector still makes the base trace vanish, so area time remains available. Work with real noncompact two-form variables in a fixed topological sector. Write $S$ for the three ordinary scalars, $c$ for the three coefficients of $dy\wedge dz$ in their two-form partners, and $\chi$ for the clock field. Put
$$
 X=(S+c)/2,\qquad d=(S-c)/2,\qquad H=\chi-\log t.
$$
Take $D a\cdot D b=a_t b_t-a_x b_x$, summing over field components as necessary. The matter action on this sector in area coordinates has density, up to a field-independent term and a time derivative,

```math
 \mathcal L=\frac{kt}{2}(D H)^2+
 \frac{\cosh H}{2}\big[(D X)^2+(D d)^2\big]
 -\sinh H\,D X\cdot D d .
```

This follows by inserting $S=X+d,c=X-d$ into the two weights $e^{-H}/4,e^H/4$. The overall longitudinal conformal factor cancels. The gravitational equations still determine its change from the matter stress.

Use the classical solution $H=d=0$, $X=M$ with

```math
 M=(sV/\sqrt2,sV/\sqrt2,t),\qquad
 V=\tfrac12\int_{x-(t-1)}^{x+(t-1)}g(z)\,dz ,
```

where $s=\pm1$, $q=1$ and $g=128(1+\cos(4\pi x))$ on $[0,1/4]$, zero to $\pi$, extended evenly and periodically. This is the sign launch of [Room §3](../Area-Detector/Room.md). It has $\int_0^\pi g=32$ and $\int_0^\pi g^2=6144$. The reference component $Q$ of $M$ is $t$. Its fluctuations will be kept too.

With $X=M+u$ the quadratic part is exactly

```math
 \mathcal L_2=\tfrac12(Du)^2+\tfrac12(Dd)^2+
 \tfrac{kt}{2}(DH)^2-H\,D M\cdot D d+\tfrac14 H^2(D M)^2 . \tag{1}
```

Consequently the sum perturbations $u$ are free massless fields. Only the differences and material clock interact in the other block. This separation follows from exchange of the two partners combined with $H\mapsto-H$ after dropping the clock boundary term. It need not hold beyond quadratic order. For instance $`-H\,D u\cdot D d`$ occurs at cubic order. The full classical matter energy is positive. The quadratic perturbation energy about a moving solution need not be positive.

Use $\hbar=1$. Put $`\varphi=\sqrt{kt}\,H`$, $\ell=(kt)^{-1/2}$ and $r=1/(2t)$. Remove the clock boundary term from this change of variables. The canonical momenta are
$$
 p_u=u_t,\qquad p_d=d_t-\ell M_t\varphi,\qquad p_\varphi=\varphi_t.
$$
Prepare **all seven** perturbation coordinates and their canonical momenta independently in the following sense. Use real Neumann functions $e_0=1/\sqrt\pi,\ e_n=\sqrt{2/\pi}\cos(nx)$ and independent centered pure Gaussian modes with variances $1/(2\omega_n),\omega_n/2$, $\omega_n=\max(1,n)$, and zero symmetrized coordinate–momentum covariance. This specifies a Gaussian state of the canonical algebra at $t=1$. The velocity $d_t$ has correlations with the clock even at launch. The canonical state is the same for the two signs. The displacement of $X$ momentum is in the sum channel, as in the symplectic restriction of Lift. Access to prepare it across the marked source orbits is supplied. The receivers do not need to measure an absolute two-form potential.

## 2. The clock and its reaction on the metric

For $v=(\varphi,d)$, write $\Box=\partial_t^2-\partial_x^2$. The equations from (1) are

```math
 \begin{aligned}
 \Box\varphi+[r^2-\ell^2(DM)^2/2]\varphi+
   \ell(M_t\cdot d_t-M_x\cdot d_x)&=0,\\
 \Box d-\ell(M_t\varphi_t-M_x\varphi_x)+r\ell M_t\varphi&=0 .
 \end{aligned} \tag{2}
```

The time-derivative mixing is skew. The principal characteristics coincide with the original wave cone. For each finite $k>0$ these are linear equations with bounded coefficients on a finite interval. Energy estimates as below and approximation by smooth data define causal evolution for energy data. The reflected equations preserve evenness. Conservation of the canonical symplectic pairing follows by varying (1) twice, or by direct differentiation and integration by parts. We use the resulting linear pullbacks of smeared readings to the initial canonical algebra. This procedure does not require a claim about a unitary on an unreduced gravity Hilbert space.

Let $\bar\sigma$ be the ordinary Einstein log conformal factor of Lift and $K$ its gravitational coefficient. At first order the constraints give

```math
 2K\,\delta\bar\sigma_t=M_t\cdot u_t+M_x\cdot u_x+k H_t,\qquad
 2K\,\delta\bar\sigma_x=M_t\cdot u_x+M_x\cdot u_t+k H_x .
```

The direct terms in $d$ and the two opposite kinetic weights cancel. The indirect effect is through the fluctuating clock. These equations are compatible because $M,u$ are free and the mixed derivatives of $H$ agree. In particular, using $\langle\cdot\rangle_x$ for spatial averaging,

```math
 \langle\delta\bar\sigma(t)-\delta\bar\sigma(1)\rangle_x
 =\frac{t-1}{2K\pi}J+\frac{k}{2K}\langle H(t)-H(1)\rangle_x ,
 \quad
 J=\int_0^\pi [s g\,p_{u,+}(1)+p_{u,Q}(1)]\,dx ,
 \tag{3}
```

where $u_+=(u_Y+u_Z)/\sqrt2$. The cross energy giving $J$ is conserved. Its standard deviation is below 151 since $\sum_n\omega_n g_n^2\le\sqrt{6144(6144+32768\pi^2)}<45100$ and $`\mathrm{Var}\,J=(\sum_n\omega_n g_n^2+\pi)/2`$. The mean launch stress is even in the sign. The two linear metric laws also agree, by reversing the $Y,Z$ components in both partners, leaving the reference and clock unchanged. Equation (3) describes the change of a spatial mean. It does not give instantaneous access to that mean or a bound on the exponential of a point field.

## 3. One obstruction and one sufficient regime for a material time reading

**An exact direction of uncertainty.** The family $H=\epsilon,\ S=e^{\epsilon/2}M,\ c=e^{-\epsilon/2}M$ solves the full reduced equations for constant $\epsilon$. Differentiating at zero gives $H=1,\ d=M/2,\ u=0$ as a solution of (1). In the initial canonical variables this direction has
$$
 \delta\varphi=\sqrt k,\quad \delta p_\varphi=\sqrt k/2,\quad
 \delta d=M(1)/2,\quad\delta p_d=-M_t(1)/2.
$$
For any real spatial test $f$ of integral one the induced change of $H(t,f)$ is exactly one at every time. The canonical generator $P$ of this displacement has $[H(t,f),P]=i$. Its variance is bounded using the preparation of §1,

```math
 \mathrm{Var}\,P\le\tfrac12\left(\frac{5k\pi}4+
             \frac{6144+2\pi}{4}\right).
```

Indeed its coefficients multiply $p_\varphi,-\varphi,p_d,-d$ in the order just displayed. The only nonconstant coefficient multiplies $d$ and $1/\omega_n\le1$. Thus $`\mathrm{sd}\,H(t,f)\ge1/(2\mathrm{sd}\,P)`$. At $k=1$ this is greater than 0.018. The linear error in inferring area time from $e^\chi$ at $t=4.95$ therefore has standard deviation greater than 0.089. Its Gaussian probability to lie within 0.05 of zero is below 0.45 even by the peak-density bound. This excludes precise **absolute** timing of that type in that preparation. A difference between two clock readings can remove this particular constant error. The argument does not fix the error of every possible clock.

**A sufficient upper bound with a stiffer clock.** For a final clock test at time $`t_*\le5`$, propagate (2) backwards with zero final coordinates and final velocity $(f,0)$, $`\|f\|_2=1`$. Put $`E^2=\|v_t\|_2^2+\|v_x\|_2^2`$, $A=257/\sqrt k$. The sum $|M_t|^2+|M_x|^2\le256^2+1$ follows from the two travelling copies of $g$. Multiplying (2) by $v_t$, the skew part drops out, and the spatial derivative term costs at most $A E^2/(2\sqrt t)$. The remaining matrix has norm at most
$$
 b(t)=1/(4t^2)+A^2/(2t)+A/(2t^{3/2}).
$$
Since $`\|v(t)\|_2\le(t_*-t)\sup_{t\le u\le t_*}E(u)`$, the integral inequality for this running supremum gives
$$
 \sup E\le e^I,\qquad
 I=\int_1^5\left[\frac A{2\sqrt t}+(5-t)b(t)\right]dt
  =\frac{4-\log 5}{4}+A(5-\sqrt5)+\frac{A^2}2(5\log5-4).
$$
To bound the initial symplectic pairing, the momentum of the propagated test differs from its velocity by at most $`A\|v(1)\|_2`$. For the displacement term use $`\sum\omega_n|v_n|^2\le\|v_x\|_2^2+\|v\|_2^2`$. Combining both terms before bounding the derivatives gives for any real test

```math
 \mathrm{sd}\,H(t_*,f)\le\frac{C\|f\|_2}{\sqrt{k t_*}},\qquad
 C=e^I\sqrt{\frac{(1+4A)^2+16}{2}}. \tag{4}
```

The estimate uses the full spectrum and controls the zero mode. It becomes very loose at small $k$.

For $k=10^8$, $C<5.8$. Each receiver weight of §4 has $`\|f\|_2^2=15/2`$. Throughout $`1\le t_*\le5`$, $`\mathrm{sd}(t_*H(t_*,f))<0.0036`$. At any one time a linear absolute timing error above 0.03 in magnitude has probability below $1.4\cdot10^{-15}$ by the Gaussian tail at eight standard deviations. This is a marginal statement. It is not a simultaneous probability for the history of noncommuting readings, a first-passage estimate or control of a local exponential of the unsmeared quantum field.

At the same $k$, the uniform spatial average of $H$ has standard deviation below 0.00033. Choose $K=10^{10}$ to allow for the increased gravitational cost. Equation (3) then gives a standard deviation below $3.4\cdot10^{-6}$ for the averaged first-order log change. The classical contribution of the matter, including the clock, is
$$
 \frac{(3072/\pi+1/2)(t-1)+(k/2)\log t}{2K}<0.00403 .
$$
This is a change of coefficients from $k=1,K=10^6$. It increases the reference resources considerably. The first-order estimates do not bound the higher-order renormalized source.

## 4. Use two quiet parts of the same history

Return to the sign. Write $t_a=2.95$, $t_b=4.95$, $\epsilon=0.01$ and $r_b=7/(6+t_b)=140/219$. Define a unit-integral nonnegative temporal shape $p$ supported on $[-\epsilon,\epsilon]$ and a switch
$$
 L'(t)=p(t-t_a)-p(t-t_b),\qquad L(1)=0.
$$
Take a box for the numerical example. A smoother normalized shape with the same support also works. Define the three-component vector $b=(1,-r_b,0)/\sqrt2$, $\alpha=b^Tb=(1+r_b^2)/2<0.705$. Use the same two intervals and the same $f_j$ of [Records §2](../Area-Detector/Records.md), each of width $w=1/5$ with $f_j=(1-\cos(2\pi z/w))/w$ in the distance $z$ from its left edge. They lie in $[\pi-1/2,\pi]$.

The signal of interest is the change

```math
 R_j=\int L(t)\,b^T X_t(t,f_j)\,dt .
```

A detector can couple to the velocity of $S$ and the three-form component $\partial_t c$ with equal coefficients since $X_t=(S_t+c_t)/2$. This needs the orbit normalization and the orientation of the marked transverse plane. The coefficient of the form is a field strength. No absolute value of $c$ is required. This replaces the older scalar-only reading. Using just $S=X+d$ would retain noise in $d$.

Both switches occur in quiet intervals. In the first, $V=0$, since $t_a+\epsilon<1+\pi-3/4$. In the second, $V=64$, since $t_b-\epsilon>1+\pi+3/4$. Thus $b^TM_t=b^TM_x=0$ throughout both ramps at the two sites. The mean reading is exactly $`s\,32(1-r_b)`$, with magnitude above 11.54. If the switch is timed by $L(e^\chi)$, the linear change in the classical reading is $\int t H L' b^TM_t$ and vanishes. This argument can first be made with smooth classical perturbations. The coefficient multiplying the quantum distribution is identically zero, so no product of two fluctuating fields is used. The coefficient $r_b$ is set once by the intended clock setting, not recalculated from the noisy value. Both matter timing noise and unpaired fluctuations therefore drop out of this linear reading. This cancellation does not certify the nonlinear switch at the original $k=1$.

For one free component of $u$, the variance of the two-time increment averaged with $p$ is bounded by
$$
 V_f\le\frac{2}{\pi}+\sum_{n\ge1}|f_n|^2\frac{1-\cos(2n)}{n}<3.28 .
$$
The first term uses the zero-mode momentum and the duration 2. The temporal average multiplies each remaining term by $|\widehat p(n)|^2\le1$. For the bound set $`d_*=2/13`$, use Parseval and $|f_n|^2\le 2/\pi$ to get

```math
 V_f\le 2/\pi+d_*(15/2-1/\pi)+
  (2/\pi)\sum_{n=1}^{12}\left[(1-\cos(2n))/n-d_*\right]_+ .
```

The [rational checks](../../collection/Return-Law/fluctuations.py) bound the cosines by Taylor intervals. The field part of either reading has variance at most $\alpha V_f$. The two weightings in different regions are compatible observables. For each spatial mode they use the same time quadrature, multiplied by different real numbers. The individual samples at early and late times need not commute. Measuring those separately could give a different answer.

## 5. Two local quantum meters with their mutual influence included

A change between two times should not be treated as two copies of a classical random variable. Here is one measurement model which realizes a single change observable and accounts for its disturbance. Supply a continuum of independent canonical coordinates $q_j(x),P_j(x)$ in each marked interval. The matter law of these terminal probes is additional. In area coordinates add
$$
 \sum_j\int_{I_j}\left[P_j q_{j,t}-\frac{P_j^2}{2}
                     +P_j L(e^\chi)b^T X_t\right]dx
$$
to the instantaneous Lagrangian. A scalar switch, one momentum **per point** and a velocity coupling are essential to this choice. Set the mean $P_j=0$ and initial mean $q_j=0$. The classical pointer moves in response to the prescribed mean. The only extra quadratic term involving the clock would be $P_j t H L' b^T M_t$, which vanishes by §4. Thus (2) is unchanged. This construction does not require equal clock and difference fluctuations or independent errors on two successive field measurements.

Write $P$ for the two local momenta extended by zero. They are conserved. Up to the classical drive and the other unaltered sectors, the wave and pointer Hamiltonian is
$$
 \tfrac12\int\left[|\Pi_X-L bP|^2+|X_x|^2+P^2\right]dx .
$$
The equations give $q_{j,t}=P_j-L b^T X_t$ and

```math
 X=X_{\rm free}-\int_1^t G_{t-v} bP L'(v)\,dv ,
 \qquad G_\tau=\sin(\tau\sqrt{-\partial_x^2})/\sqrt{-\partial_x^2},
```

with Neumann propagation and the continuous value $\tau$ at zero frequency. The correction propagates at the original characteristic speed. There is no requirement that the two meter histories be spacelike separated. Use the final quadrature

```math
 T_j=\int_{I_j} f_j(x)[4P_j(x)-q_j(5,x)]\,dx .
```

The drift correction uses the known elapsed area time. This is one quadrature, not separate sharp measurements of $P_j$ and $q_j$. Its spatial parts commute and may be compared later. Substitution and integration by parts give

```math
 T_j=R_{j,\rm free}-q_j(1,f_j)
  +\alpha\int \rho_j(y)P(y)\,dy,\qquad
 \rho_j=\int_{v<t} L'(t)L'(v)\,G_{t-v}f_j\,dv\,dt .
```

The kernel of the last operator before application to $f_j$ is symmetric in the spatial arguments. The two final observables commute, also directly from this expression and the compatible field changes of §4. The last term is the backreaction of both meters.

For $x,y$ in the two boxes, for a source time on the first ramp and a reading on the last ramp, the kernel of $G$ equals one. Both the direct and the once-reflected path at $\pi$ contribute $1/2$ and no other image can arrive. Their contribution to $\rho_j$ is $-1$. On a single ramp $`0\le G_\tau f_j\le \tau\|f_j\|_\infty\le0.2`$ by the positive reflected integral. The two triangular time domains have total weight one. Consequently $-1\le\rho_j\le-0.8$ in both boxes.

In each interval use normalized Neumann modes for a Gaussian pointer state independent of the other meter and the wave. Take zero initial symmetrized cross covariance and momentum variances
$$
 a_0=5/2,\quad a_2=25/4,\quad a_n=0.01/(1+n^2)^2\quad(n\ne0,2),
$$
with conjugate variances $1/(4a_n)$. Only modes zero and two enter $q_j(1,f_j)$, giving variance $(1/a_0+1/(2a_2))/(4w)=0.6$. In either box the constant projection of $\rho_j$ has squared norm at most $w$, and all higher components together have squared norm at most $w/25$ by subtracting $-1$. The added momentum variance per box before the factor $\alpha^2$ is at most $w(a_0+a_2/25)=0.55$. Therefore the total extra variance per reading is below $0.6+2\alpha^2(0.55)<1.15$. The initial variables of a single meter do not commute. Only their symmetrized covariance enters the variance of its linear quadrature.

The construction is well-defined as a linear quantum experiment. Each final quadrature is a Gaussian observable with finite initial test norm in the product representation. Pointer momenta are square integrable almost surely since $\sum a_n<\infty$. The wave displacement has finite energy by the next estimate. For each such momentum configuration one can equivalently solve the forced oscillators with a Weyl displacement. A useful definition avoiding products at a point integrates $LP X_t$ by parts in time, giving the ordinary linear drive $-L'P X$ and the endpoint term $LP X$. The field smeared in space against square-integrable $P$ has finite variance, and the causal phase is bounded by the time integral of $`\|G_\tau\|\|P\|_2^2 |L'(t)L'(v)|`$. The direct integral of these unitary evolutions gives the stated limit from spatial cutoff. Smooth test functions of the pointer coordinates, including $f_j$, lie in the Gaussian translation domain. There is no claim of finite pointwise coordinate variance.

Each $T_j$ is normal with total variance below $1.15+3.28\alpha$. The mean magnitude in standard-deviation units exceeds 6.18. Thus
$$
 \boxed{\Pr(\text{either wrong sign})\le
 \frac{2e^{-6.18^2/2}}{6.18\sqrt{2\pi}}<10^{-9}.}
$$
The union bound does not require independence between sites. The bound applies in the Gaussian fluctuation experiment with the stated meters. The interacting nonlinear theory needs a separate calculation.

## 6. What was paid for and what remains

By the wave energy estimate the additional free wave energy at each time for fixed $P$ is at most $`\alpha\|P\|_2^2(\int |L'|)^2/2=2\alpha\|P\|_2^2`$. Mean cross terms with the free fields vanish by independence and zero momentum mean. The initial meter kinetic energy is $`\mathbb E\|P\|_2^2/2`$. Their sum is below 34 units since $`\mathbb E\|P\|_2^2=2\sum a_n<17.54`$. The primary coherent launch costs 3072 units. This is the cost in reduced variables, including the extra radiation caused by the readout. It excludes assembling two boxes and the comparison electronics.

For the first-order **wave stress** in (3), the source $-bPL'$ acts where $b^TM_t=b^TM_x=0$. It therefore changes neither the cross energy $J$ nor compatibility of the spatial and temporal gravity equations. The local fluctuation $u$ in the constraints must still include the response to the meters. One can also examine the interior of a fixed probe region using the covariant base density

```math
 -P\,\nabla R\cdot[\nabla q+L(e^\chi)b^T\nabla X]
       +\tfrac12 P^2(\nabla R)^2 .
```

On shell $q_t+L b^T X_t=P$. The probe's direct base energy and longitudinal pressure vanish in this description and its flux is $P(q_x+L b^T X_x)$. On the reference pulse $q_x+L b^T M_x=0$, since its time derivative is $L' b^T M_x=0$ and the initial mean is zero. The direct flux therefore has no term of first order either. This first-order interior check does not give a positive-energy gravitational model for the supports. Indeed at second order the flux can be nonzero even where this particular probe stress has zero energy. The pointer Hamiltonian cost and a four-dimensional matter energy condition are different questions.

The [numerical diagnostic](../../collection/Return-Law/fluctuations.txt) propagates a backward clock test on a cosine grid for (2), keeping the three coupled components including the reference difference. The independent sum channel and the uncoupled antisymmetric signal direction are omitted only in that diagnostic. At $k=1$ the mode truncations disagree severely, even on the response to the exact constant shift of §3. They cannot provide an estimate of the actual clock variance there. The lower bound uses no truncation. At the two larger $k$ values the mode sums approach the exact shift derivative and the large-$`k`$ estimates are compatible with (4). The script separately evaluates both impulse edges and all meter reactions using a uniform ramp profile. Neither discretization is needed for the analytic error bound.

The calculation lifts the sharp classical pairing restriction at the level of the full quadratic action on the specified symmetry sector. Exact cancellation at first order need not survive a noisy trigger sampling a nonstationary wave at higher order. In particular, establishing an error bound after renormalizing the nonlinear clock and pair interactions, keeping the gravitational effect of the meter's full stress, and admitting perturbations that break the symmetry remain open. No measurements of an actual apparatus have been used.

## 7. A stronger obstruction when the terminal meters themselves must gravitate

There is an ultraviolet failure in the particular stationary pointer continuum of §5. This matters if one tries to elevate its interior stress formula in §6 to a quantum source for the metric. It does **not** affect the finite Gaussian response calculation.

At launch the switch is off. Consider one box and the proposed quadratic flux $`\tfrac12\{P,q_x\}`$, with spatial smearing $\sin(\pi z/w)$ on that box. Use the same pure product oscillators as §5. With $b_n$ a launch annihilator one may write
$$
 P_n=\sqrt{a_n}(b_n+b_n^\dagger),\qquad
 q_n=\frac{i}{2\sqrt{a_n}}(b_n-b_n^\dagger).
$$
For normalized Neumann modes $e_n$ in the box, $n,m\ge1$,

```math
 \int_0^w\sin(\pi z/w)e_n(z)e_m'(z)\,dz
 =-\frac{m\pi}{2w}\,(\delta_{n,m-1}-\delta_{n,m+1}) .
```

Consequently the coefficient creating the normalized pair $n,n+1$ from the reference vacuum is
$$
 \frac{i\pi}{4w}
 \left[(n+1)\sqrt{\frac{a_n}{a_{n+1}}}
       -n\sqrt{\frac{a_{n+1}}{a_n}}\right].
$$
The bracket tends to 5 for our large-$`n`$ choice. The pair vectors are mutually orthogonal. Even the variance of this spatially smeared stress diverges. Subtracting an expectation can only alter the vacuum component. Matter and clock fluctuations in the independent factors cannot cancel these two-pointer excitations at launch.

**No replacement of the variances in this diagonal pure product class suffices.** Finite pointer kinetic energy requires $\sum a_n<\infty$, hence $a_{n+1}\le a_n$ for infinitely many $n$. On that subsequence the bracket is at least one. The argument also works for a smooth real test strictly inside the box with nonzero first sine coefficient. In place of the Kronecker identity use the sine coefficients of the test. The difference-frequency term is the displayed bracket times the first coefficient. The extra sum-frequency term has the coefficient at $2n+1$ multiplying the sum of the same two positive quantities, up to a common normalization. The ratio of their sum to their difference is at most $2n+1$ along the decreasing subsequence. Rapid decay of the test's sine coefficients leaves the obstruction intact.

Even a nonnegative smooth temporal average wholly before activation cannot fix this flux. There $q(t)=q(1)+(t-1)P$, and the extra $P P_x$ term is a spatial derivative of $P^2/2$ with finite smeared variance because the momentum covariance is trace class. This rules out the finite-variance source in this preparation and in the stated class of alternatives. It does not rule out a different canonical matter law, other states or a weaker operator interpretation. It provides a concrete reason to seek a propagating meter with a different high-frequency ground state.

One other distinction identifies the next correction on the carrier side. Without the probes, the **exact classical** equations give
$$
 \Box S=D H\cdot D S,\qquad\Box c=-D H\cdot D c,\qquad
 \Box X=D H\cdot D d,\qquad \Box d=D H\cdot D X .
$$
The first force on the sum omitted from the linearized treatment is a product of the clock gradient and the difference gradient. In one spatial dimension it combines derivatives travelling in opposite directions. Two purely co-propagating classical waves give zero in this term. A quantum product at coincident points still requires its own definition and estimates. The cancellation proved in §4 removes only the linear correction.
