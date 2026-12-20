# What the quiet detectors can tell apart

[The matched source](Relay.md) · [Two quantum waves](Quanta.md) · [Proof algebra](Walk.lean) · [Exact propagation](Quiet.py) · [Results](Quiet.txt)

Suppose a detector gives the correct reply to every small pulse in a test family, at every site and every later tick. Does that determine the state it was in before we sent the pulse?

**No.** Here are two quantum systems with the same complete linear response for all six spatial test components of the calibrated unshifted model. One has two oscillator polarizations at each nonzero wave vector. The other has 48 qubits per cell, a product state and a reversible update between neighbours. For a specified measurement on opposite planes of a twelve-cell period the first has idle covariance between $0.00157609030027$ and $0.00157609030028$. The second gives exactly zero.

The comparison uses fixed units for both the kick and the readout. These are calculated predictions for constructed systems. The finite model deliberately uses the target response in designing its probes. This establishes realizability and nonuniqueness, without explaining why nature would choose those probes. No hardware data or new law of gravity is claimed.

## 1. What has to agree

Use the [calibrated grid](Relay.md) with $t=-1$, $p_i=1$, $\alpha=(2,1,1,1)$ and $\gamma=0$ on a periodic box. Label six independent real input entries $f_{ij}$ with $1\le i\le j\le3$ per cell. A mixed entry sets both ordered components. Use their actual staggered parities, identifying a component at doubled site $2x+\mathrm{parity}(i,j)$ with slot $ij$ in cell $x$. Full tensor pairings count both ordered entries. Port pairings count each of the six controls once.

Define the finite spatial map $Df=J$ by $J^{ij}=H_{i0,j0}(f)$. It is a double spatial difference, so the time entries, spatial divergence and homogeneous spatial mode vanish. The matched readout of $h$ is $`D^*h`$, with the adjoint using the two pairings above. In particular port 23 reads $2M$ in the notation of [the triangle proof](Relay.md). Introduce

```math
 \mathcal R J=J-\tfrac12 I\,\mathrm{tr}(J),\qquad N=D^*\mathcal R D,\qquad
 C=\tfrac14 I+\tfrac18\sum_{i=1}^3(T_i+T_i^{-1}),
```

where $T_i$ is the translation by one full cell along spatial axis $i$. The scalar operator $C$ acts on every channel. Its Fourier value is $1-\ell/8$ for $\ell=4\sum_i\sin^2(k_i/2)$. Define polynomials $P_0=1$, $P_1=2C$, $P_{r+1}=2CP_r-P_{r-1}$, unrelated to the time weight in the strip classification.

The driven tensor identity in section 1 of Relay gives, for an impulse at zero and a vanishing past, the response matrix
$$
 \chi(0)=0,\qquad \chi(n)=\tfrac14 P_{n-1}(C)N,\quad n\ge1 .
$$
Indeed the spatial part has input $\mathcal R J$ and obeys $4(h_{n+1}-2Ch_n+h_{n-1})=\mathcal R J_n$. These formulas fix the order of the limits. First take the derivative with respect to a single input in the undisturbed state. Superpose those first derivatives for a finite set of controls. Finite-strength repeated probes are outside this statement.

Use a Hermitian probe $B_i$ at each labelled site, kick by $\exp(+i\lambda B_i)$, and read $B_j$ at time $n$. We choose the plus convention here so the oscillator pulse has the sign of the source in section 1. Reversing the sign of the control in [the route argument](Relay.md) has no effect on its equality test. For a fixed pure vacuum $\Omega$ of the tick $U$, set $\phi_i=B_i\Omega$. Differentiation gives

```math
 \chi_{ji}(n)= i\langle[B_j(n),B_i]\rangle=-2\,\Im\langle\phi_j,U^n\phi_i\rangle .
```

Only the sector reached from the vacuum by one probe insertion matters to these derivatives.

## 2. Why the oscillator construction matches all six channels

At nonzero spatial frequency write $\Pi$ for transverse traceless projection and $P$ for projection to the two-plane perpendicular to the spatial difference vector. On the image of $D$, which is already transverse, $`\Pi J=J-P\,\mathrm{tr}(J)/2`$. The difference between $\Pi J$ and $\mathcal R J$ is longitudinal and pairs to zero against every other image of $D$. Thus

```math
 D^*\Pi D=N.
```

The zero mode contributes nothing. This proves positivity of the matrix $N$ and explains why the six possible sources need only two radiative components per nonzero spatial frequency. It makes no assertion about driving arbitrary time components.

Use the oscillators of [Quanta, sections 1–3](Quanta.md) with $\tau=1/2$, $\cos\theta=C(k)$ and $\nu=\mu\sin\theta/\tau$. For a real test $f$ take $`B(f)=\sqrt{\mu\tau/\hbar}\,\langle Df,Q\rangle`$, where $Q$ is the transverse traceless field. The vacuum matrix element of $Q$ squared per normalized mode is $\hbar/(2\nu)$. The susceptibility is consequently $\tau^2\sin(n\theta)N/\sin\theta$ in that mode, equal to section 1. This includes all cross responses. In the vacuum even a global truncation retaining only the vacuum and single excitations preserves this calculation. Such a global restriction does not give a separate finite tensor factor at each cell.

## 3. A finite device at every site

**[P] Construction.** Give each of six independent copies eight qubits per cell. Start in the all-zero state. A tick consists of a reflection at each cell followed by a swap along each directed lane with the opposite lane at the adjacent cell. There are six moving lanes, one for each sign of each axis, and two stationary lanes. The shift $S$ on the single-excitation sector is an involution. Each cell's reflection fixes the uniform single-excitation vector and negates its orthogonal complement in that sector. Extend it by the identity on other local occupations. All gates preserve the vacuum and total excitation count. The full gates are unitary. The tick requires only neighbouring interactions and local operations.

Write $T$ for the embedding that puts the same amplitude into all eight lanes of a given copy at one cell. Thus $`T^*T=8I`$, $`P=TT^*/8`$ is the projection onto the uniform lanes, and $`T^*ST/8=C`$. On this sector the tick is
$$
 U=S(2P-I).
$$
This is the standard reflection and shift construction of [Higuchi, Segawa and Suzuki, equation 1.2](https://arxiv.org/pdf/1506.06457#page=2). We use it here with the following choice of probe.

**Build a real finite map $W$ with $`T^*W=0`$ and $`T^*SW=N/16`$.** For every port-to-copy column, the spatial coefficients of $N/16$ sum to zero since $D$ kills homogeneous fields. Hence each column in that copy is a sum of weighted differences of point masses between a site and the source origin. Split each difference into nearest-neighbour differences by taking the axes in order. For one step from $x$ to $y$, give the outgoing lane at $x$ the desired weight and one stationary lane at $x$ its negative. Before the shift the lane sum is zero. After the shift it is the desired difference. Adding these instructions gives $W$, translated at each source. The construction is made on the unwrapped finite stencil and can then be periodized. No inverse difference or global projection is needed.

For each port use the vector $\phi_i=(T+iW)e_i$, where $e_i$ now denotes the input basis vector. There is a local Hermitian observable creating it. In each affected cell and copy, write $v$ for its part of the vector on the eight single-excitation lanes. Sum the local terms $|v\rangle\langle 0|+|0\rangle\langle v|$ tensored with the identity elsewhere. Their vacuum expectation is zero. On the full system the product of the cell reflections followed in operator notation by complex conjugation is an antiunitary reversal. The real shift and real reflection are involutions. Conjugating the tick by this reversal reverses its order. The vacuum and each probe are invariant because the real component is uniform and the imaginary component has zero sum in each block.

**Why the response agrees.** Write $R=2P-I$. On the one-excitation space $U^{-1}=RS$, and $P(U+U^{-1})=2PSP$. It follows that $`T^*U^n W`$ obeys the same second-order recurrence in $C$ as the desired field. Its first two values are zero and $`-T^*SW`$. Thus

```math
 T^*U^n W=-P_{n-1}(C)N/16.
```

Also $RU^nR=U^{-n}$, $RT=T$ and $RW=-W$, so $`W^*U^nT=-(T^*U^nW)^*`$. The displayed right side is real symmetric since $N$ is symmetric and commutes with $C$. In the probe correlation only the two cross terms are imaginary. Multiplying their difference by $-2$ gives precisely $P_{n-1}(C)N/4$. This proves the matching for every tick, every pair of ports and every finite translated pattern in linear response.

[Walk.lean](Walk.lean) checks the coin, inverse, projection, front and reversal algebra including the projected recurrence. [Quiet.py](Quiet.py) constructs the matched numerator from the original staggered loops, routes each weight and evolves the lane amplitudes directly. It compares full sparse maps including zero entries, independently of the operator proof. Through tick eight there are 117,174 nonzero position, channel and time entries over all 36 source and receiver combinations.

## 4. A measurement before the first pulse

Let the first period be 12 full cells and take the other two periods at least six. At each axial position sum the 23 ports across the plane and divide by the square root of the number of transverse cells. Call the plane observable $B_x$. Compare the connected, equal-time covariance of $B_0$ and $B_6$. The probes within one plane need only be read as one sum. The two plane observables commute in both constructions. In the oscillator description they are position observables. In the finite construction their supports are disjoint.

**Finite registers.** Each source or test uses two spatial differences, so each coordinate of a nonzero offset of $N$ has magnitude at most two full cells after the parity origins are included. Indeed in doubled coordinates the raw total displacement is at most four per axis and the registration adjustment is at most one, with the result even. The axis-by-axis paths stay inside that box. Thus the two plane probes use disjoint cells, separated even around the back of the ring. The product vacuum gives covariance zero.

**Oscillators.** Only zero transverse frequency contributes. At $k=2\pi j/12$ let $m=2-2\cos k$. The 23 response numerator is $2m^2$. This includes the mixed-index factor two. The equal-time covariance symbol has the explicit value

```math
 V(k)=\frac{\tau^2\,2m^2}{2\sin\theta}
      =2\sqrt{\frac{m^3}{16-m}},\qquad \cos\theta=1-m/8,
```

continued by zero at $m=0$. The opposite plane covariance is therefore
$$
 \frac1{12}\sum_{j=0}^{11}(-1)^j V(2\pi j/12).
$$
The seven values of $m$ through the half-period are $0,2-\sqrt3,1,2,3,2+\sqrt3,4$. The [exact calculation](Quiet.txt) bounds each radical above and below by squaring rational endpoints. It gives the interval at the start of this note. In the same units the tick-one same-plane response is $3$ in both models, from the axial mean of $m^2/2$.

**Remove the uniform input.** A uniform unit-norm port pattern $f$ has $Df=0$. It is invisible to the oscillator. In the register system $Tf$ has norm squared eight and phase zero, and the probe variance is $`8+\|Wf\|^2`$. Thus the finite device need not respect all identities among the probes as operators. It matches their responses. If the controls physically couple *only* through $Df$, a uniform pattern is not an independent available drive.

There is a check entirely within a family without this ambiguity. Compare $B_0-B_1$ with $B_6-B_7$. The supports are still disjoint, and the Fourier weight acquires a factor $m$, removing the uniform mode. On axial 23 patterns of zero mean the map $D$ is injective, because its mixed entry has multiplier $-m$. The same interval calculation now gives a covariance strictly between $-0.00097282316495$ and $-0.00097282316493$ for the oscillator and zero for the registers. Each same-difference first response is ten. Thus the discrepancy persists even with the uniform mode removed.

**Which assumption changes the answer?** Suppose a fixed pure vacuum has zero probe means and all probe-accessible eigenphases, relative to the vacuum, have eigenvalues $e^{-i\theta}$ with $0<\theta<\pi$. Assume a finite set of these phases, as for the single-excitation amplitudes in this finite oscillator box. For any real combination $B$ of probes its impulse response against itself is

```math
 2\sum_{\theta} w_\theta\sin(n\theta),\qquad
 w_\theta=\|\mathrm{Proj}_\theta B\Omega\|^2.
```

Knowing this sequence for all positive integers fixes every weight. For two candidate decompositions take the union of the distinct phases. At the first as many ticks as phases, the columns are $\sin\theta$ times polynomials of increasing degree in $\cos\theta$ with nonzero leading terms. The evaluation matrix is invertible by polynomial interpolation. Hence the sum of weights, the equal-time variance, is fixed. Using the variance of sums and differences fixes every symmetrized covariance. Under this spectral assumption the oscillator answer is forced for the stated response.

Zero or half-turn phases can contribute to the variance without contributing to the sine response. Opposite phases can cancel. The finite product construction is therefore incompatible with that additional spectral assumption on its visible amplitudes. A unitary tick alone leaves this freedom. Even a positive generator sampled at discrete ticks can wrap its phases. This example does not prove that every finite local theory fails, or that the oscillator dispersion is fundamental.

## 5. A concrete test and its limits

1. Fix the conjugate kick convention and the readout gains independently. Use the same six probe definitions in the driven and idle runs. Verify the plane response normalization. A free choice of independent gains for perturbation and detection could change the covariance scale.
2. Prepare repeated undriven copies and measure both opposite planes on each copy, without selection on either answer. Record one-plane means, joint products, independent background controls and any correlated instrument drift. Estimate the connected covariance. Either system has zero means in the ideal preparation.
3. With a declared simultaneous uncertainty interval including preparation, gain and correlation errors, exclude a prediction only if the entire interval misses it. A half-width below $0.000788$ in these units is sufficient to prevent an interval from containing both predictions. This is a precision criterion, not a guarantee of that precision.

The finite device implements the matched linear response in a prepared sector. The local probes and factorization into lanes are designed using the target law. Their support, pulse sign, clock, six controls, interpretation as curvature and preparation of the quantum state remain inputs. The construction is silent about a universal matter coupling, the response to strong drives and vacuum selection by underlying dynamics.

## 6. What if every source that vanishes must be invisible?

There is a stronger obstruction. It does not assume the spectral restriction of section 4. It asks for one operational identity that the register construction was free to violate.

**[P]** On the infinite calibrated grid assume a translation-invariant stationary quantum state with finite probe variances. Assume the matched weak responses of section 1 at every tick, with the same control and readout normalization. Require that every compact spatial gradient control $f_{ij}=d_i\xi_j+d_j\xi_i$ have **zero connected variance**. Then some equal-time connected symmetrized probe covariance has a divergent third absolute spatial moment. In particular there is no such realization by fixed finite-support probes in a product state or in a state obtained from a product state by a fixed finite number of bounded-range layers.

A gradient produces $Df=0$ because the differences commute and the loops alternate. If physically identical sources are represented by identical probe operators up to a multiple of the identity, the variance premise follows. Equality of their average responses alone does not imply it. The earlier register construction has nonzero variance for every nonzero control because its real vector $Tf$ has squared norm $`8\|f\|^2`$. The obstruction does not exclude finite local systems with long-range correlations.

**The response needs variance.** Centre the probes and write $\Gamma_{ab}(r)$ for the real symmetrized covariance of slots $a,b$ separated by cell offset $r$. Suppose for a contradiction that all the sums
$$
 \sum_{r\in\mathbb Z^3}(1+|r_1|+|r_2|+|r_3|)^3 |\Gamma_{ab}(r)|
$$
are finite. This is a moment of address differences, with no physical choice of angles. The Fourier covariance $V(k)$ is Hermitian positive semidefinite and three times continuously differentiable. Differentiation is justified by absolute summation. Use actual component positions to define the phases, which only adds fixed half-cell offsets. For every real compact probe $B$ the magnitude of its impulse derivative against itself at time $n$ is bounded by $`2\,\mathrm{Var}(B)`$, by the expectation Cauchy–Schwarz inequality and stationarity. Apply this to slot 23. At every wave vector,
$$
 2V_{23,23}(k)\ge |\chi_{23,23}(k,n)|.
$$
Indeed both scalar symbols are even and real. Average a cosine pattern on growing boxes with the normalization for unit squared weight, or use both quadratures and add. At each fixed separation the fraction of missing pairs tends to zero. Absolute summability permits the limit, and the response at fixed tick has finite support. The same test with arbitrary mixtures of slots gives positivity of $V$.

Take axial $k=(\kappa,0,0)$ with $\kappa$ small and positive. Put $m=2-2\cos\kappa$ and $\cos\theta=1-m/8$. Choose the nearest integer $n$ to $\pi/(2\theta)$. Then $\sin(n\theta)\ge\cos(\theta/2)$ and $\sin\theta=(\sqrt m/2)\cos(\theta/2)$. Section 4 gives
$$
 V_{23,23}(k)\ \ge\ \frac{m^2}{4}\frac{\sin(n\theta)}{\sin\theta}
 \ \ge\ \frac{m^{3/2}}{2}.
$$
Each frequency uses one finite waiting time. The waiting times become long as the frequency goes to zero. The conclusion requires access to that regime.

**The null controls force too little variance if the covariance is smooth.** The variance condition kills every gradient in either slot of the covariance by Cauchy–Schwarz. At the true staggered positions the difference symbol is $i p_j$ with $p_j=2\sin(k_j/2)$. Use $p$ as smooth local coordinates near zero. The covariance annihilates $p a^{\mathsf T}+a p^{\mathsf T}$ for every vector $a$. This follows also by taking the Fourier transform of the covariance with a single translated gradient at every location.

Here is a short way to see the order of vanishing. For a real vector $v$ write $H(p;v)$ for the covariance quadratic form on the six independent entries of $vv^{\mathsf T}$. Take any real $w$ and $z$ and substitute $p=\lambda(v+z w)$ for small nonzero $\lambda$. Modulo a gradient,
$$
 vv^{\mathsf T}\equiv z^2 ww^{\mathsf T},
$$
since the difference is the symmetric product of $v+zw$ and $(v-zw)/2$. Thus $H(p;v)=z^4H(p;w)$. For each Taylor order $j=0,1,2,3$ in $\lambda$, the left coefficient is polynomial in $z$ of degree at most $j$. The right coefficient is a polynomial divisible by $z^4$. The identity holds for every fixed real $z$, hence both coefficients vanish. Taking $z=1$ and varying $w$ covers every direction. Therefore $H(p;v)=o(|p|^3)$.

The 23 off-diagonal control is the difference of the two rank-one controls built from $v_\pm=e_2\pm e_3$, divided by two. Positivity bounds its variance by $[H(p;v_+)+H(p;v_-)]/2$. Along the axis this is $o(m^{3/2})$, contradicting the lower bound. This argument also explains why a large finite covariance at one site alone cannot supply the missing contribution.

**A finite version.** Take equal periods $L$ with the same response and gradient condition on the torus. Suppose the cell covariance has support in $|r_i|\le R$ with $L>2R+2$. The covariance times the gradient is identically zero even as a Laurent polynomial in cell translations. In cell labels the gradient uses at most one cell in each direction. Its product has offsets between $-R-1$ and $R+1$ and no two such offsets alias on this torus. Undo the phase registration locally near zero and the Taylor cancellations above apply through degree three. Only positivity at the sampled frequencies is needed.

For $v_\pm$ define $c_\pm(r)$ by contracting $\Gamma(r)$ at both ends with $v_\pm v_\pm^{\mathsf T}$ in slot coordinates. Along axis one the slots used have no offset on that axis. Taylor's remainder for the exponential, at $\kappa=2\pi/L$ with $L\ge 4$, therefore gives the necessary bound
$$
 \frac12\sum_r |r_1|^4\big(|c_+(r)|+|c_-(r)|\big)
 \ \ge\ \frac{12(2-2\cos\kappa)^{3/2}}{\kappa^4}.
$$
Indeed each rank-one contraction is bounded above by its fourth absolute moment times $\kappa^4/24$, and the real normalized axial mode obeys the same response lower bound. The right side grows like $6L/\pi$. Uniformly bounded local variance at fixed range cannot keep up. With only a finite time window or a measured rather than exact response, replace $m^{3/2}/2$ in this reasoning by half a justified lower bound on the actual impulse magnitude at a measured tick. The gradient identities and range bound must still be independently warranted.

This is a correlation requirement. It does not by itself certify entanglement, select a unique vacuum, or give a numerical correlation for any particular pair of cells. The [exact tests](Quiet.txt) use seven axial difference amplitudes from one to one sixty-fourth. The tick needed in the last example is 201. The third-moment proof and the finite consequence are written arguments.

**What can we still infer?** [Before the pulse](Before-the-Pulse.pdf) introduces the [one-tick result](LocalTensor.md), [range bound](Range.md), [stabilizer proof](Sector.md), [passive energy cost](Passive.md), [finite phase test](Sampled.md) and [ten-number test for entanglement](Witness.md).

**More general constraints.** [QuietSpace](QuietSpace.md) treats commuting and interfering tests for the quiet controls. [Tolerance](Tolerance.md) allows uncertainty for bounded preparations. [Curl](Curl.md) distinguishes copying an effective observable from applying the same time weights to a local raw sensor. [Tides](Tides.md) gives the tidal interpretation.
