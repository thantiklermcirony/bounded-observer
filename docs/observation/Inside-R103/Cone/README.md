[All studies](../../README.md) · [Original source](../../../../papers/observation-2026-12-24/Inside-R103/Cone/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#observation)

# What do three clocks know about the shape of space?

[R103](../README.md) · [Lean steps](../../../../papers/observation-2026-12-24/Inside-R103/Bridge.lean) · [Numerical checks](../../../../papers/observation-2026-12-24/Inside-R103/Cone/check.py) · [Transcript](../../../../papers/observation-2026-12-24/Inside-R103/Cone/results.txt)

Two clocks can always be adjusted to make their readings agree in a particular exchange. A third clock can expose a difference that no adjustment can remove. This chapter gives an exact test. It identifies when the **space of velocities** must be a ball in suitable coordinates. The flat geometry at the centre, the hyperbolic geometry of finite relative speeds and the Lorentzian quadratic form on displacements then come from the same calculation.

The test begins with affine motion, a common front of possible signals and a continuum of possible comparisons. The matrix version adds a specific connection between a physical front and an order on records. Neither assumption follows just from being finite. We keep them separate.

## 1. Send pulses, forget the clock settings

Let $V$ be a bounded open convex region with interior in a finite-dimensional real affine space of velocities. From an event at time zero, stations at velocities $u,v$ follow straight rays. In this coordinate chart signals travel at constant velocities on the boundary of $V$. Assume the front is the same for every station, with a usable pulse in each required direction. There is no simultaneous distant tick comparison. The chart supplies a common affine parameter and straightness. No distance, metric, roundness, speed units or centre of $V$ is specified.

For $u\ne v$ let the line $u+s(v-u)$ meet the boundary at parameters $a<0$ and $b>1$. A pulse from the first ray at time $t$ meets the second at time $T$ when its velocity is $u+\frac{T}{T-t}(v-u)$. Hence $T/t=b/(b-1)$. Reverse the roles to obtain the other ratio. Define

$$
A_{uv}=(b-1)/b,\qquad A_{vu}=(-a)/(1-a),\qquad
D_{uv}=(r_u/r_v)A_{uv}.
$$

Here $r_u>0$ is the local rate per unit chart time. If the sender sends one mark per tick, $D_{uv}$ is marks per receiver tick. Take $A_{uu}=1$. Assume a stable rate per station across comparisons. Frequency-dependent efficiencies, drift, wave dispersion or direction-dependent calibration need separate controls.

Two quantities eliminate these constants. One is the pair distance

$$
d(u,v)=-\tfrac12\log(D_{uv}D_{vu})
       =\tfrac12\log\frac{b(1-a)}{(b-1)(-a)}.
$$

This is the Hilbert distance with the half-log convention. The other is a ratio of six independently measured slopes,

$$
L(u,v,w)=\frac{D_{uv}D_{vw}D_{wu}}{D_{vu}D_{wv}D_{uw}}.
$$

It concerns pair measurements with the common event geometry. Sending one pulse around a moving triangle at arbitrary times would be a different protocol. The pair product removes the antisymmetric part of the data. The triangle keeps it.

## 2. When are all pairs mutually calibratable?

The following conditions are equivalent for the specified affine front.

1. $L=1$ for every triple. Triangles through one fixed base suffice.
2. There are positive rates such that $D_{uv}=D_{vu}$ for every pair.
3. $V$ is the interior of an ellipsoid.

**Reason.** Write $h(u)=r_u^2$. The pair condition is $h(u)A_{uv}=h(v)A_{vu}$. Multiplying three equations cancels $h$. Conversely fix $o$ and set $h(u)=A_{ou}/A_{uo}$. The triangle through $o$ gives the equations, with a unique solution up to a constant multiplier.

On a line with endpoints at coordinates $\alpha,\beta$, for any $`\alpha<x<y<\beta`$ the equation reads

$$
h(x)\frac{\beta-y}{\beta-x}=h(y)\frac{x-\alpha}{y-\alpha}.
$$

Thus on the entire chord $h(x)=c_{\rm line}(x-\alpha)(\beta-x)$, with positive $c_{\rm line}$. In a small open box inside the domain, interpolate at three points per axis to get a polynomial of degree at most two in each coordinate. Through the centre every line restriction has degree at most two. All homogeneous parts of higher degree therefore vanish in every direction. The resulting quadratic extends to all of $V$ by the lines from the centre of that box. Every direction has negative quadratic coefficient because every chord is bounded. Completing the square and rescaling now give

```math
h(v)=1-g(v-v_*,v-v_*),\qquad V=\{v:h(v)>0\},
```

where $g$ is positive definite. The equality of domains follows by following rays to their first zero. Conversely this quadratic has the required restrictions on every chord. This proof needs no smooth boundary.

This equivalence also has a decision interpretation. At fixed pair product the smaller received frequency is maximized exactly when the two are equal. A simultaneous optimum on every link exists exactly in the ellipsoid case. With $L\ne1$ at least one edge has a ratio between its two readings of at least $\max(L,1/L)^{1/3}$ in one direction, for **any** constant clock adjustments. Existence of a common optimum is a hypothesis about the comparisons available to all pairs. Finite observers can perfectly well live in a model that fails it.

## 3. Which geometry does the reader actually measure?

Change affine frame to put $`v_*`$ at zero. The squared rate along a freely moving clock gives a candidate interval $d\tau^2=dt^2-g(dx,dx)$. The coefficient is fixed up to the overall clock unit. For an ellipsoid front the pair product gives

$$
\cosh d(u,v)=\frac{1-g(u,v)}{\sqrt{(1-g(u,u))(1-g(v,v))}}.
$$

To verify it restrict $h$ to $u+s(v-u)$. Its polar bilinear form at the endpoints $s=0,1$ is $c_{\rm line}[(1-a)b+(-a)(b-1)]/2$. Dividing by the geometric mean of their two values gives the displayed hyperbolic cosine. Along a diameter in calibrated units $d(0,v)=\mathrm{atanh}|v|$. Adding signed log frequency ratios along a diameter gives the bounded law $(v+w)/(1+vw)$. Near zero $d(0,v)=|v|+|v|^3/3+\cdots$. This explains why the ordinary flat approximation works and when it stops working. Spatial ruler geometry at a fixed time, velocity geometry and the spacetime interval answer different questions.

**Finite reconstruction.** Put $K_{ij}=\cosh d(i,j)$, choose station 0 and form $B_{ij}=K_{0i}K_{0j}-K_{ij}$. Exactly those finite symmetric distance tables with zero diagonal and nonnegative entries giving positive semidefinite $B$ admit this hyperbolic representation. Necessity follows by putting the base vector at rest. Conversely factor $B$ as the Gram of vectors $z_i$. Then $(K_{0i},z_i)$ are unit future timelike vectors, with the requested inner products. The minimum spatial dimension in this representation is the rank of $B$. Coincident points are allowed. This is a compatibility test for a finite table. A finite pass cannot determine every unmeasured direction.

## 4. From records to a dimension test

The [original exchange theorem](https://github.com/thantiklermcirony/bounded-observer/blob/971555ab80befa53dc4dec4a5db85d62d68847a5/papers/one-law-2026-12-17/formal/InsideKernel/Law.lean) supplies finite matrices under its hypotheses. **Add a physical identification.** Let $S$ be a real subspace of traceless Hermitian changes, with at least two independent directions. Identify the possible velocities with $I+X>0$ for $X\in S$, using affine mixing. Require $\mathbb R I+S$ closed under squaring. This asks that applying the same Hermitian filter twice and keeping its scalar response stays in the measured sector. It restricts which records count as complete.

For positive records $P,Q$ in this slice the factor $A_{PQ}$ is the largest $a$ with $Q-aP$ positive semidefinite. At that value $(Q-aP)/(1-a)$ is the forward endpoint for distinct records.

**Finite obstruction.** Suppose a change has at least three eigenvalues. Its spectral projections are real polynomials in it. Closure under squares and polarization gives all such polynomials. Group those projections into three nonempty sets $E_i$ summing to the identity. Use three records whose coefficients on these sets are

$$
(4,2,1),\qquad(1,4,2),\qquad(2,1,4),
$$

renormalizing each trace to the matrix size. Before normalization every forward factor is $1/4$, every reverse factor $1/2$. Normalizations cancel. **$L=1/8$**, forcing a discrepancy by at least a factor of two on some link at every calibration. For log error at most $\delta$ per measurement the log loop moves by at most $6\delta$.

**What survives.** Exact consistency forces every nonzero $X\in S$ to have precisely two eigenvalues of opposite sign. The positive multiplicity is locally constant by continuity. The punctured space is connected and negation exchanges the multiplicities. Hence they are equal. Trace zero gives opposite eigenvalues of equal magnitude. Polarizing the square gives, for matrix size $N$,

$$
X^2=g(X,X)I,\quad XY+YX=2g(X,Y)I,\quad g(X,Y)=\mathrm{tr}(XY)/N.
$$

The converse holds. These Clifford relations give an ellipsoid and the triangle products agree. The same metric can thus be inferred from comparisons of frequencies and from matrix responses if both operations describe the same calibrated system.

**One more reading selects three directions.** Suppose a state $\rho$ commutes with every change in $S$. Require $`\mathrm{Im}\,\mathrm{tr}(\rho XYZ)\ne0`$ for some three changes. One can compare an ordered product of normalized axes with a reference path by interference. Reversing the order reverses the imaginary part. The anticommutator identity makes this trilinear reading alternating. Two directions cannot give it. With four or more, choose a unit matrix direction $D$ orthogonal to the three. It anticommutes with each. Conjugating by $D$ leaves $\rho$ fixed and negates $XYZ$. The reading vanishes. Thus **exactly three directions**. The Pauli matrices in the normalized trace state realize this. Four Clifford axes give a reciprocal ball without the signal. If the state fails the commutation condition a four-axis example can imitate the reading.

The claim is about the dimension of this operational sector. Identifying it with every spatial direction is additional physics.

## 5. A mass costs a second orientation

Identify the three orthonormal matrix axes $A_i$ with the velocity coefficients of a homogeneous first-order wave as in [R101](https://github.com/thantiklermcirony/bounded-observer/tree/971555ab80befa53dc4dec4a5db85d62d68847a5/papers/return-2026-12-24/R101/Cone). Write $H(p)=B+A(p)$ with $A(p)=\sum p_i A_i$ after removing a common drift and constant. Suppose the centred rest frequencies are $`\{-m,m\}`$, $m>0$, so $B^2=m^2I$. Require a stable gap about this centre. Every frequency has absolute value at least $m$ near rest.

In any unit vector the expectation of $H(tp)^2-m^2 I$ is $`t\langle\{B,A(p)\}\rangle+t^2|p|^2`$. Nonnegativity near zero for both signs forces the linear coefficient to vanish. Polarization gives $`\{B,A_i\}=0`$. Conversely that algebra ensures the gap everywhere,

$$
H(p)^2=(m^2+|p|^2)I.
$$

The orientation $J=-iA_1A_2A_3$ is a Hermitian involution commuting with the three axes. The invertible mass interchanges its signs. **A sector with only one orientation cannot carry this mass.** Both signs have equal multiplicity. Within each sign two anticommuting axes require even dimension since one exchanges the eigenspaces of the other. Four components suffice with $A_i=Z\otimes\sigma_i$ and $B=m X\otimes I$ using Pauli matrices.

The full trace now cancels. A state proportional to $I+J$ commutes with all spatial axes and gives a nonzero signal, but it does not commute with the mass. Requiring stationarity under the mass too would erase the signal. At rest the initial positive orientation has expectation $\cos(2mt)$ in units $\hbar=1$. This uses both frequency signs. Restriction to positive energy alone removes this rest oscillation. A physical realization of the third-order test needs an actual preparation or a resolved sector.

## 6. What already has data?

The [calculation](../../../../papers/observation-2026-12-24/Inside-R103/Cone/check.py) uses the four central frequencies in Table I of [Botermann and colleagues](https://arxiv.org/pdf/1409.7951#page=4) to recompute $\sqrt{\nu_a\nu_p/(\nu_1\nu_2)}-1$. The experiment used relativistic lithium ions. Under the common rate model with opposite light directions the ratio before subtraction is $r(v)/\sqrt{1-v^2}$ in rest units. The data are consistent with unity at the published precision. We propagate the four quoted errors as independent for illustration and defer to the authors on systematics. This is a collinear comparison. Every bounded interval has the required one-dimensional shape. The data cannot settle the triangle condition on other rays, the matrix identification, the number of directions or the dynamics above.

For the established geometry see [Papadopoulos and Troyanov](https://arxiv.org/abs/1406.6983). The programme treats ellipsoids in [the earlier chapter](https://github.com/thantiklermcirony/bounded-observer/blob/971555ab80befa53dc4dec4a5db85d62d68847a5/papers/capstone/02_horizon.md) and relates smaller records to spacetime in [Echoes](https://github.com/thantiklermcirony/bounded-observer/blob/971555ab80befa53dc4dec4a5db85d62d68847a5/papers/one-law-2026-12-17/ECHOES.md). The [Lean file](../../../../papers/observation-2026-12-24/Inside-R103/Bridge.lean) checks cancellation, calibration, the chord identity, the obstruction inequality, odd trace cancellation and algebraic steps. Interpolation, spectral classification, experimental interpretation and the wave assumptions are outside those proofs.

## 7. Three refinements that remove unnecessary premises

**A small open patch suffices in principle.** If the triangles based in any open box agree, the interpolation proof gives a quadratic there. Along every line through that box it agrees with the polynomial given by the *true* endpoints on a whole interval, hence as a polynomial everywhere on the line. The quadratic therefore still determines the entire front. It does not determine actual clock settings. The rates above are one possible recalibration. An independent requirement of actual pair equality would select them up to one global scale. Finite noisy tests of a small patch cannot be extrapolated this way without quantitative stability. For example the three coefficients $(r^2,r,1)$ cycled as above give $L=r^{-3}$ for every $r>1$. The obstruction can be made small but remains nonzero arbitrarily close to the centre.

**An operational test for square closure.** Let $\mathcal E$ denote trace-orthogonal projection onto $\mathbb R I+S$. Represent the expected velocities of a state $\rho$ by $X_\rho=N\mathcal E(\rho)-I$. If every pure input is available, requiring all these readings to lie in the closed allowed body is exactly positivity of $\mathcal E$. Conversely every point in that body is realized by $\rho=(I+X)/N$. Positivity implies square closure. For $X=\sum_a\lambda_a P_a$ in the unital subspace,

$$
\mathcal E(X^2)-X^2=\sum_a(\lambda_a I-X)\mathcal E(P_a)(\lambda_a I-X)\ \ge0.
$$

Its trace vanishes, so it is zero. In the opposite direction a negative eigenspace of a projected positive input would have its spectral projection in the square-closed subspace. Its trace against the original positive input could not be negative. This proves equivalence. It supplies a reason to check the order assumption against the velocity measurements. A convex hull of velocities need not supply a coherent signal on every boundary ray.

**A stationary replacement for a handed state.** Start with three orthogonal calibrated directions and form $J$ as above. Compare orderings $JA$ and $AJ$ for each member of a complete orthonormal set of spatial axes. With a normalized trace reader the squared difference satisfies

$$
\frac{1}{4N}\sum_a\mathrm{tr}\big([J,A_a]^\dagger[J,A_a]\big)=d-3.
$$

The first three commute with $J$. Each remaining one anticommutes and contributes one. Equivalently, conditional on the derived spatial Clifford law, the orientation made from three axes commutes with the whole spatial sector exactly in dimension three. This is a consistency check given complete access. It cannot exclude an unmeasured direction. For three directions with the mass term present, the normalized two-time trace of $J(t)J$ at rest is $\cos(2mt)$ even in the maximally mixed state. Measuring this correlation still requires access to both frequency signs and the indicated matrices.
