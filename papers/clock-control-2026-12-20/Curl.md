# Which pulse shapes can local quantum registers reproduce?

[Illustrated guide](What-the-Sensor-Keeps.pdf) · [The wave experiment](Quiet.md) · [Idle constraints](QuietSpace.md) · [A tidal source](Tides.md) · [Limits with noise](Tolerance.md) · [Exact checks](Curl.py) · [Results](Curl.txt)

**Answer for a specified class of models.** Give the sender and receiver the same finite list of real pulse weights. A stationary device prepared from independent cells in bounded depth can reproduce the **effective observable’s** response, matching the proposed linear replies at all sufficiently separated times, while keeping the gradient and trace controls quiet, **if and only if the pulse weights sum to zero and their first time moment is zero**. A local quantum walk proves sufficiency for a device free to implement the combined reading directly. If the same pulse list must act on a fixed local raw sensor, section 7 excludes every nonzero list under the additional propagation bound. The result holds for all six spatial channels on arbitrarily large periodic grids with the hypotheses below.

For instance, reading a difference between two successive ticks still excludes these devices. Reading a difference of two successive differences admits an exact mimic of the driven response. Even that device fails the test with the drive off.

## 1. What is being classified

Let $s(z)=\sum_j s_j z^j$ be a nonzero real Laurent polynomial, fixed as box size grows. Use the same list at the two ends of the experiment. Time shifts of the entire list are immaterial. The effective free probe is the weighted sum of Heisenberg probes at those ticks. The question compares the response of that **effective probe** to a conjugate kick with the filtered target. Sections 1–6 allow the device to implement the combined observable directly, with different internal operations. Section 7 separately requires the same pulse list on an underlying raw sensor. For an applied classical tidal source the pulse centres must also be separated enough to remove the direct contributions in [Tides, section 4](Tides.md).

The comparison class consists of the following sequences of devices.

1. There are finite quantum systems on the cells of periodic cubes of unbounded side $L$. The stationary state has a purification from independent cells by a circuit of uniformly bounded radius $h$. Local auxiliary systems are allowed. The unfiltered microscopic operations need not reproduce the unfiltered target.
2. The six effective probes have uniformly bounded radius $r$ and norm at most $B$ after scalar shifts. All elementary gradient and local trace combinations have zero connected variance. Use the same unitary tick, conjugate kick and readout conventions as in [Quiet](Quiet.md). The exclusion does not use the propagation radius of the tick. The construction has a nearest-neighbour tick.
3. Demand the target derivatives for every translated input and readout at every positive lag above some fixed threshold, on each box. For necessity a single normalized pair of sine and cosine patterns at the lowest spatial frequency suffices if the available lags include the first peak used below. The origin average is allowed.

Write $\mathcal L$ for the positive graph Laplacian, with multiplier $\ell=4\sum_i\sin^2(k_i/2)$, and $C=I-\mathcal L/8$ for the scalar tick coefficient. At nonzero frequency put $\cos\theta=1-\ell/8$. With the spatial map $D$, trace reversal $\mathcal R$ and $`N=D^*\mathcal R D`$ of Quiet, the matched target at lag $n$ is

```math
 \chi_s(n,k)=\frac14 |s(e^{i\theta})|^2
                  \frac{\sin(n\theta)}{\sin\theta}\,N(k).
```

This follows by summing the unfiltered replies at $n+v-u$ with weights $s_u s_v$. The sine addition formula cancels terms odd in $v-u$. For a free commutator the formula extends to negative lags by antisymmetry with exchanged ports. Separated lags suffice throughout. The uniform mode is zero.

## 2. Why zero total weight alone is insufficient

Let $j_0$ be the order of the zero of $s$ at one, taking $j_0=0$ when $s(1)\ne0$. On axis 2 put $\kappa=2\pi/L$ and $m=2-2\cos\kappa$. For the 11-to-11 channel, $N_{11,11}=m^2/2$. Choose $n$ nearest $\pi/(2\theta)$. Then $\sin(n\theta)$ tends to one, $m\sim\kappa^2$, $\theta\sim\kappa/2$ and the target magnitude is asymptotic to a positive constant times $\kappa^{3+2j_0}$.

In a bounded preparation put $u=r+h$. By [Range, section 1](Range.md), the centred input applied to the initial product vector has a profile for each nonempty excitation string $\alpha$. Anchor the profile at an excited cell. Its 11 coefficients $a_\alpha(x)$ are supported within radius $u$ and obey
$$
 \sum_x x_2^j a_\alpha(x)=0,\qquad j=0,1,2 .
$$
Indeed on this cube each polynomial setting is a gradient plus a trace by [the explicit fields](QuietSpace.md). The elementary controls create zero vectors, so the identities hold for each profile separately. Take $L>2u+2$ to unwrap. The mean of the squared norms of the two complex exponential amplitudes, for the two signs of $\kappa$, is the sum of the cosine and sine variances $V_{\rm mode}$ with each pattern normalized by $\sqrt{L^3}$.

Subtract the quadratic Taylor polynomial of $e^{\pm i\kappa x_2}$ on each profile. The remainder has magnitude at most $|\kappa u|^3/6$. Cauchy–Schwarz over at most $(2u+1)^3$ positions and $\sum_{\alpha,x}|a_\alpha(x)|^2\le L^3 B^2$ give

```math
 |\chi(n,\kappa)|\le2V_{\rm mode}
 \le \frac{(2u+1)^3 B^2 u^6}{18}\,\kappa^6 .
```

The first inequality uses stationarity and applies to the sum of the two pattern derivatives at any lag. Thus $j_0=0$ and $j_0=1$ are both excluded. The waiting time matters. The second exclusion uses a lag growing with the box.

## 3. A local spatial map with the required zeros

Form $J=Df$ and set

```math
 Af=\tfrac12\big(\mathrm{curl}\,J+(\mathrm{curl}\,J)^{\mathsf T}\big),
 \qquad (\mathrm{curl}\,J)_{ij}=\sum_{a,b}\epsilon_{iab}d_a J_{bj}.
```

The curl uses the first tensor index with the centred staggered difference. Its output slots have the complementary parities, so the two terms in the symmetric sum coincide in position. The third-order derivative structure has a continuum precedent in the [linearized co-Cotton tensor of Bunster, Henneaux and Hörtner, appendix C](https://arxiv.org/pdf/1207.1840#page=19). The following verification is for these discrete operators and conventions.

**[P]** This finite map annihilates gradient and trace controls. It satisfies

```math
 A^* A=\mathcal L N .
```

To see it, take the true staggered Fourier phases. Then $d_j$ has symbol $i p_j$ with $p_j=2\sin(k_j/2)$. In the plane perpendicular to $p$, $J$ is a symmetric two-by-two matrix. Let $R$ turn a plane vector through a right angle in the chosen orientation. The projected symbol of $A$ is $i\sqrt{\ell}(RJ-JR)/2$. It kills the plane trace. On the traceless part $RJ=-JR$, so it preserves its squared norm times $\ell$. No longitudinal entries occur. Polarization and $`D^*\Pi D=N`$ with transverse traceless projection $\Pi$ prove the identity. At zero frequency both sides vanish. A gradient gives $J=0$, and a trace control gives a plane scalar. This is a change of basis in the Fourier calculation. No rotation symmetry of the lattice has been presumed.

As a one-tick control, take nine independent qubits per cell, one per ordered tensor entry. Let each excitation acquire phase $-i$ while the zero vector of occupations stays fixed. Couple $Af$ to the respective Pauli flips divided by $\sqrt8$. The first response is $\mathcal L N/4$ with perfectly quiet gradients and traces. The later replies are that matrix times $\sin(n\pi/2)$. It fails the required propagation, as section 2 demands for a single difference after constant rescaling.

## 4. An all-time construction

Use nine independent copies of the eight-lane reflection and swap walk of [Quiet, section 3](Quiet.md). The 72 qubits per cell are one sufficient implementation. The all-zero product state is stationary. Each scalar copy receives the positive graph Laplacian as its desired numerator. Here is a direct implementation.

Write $T$ for the uniform injection of amplitude one into each lane, $S$ for the flip and hop, $`P=TT^*/8`$, and $U=S(2P-I)$ on single excitations. In one cell put $-1/16$ on each of the six moving lanes of $W$ and $6/16$ on one stationary lane. Then $`T^*W=0`$ and $`T^*SW=\mathcal L/16`$. Create $T+iW$ from the local vacuum by the Hermitian probe with that off-diagonal column and its adjoint row. The projected recurrence and reversal of [Walk.lean](Walk.lean) give the scalar impulse derivative $P_{n-1}(C)\mathcal L/4$, where $P_{n-1}(C)$ denotes the polynomial with multiplier $\sin(n\theta)/\sin\theta$. The argument uses only the one-excitation sector at first order.

Use $A$ at the input and its adjoint at the readout by defining the probe of pattern $f$ as the sum of these scalar probes weighted by the nine entries of $Af$. The response is

```math
 A^*\frac{P_{n-1}(C)\mathcal L}{4}A
 =\frac{P_{n-1}(C)\mathcal L^2 N}{4}.
```

The gradient and trace identities hold as exact operator equalities.

Now $s(1)=s'(1)=0$ means precisely $s(z)=(1-z)^2 h(z)$ for a finite Laurent polynomial $h$. Since $|1-e^{i\theta}|^2=\ell/4$, the desired multiplier is $\ell^2 |h(e^{i\theta})|^2/16$. Divide the walk probe by four and use the matched time weights of $h$ on it. This implements the desired response with finite support. Time translates over any fixed finite interval preserve bounded radius and norm under this circuit, including inverse ticks. The commutator identity suffices also for a kick by the resulting single Hermitian operator. The zero polynomial has the trivial zero probe. This completes both directions.

## 5. Which measurement separates the models?

For the three spatial numerators $N,\mathcal L N,\mathcal L^2 N$ at the first tick the axial signals are proportional to $m^2,m^3,m^4$ respectively. At $m=1/16$ and $1/4$ their higher-to-lower ratios are **16, 64 and 256**. These are evaluations of infinite-grid symbols, without assuming those wave numbers occur on a fixed torus. The same ratios occur at the sampled values $m=1$ and $4$ on a period divisible by six. They require known relative gains and the specified impulse convention. A temporal difference also introduces the factors $1/4$ per matched difference, which cancel in these ratios. Direct source contacts at the first tick must be controlled separately.

Even when the pulse list allows the exact walk construction, it cannot make the entire idle spectrum agree. On axis 2 the wave vacuum has

```math
 V_s(\kappa)=|s(e^{i\theta})|^2\,\frac{m^2}{16\sin\theta}.
```

It behaves as a positive constant times $|\kappa|^{3+2j_0}$, an odd power of the absolute value. In a bounded product preparation the connected covariance vanishes beyond $2u$. Its spatially averaged axial spectrum is an even trigonometric polynomial of bounded degree. The coefficients are uniformly bounded by locality and the norm bound. Even if the devices change with size, a subsequence converges uniformly to a polynomial of that degree. Agreement at all sampled frequencies on growing boxes would imply agreement by continuity on the whole circle. The odd power at zero forbids this. The statement compares the **full** idle spectrum, not just its leading power on a small set of frequencies.

[The calculation](Curl.py) uses the original staggered loops. It checks all columns, the Gram identity on all 36 translated port pairs, the actual scalar walk propagation and the resulting tensor response through eight ticks. The all-time and preparation results are written proofs. [Output](Curl.txt).

## 6. Can shared randomness supply the missing fluctuations?

**[P]** The full response and axial idle spectrum together exclude even mixtures of the bounded preparations in section 1 for every fixed nonzero finite pulse list. The components may share arbitrary classical data and use different preparations. Only the mixture has to be stationary. The device must use the stated common quantum evolution and probe normalization.

Here is a finite inequality behind that assertion. Let $B_x$ be the normalized sum of the effective 11 probes in plane $x$ normal to axis 2. Form real orthonormal Fourier modes of this row, with a cosine and sine for each paired frequency and a single mode for each unpaired one. For any such mode $A$ let $V_A$ be its variance and $\chi_A$ the full impulse derivative. Choose $r_A$ with $|\cos(r_A\theta)|\le1/2$. Put
$$
 c=\cos(r_A\theta),\quad t=\sin(r_A\theta),\quad
 K_A=\frac{1-2c^2}{t^3}\chi_A(r_A)+\frac{c}{2t^3}\chi_A(2r_A).
$$
Keep the sign of $t$. Put $K_A=0$ at zero frequency. The [stationary filter proof](Witness.md) gives

```math
 \mathrm{Var}_\lambda(\langle A\rangle_\lambda)\le 2 V_A-K_A
```

for any decomposition indexed by $\lambda$. Its unit multiplier bound uses $t^2=1-c^2$ and remains true when both coefficients change sign. One can choose the two lags beyond any fixed guard time. For a rational rotation the first hit repeats periodically. For an irrational one the orbit visits every open arc. To see this, the pigeonhole principle gives positive multiples arbitrarily close to a full turn on one side or the other. Repetition of one such small step, starting beyond the guard time, sweeps a grid finer than the arc. In the rational case a first hit follows by advancing in steps of $\min(\theta,\pi-\theta)$ until the angle first reaches $\pi/3$. The first step already works if this step size exceeds $\pi/3$.

Suppose each component has combined preparation and probe radius at most $u$. At cyclic plane separation greater than $2u$ its within-component covariance vanishes by disjoint input supports. Hence the mean connected plane covariance $\bar C_h$ at such a separation comes entirely from the component means. Cauchy–Schwarz over translations and the mixture bounds its magnitude by the average variance of the plane means. The orthonormal transformation preserves the sum of these variances. Writing $\bar V$ for mean idle plane variance,
$$
 \boxed{|\bar C_h|\le 2\bar V-\frac1L\sum_A K_A .}
$$
The mean over planes includes subtraction of each individual plane mean. Either ordinary or symmetrized covariance gives the same result at disjoint support.

For the target, $\chi_A(n)=2V_A\sin(n\theta)$, so $K_A=2 V_A$ exactly, including the silent uniform mode. Thus a classical mixture matching both sets of data has zero mean covariance beyond $2u$. Its axial spectrum would again be a bounded-degree polynomial, contradicting section 5 on growing boxes. This conclusion uses the joint measurements. The variance of a classical mixture alone need not be local.

### Twelve planes and a second difference

Take $s=(1,-2,1)$ on three successive ticks and $L=12$. For indices 1 through 6 use first lags $(5,4,6,5,5,4)$, then twice these lags. They clear the direct tidal contributions of [Tides](Tides.md) for a pulse of half-width one. All nonuniform modes are included. For each index 1 through 5 average the two derivatives for the cosine and sine modes at each lag, then give that average multiplicity two. Index 6 has one cosine mode. This gives twelve grouped derivatives and two idle statistics. Estimating them takes repeated preparations.

In the proposed vacuum, $V_s=m^4/(256\sin\theta)$ on each nonzero mode. Using the unrounded values gives
$$
 \bar V=0.33020935023169\ldots,\qquad
 \bar C_6=0.00003844103941\ldots,\qquad
 2\bar V-\tfrac1{12}\sum_A K_A=0 .
$$
Thus a split between the predictions survives even the pulse shape that admits the driven simulation. The finite exclusion here applies for $u\le2$. The walk construction has $u\le2$ for this filter. Its scalar probe is on one cell and the three differences in $A$ reach at most two cells after staggered registration.

For simultaneous absolute error $\delta$ on each of the fourteen grouped quantities the error on the score $|\bar C_6|-2\bar V+\sum K_A/12$ is less than $4.5\delta$ for $\delta>0$. This follows by adding the absolute coefficients and is checked in [the interval calculation](Curl.txt). A measured score above that bound would exclude the stated mixture. With $\delta=0.000004$ even a full adverse shift of the centre within the error allowance leaves a certifiable violation at the model values. The common tick, gains, support and stationarity remain independent conditions. This is a precision target in the chosen units.

The [checker](Curl.py) also applies polynomial division to all 728 nonzero six-tick lists with entries in $`\{-1,0,1\}`$. Fourteen have the double zero. It verifies their matched responses at six spatial multipliers and twelve lags by exact recurrence. This enumeration illustrates the general proof.

## 7. What if the same raw sensor is required?

The implementation in section 4 builds the **effective observable** using $h$ and the spatial map $A$. It need not arise by applying $s$ to a local raw sensor of the device. Which interpretation an experiment warrants is decisive.

**[P] Under the same bounded preparation, no nonzero fixed finite pulse list works if the device must form its observable by applying that same list to a uniformly local, bounded raw sensor under a tick of uniformly bounded propagation.** Assume as before quiet gradients and trace only for the **final** observable and agreement of the measured derivatives at all sufficiently late lags. For time lists involving negative lags require bounded inverse propagation too, or shift the lists by stationarity. This conclusion needs neither quiet raw controls nor knowledge of the raw response. We give a spectral proof and then a finite waiting time.

**Why a repeated zero is removable.** Denote Heisenberg time translation by $U$ on the space of centred observables with inner product $\mathrm{Tr}(\rho X^\dagger Y)$, after quotienting zero-norm vectors. It is unitary by stationarity. The variance of a filtered Hermitian observable is $`\|s(U)X\|^2`$. If $s$ has a zero of order $j_0>1$ at one, set $b(z)=s(z)/(1-z)^{j_0-1}$. Otherwise set $b=s$. The two polynomials have exactly the same zeros on the unit circle. Unitary diagonalization gives identical kernels. Therefore the effective probe formed from the raw sensor with $b$ has the very same zero-variance gradient and trace identities. Its support remains bounded by finite propagation over the fixed list. Its norm is bounded too. The argument of section 2 gives a variance sum $O(\kappa^6)$ for the two real patterns using $b$.

**The carrier frequency is still present.** Let $\mu$ be the sum of the two positive phase measures of the raw normalized sine and cosine patterns on the stationary observable space. By [Sampled, section 1](Sampled.md) the full matched slope sum at lag $n$ with filter $s$ is

```math
 2\int\sin(n\omega)\,|s(e^{i\omega})|^2\,d\mu(\omega) .
```

Multiply by $\sin(n\theta)$ and average over a growing interval of positive integers. A fixed number of omitted early lags has no effect. The geometric sum is zero in the limit except at the two phases $\theta,-\theta$ modulo $2\pi$, which have opposite signs. The model gives

```math
 |s(e^{i\theta})|^2
 \big(\mu(\{\theta\})-\mu(\{-\theta\})\big)
 = |s(e^{i\theta})|^2\,\frac{m^2}{16\sin\theta}.
```

At the lowest nonzero mode of sufficiently large boxes $s(e^{i\theta})\ne0$, since a nonzero polynomial has only finitely many zeros and $\theta$ tends to zero through positive values. Cancel the common factor. Positivity now gives the following lower bound for the variance sum with $b$.

```math
 \int |b(e^{i\omega})|^2d\mu(\omega)\ge |b(e^{i\theta})|^2\,\frac{m^2}{16\sin\theta}.
```

The right side has a positive leading coefficient of order three or five in $\kappa$. This contradicts the sixth-order upper bound.

For a second difference this has a simple explanation. If the second difference of a redundant setting has zero variance in a stationary finite model, its first difference must already have zero variance. A drift that grows linearly forever cannot occur in a unitary orbit of bounded norm. The single-difference obstruction then reappears in the spectrum. The following version avoids the infinite average.

### A finite waiting time also suffices

There is a second proof which avoids infinite averaging and does not need frequency resolution of the hidden system. Let $t=\max(0,j_0-1)$ and $b$ be as above. For an integer $q\ge1$ define $g(z)=(1+z+\cdots+z^{q-1})^t$. In postprocessing compute

```math
 R(n)=\sum_{u,v}g_u g_v\,\chi_s(n+v-u).
```

The identity $g(z)s(z)=(1-z^q)^t b(z)$ holds exactly. Therefore this linear combination is the response of the $b$-filtered raw sensor with an extra time difference of step $q$ taken $t$ times. The triangle inequality and stationarity give its variance sum at most $4^t V_b$, where $V_b$ is the original variance sum for $b$. Thus $|R(n)|\le2\cdot4^t V_b$ at every lag. The matched follow-up uses only data already read at different times.

Choose $q$ nearest $\pi/\theta$. Choose $n$ nearest $(2\pi(t+1)+\pi/2)/\theta$. At the lowest nonzero frequency all the required lags $n+v-u$ then exceed the fixed guard time for large enough $L$, and their maximum grows only linearly in $L$. The target gives
$$
 R(n)=|1-e^{iq\theta}|^{2t}|b(e^{i\theta})|^2
       \frac{m^2}{8}\frac{\sin(n\theta)}{\sin\theta}.
$$
The first factor tends to $4^t$ and $\sin(n\theta)$ tends to one. This recovers the order-three or order-five contradiction on a **finite interval of lags**. If the idle identities hold exactly and each aggregated slope has simultaneous absolute error at most $\delta$, the error on $R$ is at most $q^{2t}\delta$ because all coefficients of $g$ are nonnegative. This amplification can be severe.

### A worked example with 95 lags

For $s=(1,-2,1)$ the extra sum is triangular. At $L=48$ take $q=48,n=120$ and lags 73 through 167. Weight the response at lag $j$ by $48-|j-120|$. Test the lowest axial wave number $\kappa=\pi/24$. Use the following additional premises for this finite instance.

* The **first difference** of the raw probe has combined preparation and probe radius at most two. Its normalized 11 plane RMS is at most 0.70 in the convention of [Tolerance](Tolerance.md). This statistic needs independent calibration or a separate measurement.
* The effective second differences have exactly silent gradients and trace. By the unitary kernel argument, so do the first differences. Uncertainty in the silence condition would require a further bound.

The target satisfies the plane RMS threshold. Its first-difference variance per mode is $m^{5/2}/(32\sqrt{1-m/16})\le m^2/(8\sqrt3)$, with average at most $6/(8\sqrt3)<0.49$.

On the five sites $v=-2,\ldots,2$ approximate $e^{i\kappa v}$ by

```math
 1-\tfrac m2 v^2+i\,v\sin\kappa\,(1+4\cos\kappa)/5.
```

This polynomial contributes zero on each anchored profile. The squared norm of the remainder is $E^2=m^4/2+2m^2\sin^2\kappa/5$ by substitution. The plane weighting argument in Tolerance gives $V_b\le 0.70^2 E^2$. Consequently
$$
 |R(120)|\le8\cdot0.70^2 E^2<0.000007989,\qquad
 R_{\rm target}(120)>0.000009578 .
$$
[The interval calculation](Curl.txt) evaluates the triangular sum independently of the short formula. The weights sum to 2304. With all other conditions fixed, a simultaneous error allowance of $3\times10^{-10}$ per lag sum leaves separation even after an adverse shift of the centres. This severe precision demand illustrates the cost of testing the raw-sensor hypothesis through a heavily filtered record. The shorter test in section 6 addresses a different question and admits a much larger slope error.

**Next measurement.** [Two meters](Pair.md) compares the joint test with separate controls. [Actuator](Actuator.md) gives a positive source history and [Radiate](Radiate.md) tracks the escaping record. [Soft](Soft.md) treats bounded probes at minimum noise without a restriction on preparation depth.
