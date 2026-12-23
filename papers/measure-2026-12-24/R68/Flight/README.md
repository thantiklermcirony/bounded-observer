# Recovering the age signal from a finite launch packet

**R68 · Daniel John Murray · Bounded Observer programme**  
[Overview](../README.md) · [Age test](../Ages/README.md) · [Trajectory](../Meeting/README.md) · [Calculation](check.py) · [Results](results.txt) · [Lean](Flight.lean) · [Compiler](Lean-log.txt)

**Question.** What happens if the two energy envelopes and their relative phase at the meeting have to follow from the launch?

Take two quantum alternatives for where the shared excitation sits. They have slightly different masses in flight. Under the explicit propagation and readout assumptions below, the shared age signal survives. The probability of the minus outcome differs from the classical-path prediction by less than $2.47\times10^{-5}$. The calculation also gives a narrow-band case with zero visibility.

## 1. A single pass

Use the classical scale factors of [Meeting](../Meeting/README.md) as a prescribed background. Work in the relative coordinate $\xi=(X_A-X_B)/L$ lifted to the line, with central encounter at $\xi=1$ and zero total momentum. The relative momentum $q=Lp_A=-Lp_B$ is continuous in this model. This describes a first passage to a comparison plane one period away. It does not impose discrete torus modes. Use scaled time $s=t/L$, $s_f=T/L$, $P=2^{34}$ and masses in units of $1/L$.

Specify diagonal positive square-root generators
$$
 h_s(m,q)=\sqrt{m^2+q^2/a(s)^2},\qquad
 e_j(q,s)=h_s(P+5j,q)+h_s(2P-5j,q),\quad j=\pm1.
$$
At launch use equal amplitudes of both alternatives with the same real orbital wave

```math
 g(q)=\sqrt{2/B}\cos(\pi(q-P)/B)\,\mathbf1_{|q-P|\le B/2},\qquad B=1024 .
```

Then $`\|g\|=1`$ and $`\|g'\|=\pi/B`$. The relative position has rms spread $\pi/B$ at launch. We use the positive-energy propagation above as an assumption and neglect particle production, environmental records and feedback of this test wave on the metric.

At $s_f$ refer the incoming waves to the contact origin $\xi=1$. Their phases are $-S_j(q)$ with

```math
 S_j(q)=\int_0^{s_f}e_j(q,s)\,ds-q .
```

The subtraction is the Fourier translation from launch to contact. Omitting it when comparing **different momenta at the same energy** would change the phase.

## 2. Why the phase is stable

Use the unexcited central masses $P,2P$ to define $e_0$. The central trajectory obeys

```math
 \int_0^{s_f}\partial_q e_0(P,s)\,ds=1 .
```

This is precisely the reunion condition. Consequently the first-order momentum term in the propagated phase cancels the translation. The two mass derivatives instead integrate to the two proper durations $U=\tau_A/L$ and $V=\tau_B/L$. Write $S_c=\int e_0(P,s)ds-P$. Taylor's theorem gives
$$
 S_j(q)=S_c+5j(U-V)+R_j(q),\qquad
 |R_j|\le ((B/2)^2+25)/P=\eta .
$$
Indeed $h_s$ is the Euclidean norm of $(m,q/a)$ in this particular Hamiltonian. Its Hessian in $(m,q)$ has norm at most $1/m$ for $a\ge1$. The two bounds add to at most $(P-5)^{-1}+(2P-5)^{-1}<2/P$ and $s_f<1$. This also bounds $|\partial_q S_j|\le2\sqrt{(B/2)^2+25}/P$ on the packet. By the Fourier derivative identity the rms distance of each packet from $\xi=1$ at the encounter is less than $0.00307$ in box widths. A nonzero spread remains. This is a localization estimate, without imposing a hard detection aperture.

## 3. Compare the two channels at equal energy

At the encounter use the [energy-resolved swap](../Ages/README.md) with phase convention fixed at the comparison plane, flat response across the occupied band and no extra channel delay. It is an idealized operation on incident modes at the frozen contact metric, accepting the whole wave. Let $F$ be the increasing function satisfying
$$
 e_-(F(q),s_f)=e_+(q,s_f).
$$
Both branches begin at $3P$ at $q=0$, so the inverse exists for $q>0$. On $|q-P|\le600$ the speed derivatives $\partial_q e_\pm$ exceed one, and the energy difference at equal momentum is below two. Monotonicity then puts the preimages and images of the two supports within two units of the original support. On the padded support $|q-P|\le514$,
$$
 |F-q|<2,\qquad |F'-1|\le\sigma=16/P .
$$
For the derivative divide the two group velocities. Their change is bounded by $\sqrt{2^2+10^2}[(P-5)^{-1}+(2P-5)^{-1}]$ from the Hessian estimate.

Energy normalization divides each amplitude by the square root of its group velocity. Changing the common integration variable back to $q$ gives the **predicted** complex overlap

```math
 Z=\int g(q)\,g(F(q))\sqrt{F'(q)}
         \exp\{i[S_+(q)-S_-(F(q))]\}\,dq .
```

Both real envelopes in this integral are normalized. Their $L^2$ difference is at most
$$
 D=\frac{2\pi/B+\sigma}{\sqrt{1-\sigma}} .
$$
To see this, interpolate between the identity and $F$. The derivative of each intermediate map is at least $1-\sigma$ on the padded support. Integrate the derivative of $g$ along that interpolation, using $|F-q|<2$, then bound $|\sqrt{F'}-1|$ by $\sigma$. Outside the padded support both real envelopes vanish. Their unphased overlap is at least $1-D^2/2$.

On the common support the phase differs from $10(U-V)$ by at most $2\eta$. Since the real envelopes are nonnegative, the chord inequality and Cauchy–Schwarz give
$$
 |Z-e^{10i(U-V)}|\le D^2/2+2\eta<4.935\times10^{-5}.
$$
The minus probability $`(1-\mathrm{Re}\,Z)/2`$ is therefore within $2.47\times10^{-5}$ of the [age formula](../Ages/README.md). This bound uses only the verified scale and duration inequalities. No target phase or fitted energy overlap was supplied.

## 4. Change only the launch bandwidth

[Independent floating-point quadrature](results.txt) evolves the background, solves the equal-energy map, and integrates the differential phase. Each square-root difference is rationalized before summation to avoid subtracting two nearly equal large energies.

| Dimensionless momentum width $B$ | Visibility $\lvert Z\rvert$ | Minus probability |
|---:|---:|---:|
| 1 | 0 | 0.5000000 |
| 8 | 0.828542 | 0.5232377 |
| 64 | 0.996851 | 0.5279582 |
| 1024 | 0.999987 | 0.5280461 |
| 4096 | 0.999999 | 0.5280465 |

At width one the split exceeds 1.6 and each group's speed is below 1.17 in the band, so the energy supports are disjoint. This case has a large launch spread and serves as a mode comparison. It would be a poor localized source. Visibility can be probed by varying the pointer analysis phase. It cannot be estimated from one pointer outcome alone.

**What remains.** The calculation determines the incoming complex overlap for this lifted model. A finite-duration interaction localized at the meeting in a compact space can mix momenta differently. The energy continuum alone is suspect on a literal torus. The next comparison should derive the contact from a spatially localized Hamiltonian with periodic modes, check finite aperture and multiple passages, and include the source's response. The calculation neither proves that the ideal swap is produced by a local force nor establishes experimental agreement.

[Lean](Flight.lean) verifies the cancellation, difference identity and error algebra. The Fourier and Hessian arguments are written here, and the constants use interval arithmetic in [the script](check.py).
