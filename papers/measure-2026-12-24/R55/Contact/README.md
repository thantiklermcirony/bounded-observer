# How a finite packet can give its state to a waiting body

**R55 · A conditional contact model and a localization obstruction**  
[Exact arithmetic](check.py) · [Numbers](results.txt) · [Lean algebra](Contact.lean) · [Compiler log](Lean-log.txt)

The R54 transport schedule asks for 29,472 transfers. Can two finite waves implement a transfer simply by meeting? There is a constructive answer in one spatial dimension. Use an impenetrable equal-mass contact, so the bodies keep their order and the paths of their momenta exchange. The qubit stays on the same body. A compact trial solution controls the entire sequence of overlapping and separating packets without assigning an exact instant at which a swap must fire.

* For a rest mass $M=10^{13}$ in units of $H_0$, half-width $4\times10^{-5}$ in comoving units and moving momentum ratios $1.20$ to $1.25$, the **total transport contribution to any final probability error is below $1.74\times10^{-8}$**. The bound includes a possible positive-band preparation on the line. It allows arbitrary entanglement of the internal labels and includes **4,912 additional meetings of blanks**. Sections 3–4 first give a simpler, heavier example.
* The lighter illustrative mass $10^6$ in R54 fails a particular free-flight test. A slow orbital initially concentrated in such a narrow window can have **less than 41%** of its probability in any window of that width at the end, under the quantitative hypotheses in section 6. The heavy example is sufficient. A minimum feasible mass has not been found.

These are fixed-background statements about a one-dimensional quantum model. The contact law, private channels and perfectly degenerate internal labels are physical assumptions. The model has finite wavelength and a zero-range reflecting boundary. It does not derive that boundary from a finite material barrier. A [separate estimate](../Guide/README.md) includes a coupling to the scalar field.

## 1. A local scattering rule

Use conformal time $\eta$, speed of light and $\hbar$ equal to one. On an unrolled private guide take a two-component kinematic spinor with one-body Hamiltonian

$$
H=-i\sigma_1\partial_x+M b(\eta)\sigma_3 .
$$

The two components determine propagation. Each body has a **separate** degenerate qubit, called its label. For $m=3$ or 4 bodies use the configuration chamber $`x_1<\cdots<x_m`$. Take an antisymmetric extension of the spatial and kinematic spinor arguments to all orders, leaving the tensor factors for the labels in rank order. This extension is a device to impose a boundary condition. There is no claim about the statistics of identical three-dimensional particles.

Precisely, restrict the antisymmetric tensor power of the free one-body evolution to the chamber, multiplying the restricted wave function by $\sqrt{m!}$ to preserve norm. The inverse is extension by signed permutations with the inverse factor. This defines a unitary dynamics. The free one-body propagator exists directly by Fourier transformation and the unitary two-component evolution at each momentum. It has propagation speed at most one, since the current is $\psi^\dagger\sigma_1\psi$ and is bounded in magnitude by the density. Integration on a backward cone gives the support statement.

At a coincidence the two kinematic components in the velocity basis obey

$$
\Psi_{-+}=-\Psi_{+-}
$$

for every fixed label string. Smooth antisymmetric extensions give the relation by interchanging the two spatial and spinor arguments. Only these two components enter the normal current $2(|\Psi_{+-}|^2-|\Psi_{-+}|^2)$, which vanishes. The opposite phases do not depend on labels. There is no interaction at a distance in the transport rule. The full-space representation works for all overlaps, including simultaneous ones. For earlier contact-boundary models see [Lienert on two massless particles](https://arxiv.org/abs/1411.2833) and [Lienert and Nickel on multiple particles](https://arxiv.org/abs/1502.00917). The construction here uses equal-time massive propagation and a prescribed cosmological slicing.

### Why this particular boundary matters

For constant $b$ consider two positive-energy plane waves, momenta $M q_1>M q_2$. Write $\lambda_i=\mathrm{arsinh}(q_i/b)$. In the velocity basis the positive-energy spinor has component ratio $u_+/u_-=\exp(\lambda_i)$. This follows by diagonalizing $q_i\sigma_1+b\sigma_3$. Thus the ratio of the incident $-+$ to $+-$ amplitudes is $`z_*=\exp(\lambda_2-\lambda_1)<1`$. Exchanging the two momenta interchanges those amplitudes.

More generally impose $\Psi_{-+}=B\Psi_{+-}$ for a unitary $B$ acting on the two labels. In this two-wave scattering calculation the reflected label matrix $R$ obeys

```math
z_* I+R=B(I+z_*R),\qquad
R=(I-z_*B)^{-1}(B-z_*I).
```

The inverse exists by $`z_*<1`$. This matrix is unitary by direct multiplication. At $B=-I$, $R=-I$ **at every relative momentum**. The body labels are unchanged, so when read in the straight momentum slots they have exchanged. The two on-shell four-momenta are permuted with no momentum sink. By contrast, $B=-P$ for label permutation $P$ gives $R=-P$ and leaves labels on their original momentum trajectories. Equal-mass kinematics and vanishing normal current alone do not imply state transfer.

The identity $`(I-z_*B)(R+I)=(1-z_*)(B+I)`$ gives $`\|R+I\|\le\|B+I\|`$ uniformly, including finite bands of approaching momenta. This last sensitivity estimate concerns a stationary two-wave channel. The evolving network bound below uses the exact $B=-I$ law. Neither a finite barrier transmission probability nor an uncalibrated spin phase may be silently added to that bound.

## 2. A schedule with actual overlap windows

Use the R54 background

$$
z=(b^3-1)/3+2\log b,\qquad d\eta=\frac{b}{b^3+2}db,\qquad 0\le z\le11/2 .
$$

The [rational replay](check.py) gives $1\le b<2.32$ and total conformal duration $`0.26<T<0.44`$. A trial center with signed comoving momentum ratio $q$ moves at $X'=q/\sqrt{q^2+b^2}$, prime denoting conformal time. Write $D_q$ for the corresponding distance for $q>0$. A noncentral site lies at $d$ between $1/400$ and $\sqrt3/50$. Give **each** noncentral wire its own guide. Use two resting orbitals at $0,d$ and an outward orbital passing zero at $z=5/16$. The receiving laboratory A also has an inward orbital crossing $d$ at $z=49/16$. These choices delay both first crossings by $1/16$ relative to the point schedule, keeping overlaps outside the active windows. The moving centers are fixed by back-propagation to launch. There is no later injection.

For every $6/5\le |q|\le5/4$, the following are strict lower bounds on distance.

| Interval in $z$ | Distance | Use |
|---|---:|---|
| $1/4$ to $5/16$ | 0.00504 | Preparation ends before outbound contact |
| $5/16$ to $1$ | 0.04942 | All sites reached before B drives |
| $3$ to $49/16$ | 0.00166 | A finishes sensing before pickup |
| $49/16$ to $5$ | 0.03673 | All hub returns before decoding |

With packet radius $a=10^{-4}$, every listed guard distance or excess over the farthest site exceeds $10a$. Sites are more than $20a$ from the hub. The centers of the two moving blanks on A cross once between $z=1$ and 2 beyond the site. The replay compares the fastest outbound with the slowest inbound at 1. At 2 the slowest outbound has passed 0.100 and every inbound center is below 0.071. Both blanks are there after delivery and before pickup. They must be counted even though neither carries data.

| Active stage | Orbital order from left to right in A | Location of rank two |
|---|---|---|
| Preparation through $1/4$ | outbound, hub, site, inbound | hub |
| Sensing, 2 to 3 | hub, site, inbound, outbound | site |
| Decoding and writing, 5 to $11/2$ | inbound, hub, site, outbound | hub |

For B omit the inbound blank and use the site during 1 to 2. **The information-bearing body is always rank two.** This accounts for $4912(4+2)=29472$ useful exchanges, $4912$ blank exchanges and $4912(4+3)=34384$ orbital packets. The central register at each hub stays home. No measurement, coincidence trigger, or postselection tells a qubit when to leave.

The guides are lines in this model. A finite version for compact launch data uses the interval $[-3/4,3/4]$ with local reflecting ends outside the support cone. All starting centers have magnitude below $0.21$, and $0.21+a+T<0.75$. In the side-$`1/5`$ torus the guide follows the radial line modulo the period. **Repeated passages through the same spatial point require distinct uncoupled guide segments**, even on one route. Distinct routes also require isolated ports. Without this assumption co-located segments could interact. The proof does not apply to a single short periodic wire with no segment labels.

## 3. Compact approximate solutions with an explicit error

Let $f$ be the unit-normalized real profile proportional to $(1-(x/a)^2)^3_+$, translated in the formulas below to $x-X(\eta)$. It is twice continuously differentiable at its boundary. Squaring and integrating the polynomials gives

```math
\|f'\|_2<2/a=L_1,\qquad \|f''\|_2<7/a^2=L_2 .
```

For a moving or resting packet define

$$
\omega=\sqrt{b^2+q^2},\quad v=q/\omega,\quad
\theta=\arctan(q/b),\quad \alpha=\theta'/2=-q b'/(2\omega^2),\quad
u=(\cos(\theta/2),\sin(\theta/2)),\quad
w=(-\sin(\theta/2),\cos(\theta/2)).
$$

These are real orthonormal eigenvectors of $q\sigma_1+b\sigma_3$ with eigenvalues $\omega,-\omega$. Also $u'=\alpha w$, $w'=-\alpha u$ and $(\sigma_1-vI)u=(b/\omega)w$. Include the first correction, which rotates with the changing background,

```math
A=\frac{\alpha}{2\omega},\qquad B_1=\frac b{2\omega^2},\qquad
\phi=e^{iM(qx-\int_0^\eta\omega\,d\eta')}
\left[u f-\frac{i}{M}w(A f+B_1 f')\right].
```

On $uf$ the defect $i\partial_\eta-H$ after removing the phase is $i w(\alpha f+(b/\omega)f')$. The correction contributes its negative through the eigenvalue gap $2M\omega$. Only derivatives of the correction remain. Using $`\|\sigma_1-vI\|\le2`$ gives

```math
M\|(i\partial_\eta-H)\phi\|_2\le
 |A'|+|\alpha A|+
 (|B_1'|+|\alpha B_1|+2|A|)L_1+2|B_1| L_2 .
```

Indeed $b'=b^2+2/b<7$, $|b''|<35$ and $|\omega'|<7$. Differentiation gives $|\alpha|<5$, $|\alpha'|<84$, $|A|\le5/2$, $|B_1|\le1/2$, $|A'|<60$, $|B_1'|<11$. Thus the right side is at most

$$
D=80+20L_1+L_2=700400080 .
$$

At every time $`\|\phi\|\ge1`$. The absolute derivative of its norm is bounded by the defect because $H$ is symmetric. The normalized trial packet therefore has defect at most $2D/M$. No expansion in small speed was used. The much smaller scale $1/(M|q|)$ of an outward wave coexists with this finite envelope.

## 4. From one packet to an entangled network

Take the exterior product of the normalized trial orbitals in each channel, restrict to its chamber with the normalization above, then tensor the channels. At preparation and final read the orbitals within each guide have disjoint supports, so these trial states have norm one. At intermediate times an exterior product has norm at most the product of the norms by the Gram determinant inequality. This holds even when two packet supports overlap completely. The derivative defect is a sum replacing one orbital at a time by its defect, with no factorial loss. Changing the order of disjoint orbitals can give a common sign independent of the qubit state.

The controls must act on the correct bodies during their windows. One precise sufficient implementation in this model uses a label operator times a smooth occupancy factor equal to one inside radius $a$ of the specified register position and zero beyond $2a$, summed over bodies in that private channel. On the trial support this picks out rank two exactly where needed. For multi-register operations use the corresponding products at the hub. During collisions the affected control is off. Include any ideal label and reference evolution in the trial vector. On its support the control part of the Schrödinger equation then cancels identically. This argument is immediate for bounded time-integrable generators. For unbounded external field controls it requires a unitary evolution and trial vectors in the generator domain with that same action. The field coupling and the finite-size hub operations themselves are assumptions about the apparatus.

Duhamel's inequality for the exact unitary and this trial path bounds the final vector norm error by

```math
\epsilon_{\rm flight}\le 34384\,\frac{2TD}{M}.
```

This is a whole-route bound, valid with an arbitrary initially entangled label and reference state independent of the orbital preparation. At the trial endpoint the positions decouple from the desired logical output. Tracing them out costs no extra factor in trace distance. With $M=10^{20}$ the bound is below $2.12\times10^{-7}$. This is smaller than the $10^{-6}$ transport allowance. Dividing by the number of useful meetings yields a comparison scale, **not** an individually measured diamond norm for each contact.

### Positive-energy preparation and cost

The local Dirac dynamics retains both energy branches. A compact trial spinor is not strictly positive energy. On the full line one may project the initial motion onto the instantaneous positive band. At $b=1$ the spectral projector is

```math
P_+(q)=\tfrac12(I+(q\sigma_1+\sigma_3)/\sqrt{1+q^2}),
\qquad \|\partial_q P_+\|\le1/2 .
```

The leading spinor's rejected norm is at most $L_1/(2M)$ by Fourier translation and Plancherel. The correction costs at most $(5/2+L_1/2)/M$. Applying this projector to each orbital and renormalizing the total projected state costs at most twice the sum of the rejected norms, below $1.38\times10^{-11}$. The bound follows by multilinearity and contraction of each exterior factor. Together with flight this gives the claimed $2.2\times10^{-7}$. On a finite guide use the compact launch variant without claiming exact positive-band preparation. No strict positive-energy projection is imposed during propagation. A model forbidding negative-frequency admixtures at every time would require different dynamics.

The leading positive-particle energy scale of the traveling apparatus is bounded by $2M$ per carrier, or $6.8768\times10^{24}$ in units of $H_0$ in total, using the central momenta. This is an estimate for the orbital centers. It excludes the energy of preparation, guides, supports, control fields and the cosmological response. The example raises the mass by fourteen orders relative to the R54 illustration. Small error in the labels gives no bound on the gravitational response of a highly concentrated beam.

## 5. A sharper packet at mass $10^{13}$

The large mass in the preceding elementary bound is avoidable. Repeating the transport correction gives **total error below $1.74\times10^{-8}$ at $M=10^{13}$** with a smaller radius $`a_*=1/25000`$. For the compact launch without a positive-band projection, the flight error alone is below $8.1\times10^{-11}$. The schedule and contact count are unchanged. The resulting leading particle energy scale is at most $6.8768\times10^{17}$, still excluding infrastructure and gravitational response.

Here are the recursion and the finite certificate. Use the same oscillatory phase as above and the moving coordinate $y=x-X(\eta)$. Write $D_y=\partial_y$, $c=b/\omega$, and let a dot differentiate at fixed $y$. Take $f$ proportional to $`(1-(y/a_*)^2)^{18}_+`$ with unit norm. Put $g_0=f,\ h_0=0$ and form

```math
\begin{aligned}
 h_{j+1}&=\frac{\dot h_j+\alpha g_j+c D_y g_j-2v D_y h_j}{2\omega},\\
 g_{j+1}(\eta)&=\int_0^\eta (\alpha h_{j+1}-c D_y h_{j+1})\,d\eta' .
\end{aligned}
```

Replace the bracket in the trial solution by $\sum_{j=0}^8(-i/M)^j(u g_j+w h_j)$. Every term has the same compact support. In the rotating basis the two rows of the transport operator are $\dot g-\alpha h+cD_y h$ and $\dot h+\alpha g+cD_y g-2vD_y h$. The first vanishes by construction. Each second row cancels against the eigenvalue gap at the next order. The only defect has norm at most $`6\|h_9\|_2/M^8`$ since $\omega<3$. This is an exact finite identity. It does not assume that the series converges.

For reproducibility the last section of [check.py](check.py) bounds the $L^2$ norms of $\partial_\eta^d D_y^m g_j/d!$ and the same derivatives of $h_j$ by numbers $G_{j,d,m},H_{j,d,m}$. Use scalar absolute values for time-dependent coefficients. Products use convolution of the normalized time derivatives, summing absolute upper bounds. A time derivative replaces entry $d$ by $(d+1)$ times entry $d+1$. The integral in $g$ costs $0.44$ at order zero and shifts the integrand entry $d-1$ to $d$ with factor $1/d$ otherwise. The largest required spatial order of $f$ is 17. All these norms are bounded by exact polynomial integration and integer square roots.

The scalar derivative bounds start from $b,\omega\le3$ and $1/b,1/\omega\le1$. Use $b'=b^2+2/b$ and $\omega^2=b^2+q^2$ successively. In order $d>0$ isolate the unknown derivative of $\omega$ by dividing by $2\omega\ge2$. For a reciprocal, isolate its unknown derivative in the product with the original function, dividing by a value at least one. At order zero use $|\alpha|\le5,\ |c|,|v|\le1$. The certificate gives

```math
L=\sum_{j=1}^8 (G_{j,0,0}+H_{j,0,0})/M^j<0.00046,\qquad
\epsilon_{\rm flight}\le
\frac{2(34384)(0.44)\,6 H_{9,0,0}}{(1-L)M^8}.
```

The denominator comes from the norm lower bound $1-L$. Positive-band projection at launch also admits a sharper bound. At $b=1$, the term $-i w B_1 f'/M$ contributes $\xi\partial_q u$ in the Fourier spinor, where $\xi$ is momentum offset divided by $M$. Taylor's theorem and $`\|\partial_q^2u\|\le1`$ leave rejected norm at most $`\|f''\|_2/(2M^2)`$ for the sum of this term and the leading term. Indeed $|\partial_q\theta|,|\partial_q^2\theta|\le1$. The $A$ term contributes at most $5/(2M)$. Every $g_j(0)=0$ for $j>0$, so for $j\ge2$ use the improved launch bound
$`\|h_j(0)\|_2\le(H_{j-1,1,0}+2H_{j-1,0,1})/2`$.
Add those terms divided by $M^j$ and multiply the whole rejected norm estimate by $2(34384)/(1-L)$ for normalized packets and final projection. The result is below $1.73\times10^{-8}$.

This refined estimate is for the same private one-dimensional contact model. In particular it does not supply an orbital error for a three-dimensional position-controlled gate or a bound on a dynamical metric.

### What the model has paid for

In one dimension an ordered contact disallows bypass. In a transverse continuum two narrow packets can miss. A spin-dependent boundary can exchange the logical state back, as the exact $B=-P$ case shows. The calculation assumes ideal confinement and a separate label with no kinematic spin splitting. It neither proves confinement at these momenta nor controls excitations of extra transverse modes. A first-quantized Dirac system is also not a positive-energy many-body quantum field theory. These distinctions matter if one tries to interpret a boundary condition as real matter.

## 6. An obstruction at the R54 illustrative mass

Consider a **free resting orbital** on the same line through $0\le\eta\le T$. Let $M_0=10^6$, $Q=0.1$, and $P_Q$ select the initial positive band and $|q|\le Q$. Let $I,J$ be arbitrary intervals of length at most $2a$ with $a=10^{-4}$. Suppose a unit vector $\psi$ satisfies

```math
\|(1-P_Q)\psi\|\le0.01,\qquad
\|(1-\mathbf1_I)\psi\|\le0.01.
```

Then $`\|\mathbf1_J U(T,0)\psi\|<0.64`$ for the exact free propagator. The associated capture probability is below $0.4096$. This rules out keeping a slow freely evolving rest slot that sharp at both endpoints. It leaves open traps, refocusing, broader ports, different bands and different masses.

**Proof.** On each Fourier mode in the band approximate the propagated positive spinor by $u_T(q)\exp(-iM_0\int\omega)$ times its initial positive amplitude. The same correction as in section 3, with no envelope derivatives, costs $5/(2M_0)$ at each endpoint and at most $80T/M_0$ in between. Thus the operator error on the band is below $41/M_0$, uniformly by Fourier unitarity. The resulting approximate operator, including the initial projection, has matrix kernel

```math
K(y)=\frac{M_0}{2\pi}\int_{-Q}^Q e^{iM_0 g(q)} U_q\,dq,\qquad
g(q)=qy-\int_0^T\omega(q,\eta)\,d\eta,\qquad U_q=u_T(q)u_0(q)^\dagger .
```

We have $`\|U_q\|=1`$, $`\|\partial_qU_q\|\le1`$ by differentiating $\theta/2$, and

```math
-g''=\int_0^T b^2/\omega^3\,d\eta
\ge T/[2.32(1+Q^2)^{3/2}]>0.1.
```

Put $\rho=1/2000$. The set $|g'|\le\rho$ has length at most $2\rho/0.1$. On either remaining interval integrate by parts once. The two reciprocal derivative endpoint terms plus the variation of $1/g'$ cost at most $2/\rho$ per interval, since $g'$ is monotone of one sign there. The amplitude derivative adds at most $2Q/\rho$ altogether. Therefore

```math
\sup_y\|K(y)\|
\le \frac{M_0}{6}
\left[\frac{2\rho}{0.1}+\frac{4+2Q}{M_0\rho}\right]<3067.
```

Cauchy–Schwarz on the initial and final windows costs $2a$ times this kernel bound. The two discarded input parts each cost at most $0.01$, since the projected approximate operator is a contraction. Adding the band approximation error gives final norm below $0.64$. This argument applies to one free orbital, even with a reference. It does not bound a general interacting receiver.

## Replay and scope

Run **python check.py** with standard Python 3. The program brackets the scale by a positive log series with a geometric remainder, then bounds travel by monotone rectangle sums with integer square roots. It checks the numerical estimates by rational arithmetic and integrates the envelope polynomials exactly. The decimal output is for inspection. [Contact.lean](Contact.lean) verifies ten algebraic steps, including the spinor cancellation, network arithmetic and kernel-to-window obstruction. The propagator, norm and oscillatory integral arguments are analytic proofs above. No contact fidelity or laboratory realization has been measured.
