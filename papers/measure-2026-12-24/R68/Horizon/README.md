# Can one reader reach the whole experiment before its clock stops?

**R68 · Communication, energy and the expanding clock**  
[Original constrained fields](../../R67/Inside-Recoil/Mix/README.md) · [Volume deadline and packet](../../R67/Inside-Recoil/Volume/README.md) · [The grid](../../R67/Inside-Recoil/Network/README.md) · [Carrier model](../../R66/Patch/README.md) · [Checks](check.py) · [Output](results.txt) · [Lean](Horizon.lean) · [Transcript](Lean-log.txt)

The original homogeneous example has enough time for the clock to cross its pulse. Give it the grid of the separate communication example and **even a light signal falls short of the nearest site**. Expanding the apparatus at lower density helps until the energy of the apparatus itself prevents the clock from finishing. For a specified class of sources one can calculate both limits and exhibit a family between them.

This is a test of joining two models. The earlier grid had no gravitational deadline. The earlier homogeneous experiment had no grid. Neither claimed to perform this combined task. The phase distinguishes three internal kinetic laws on the same spatially flat background class.

## 1. The accounting rule

Use the expanding unit-coordinate three-torus with scale factor $a$, $\alpha=\log a$, $V=a^3$, $8\pi G_{\rm N}=c=\hbar=1$ and vanishing cosmological constant. Keep the notation $h,P,Q,R,y,G=1/f^2$ of [Volume](../../R67/Inside-Recoil/Volume/README.md). Here $P$ is the positive incoming momentum in kinetic distance, **for the whole homogeneous system**. It is distinct from the momentum at an individual site of [Autonomous](../../R67/Inside-ChargeTransfer/Autonomous.md). Put

$$
 B^2=P^2+Q^2+R^2,\quad L(a)=2Ja^2+2Ma^3,\quad e(a)=\sqrt{B^2+L(a)} .
$$

Add nonnegative total comoving rest mass $M$ and freely streaming radiation with total physical energy $J/a$. Both are present from launch through readout. For instance, put one site of mass $m$ and six equal-energy null carriers per cell, one along each signed axis. A common uniform random translation of the periodic array makes the **expectation** of each source spatially uniform. Opposite momenta cancel and the pressure of the six streams is one third of their energy density. Internal messages have degenerate energies, so their label gates leave the prescribed trajectories and stress unchanged. This is the source prescription of [Patch §2](../../R66/Patch/README.md) on a torus. It prices the streams even when they carry blanks. Discrete individual realizations have inhomogeneous sources.

First use the flat member $G=1$. The signed mixing is removed in the common kinetic coordinate as in [Mix](../../R67/Inside-Recoil/Mix/README.md), leaving the angle shifted. Write $t$ for proper time. The homogeneous field density is $B^2/(2a^6)$. The constraint and the two measurable rates give

```math
 \rho=\frac{B^2}{2a^6}+\frac{J}{a^4}+\frac{M}{a^3},
 \qquad
 \dot\alpha=\frac{e(a)}{\sqrt6\,a^3},\qquad
 \dot y=\frac{P}{h a^3},\qquad \dot\eta=\frac1a .
```

Here $\eta$ measures conformal distance, the greatest coordinate length light can travel. In particular the gravitational momentum changes with $a$. Holding it fixed after adding the streams would miss the effect. Use the same deadline as Volume, measured from $a_0$,

$$
 \tau=\frac{\sqrt6}{h}\log\frac a{a_0},\quad
 v=\frac PB,\quad \tau_f=9/v,\quad
 A=\log\frac{a_f}{a_0}=\frac{9h}{\sqrt6 v}.
$$

Define the reference advance $x$ from zero by $dx/d\tau=P/e(a)$. In the flat member this is the exact classical advance of $y$. For all three laws it will also track a quantum comparison packet. A site can calculate $x$ from a local volume reading in a marked homogeneous material with given calibration. The key cancellation is

$$
 \frac{d\eta}{d\tau}=\frac{h a^2}{e(a)},\qquad
 \boxed{\ \frac{d\eta}{dx}=\frac{h a^2}{P}\ } . \tag{1}
$$

The same energy slows both rates per unit expansion. But how much expansion occurs per clock step still depends on that energy.

**First numerical failure.** Take the published $h=1/8$, $Q=8192$, $R=0$, $P=2048Q=2^{24}$ and $V_0=P$, hence $a_0=256$. In the absence of added loads the entire flight allowance is

```math
 \eta_f=\frac{\sqrt6\,a_0^2}{2B}(e^{2A}-1)=0.007203396\ldots .
```

Positive loads can only shorten it at the same volume deadline. The shortest nearest-neighbor spacing of the $32\times16\times16$ regular grid is $1/32$. This excludes even a one-hop return of new information in that classical geometry. Section 5 checks the sensitivity to the quantum packet's energy width.

## 2. A necessary price independent of the launch size

The incoming packet of the previous experiment occupies $[-5,-4]$ in $y$. For a conservative schedule reserve the interval from $x=1$ to $x=8$ for the entire passage from $y=-3$ to $y=3$, including common ramps. Require a fresh input at the root at launch to affect a site at shortest coordinate distance $D>0$ by $x=1$. A protocol that can spread a computational label chosen at the root has this property. The grid contains the torus antipode at $D=\sqrt3/2$. Preinstalled shared randomness or entanglement cannot transmit a new choice outside its light cone. A fixed initial global preparation with no such dependence is a different task. Other pulse windows change the constants below.

**Deadline theorem.** Any such preparation reaching $x=8$ by $\tau_f$ must obey

$$
 X=\sqrt{DP/h},\qquad
 \boxed{\ 49(2J X^2+2M X^3)\le15 B^2\ } . \tag{2}
$$

Indeed, let $a_1$ be the radius at $x=1$. By (1), $D\le h a_1^2/P$, so $a_1\ge X$. The first unit uses at least $B/P$ of $\tau$. The next seven units each use at least $e(a_1)/P$. Thus $7 e(a_1)\le 8B$. Square and use monotonicity. The flat member alone enforces this necessary condition for a protocol claiming all three laws.

**Even without the deadline**, the same task with freely expanding positive sources requires

$$
 \boxed{\ 49h^2(2J X^2+2M X^3)\le6P^2\ } . \tag{3}
$$

For $a\ge a_1$, $e(a)\ge(a/a_1)\sqrt{L(a_1)}$. If $L(a_1)>0$, the entire remaining reference advance satisfies

```math
 x_\infty-1=\frac{\sqrt6 P}{h}\int_{a_1}^\infty\frac{da}{a\,e(a)}
 \le\frac{\sqrt6 P}{h\sqrt{L(a_1)}} .
```

Seven more units must fit. Zero load satisfies (3) directly. For pure radiation the integral gives exactly $`\sqrt6 P\,\mathrm{arsinh}(B/\sqrt{L(a_1)})/(hB)`$ for the remaining advance. For pure dust the same expression has a further factor $2/3$. The field can run out of motion even though the spacetime has unlimited future conformal distance.

For the preceding momentum, if $M=8192$ in the chosen units, dust alone violates (2) by a factor over 234 and (3) by a factor over 9. No change of launch volume fixes this particular schedule. The example assigns one unit of rest mass per site. There is no deduction of a universal mass per memory. The stress law matters, as do the times when the equipment is present.

**A return obstruction even with prearranged inputs.** Suppose a remote event at $x=8$ must still be able to change the root's answer, at distance $D$, by the original deadline. Since $x_f\le9$, equation (1) requires $D\le h a_f^2/P$ and $a_0\ge X\exp(-A)$. Since $8e(a_0)\le9B$, it follows that

$$
 64 L(X\exp(-A))\le17 B^2 . \tag{2R}
$$

The same dust example violates even (2R) by a factor over 50. This applies to a late local intervention or a physical payload that must leave the remote location that late. A phase determined earlier or fixed by a common law visible already at the reader need not obey this particular information requirement. The result makes no assumption about how the earlier correlations were prepared.

For moving massive carriers with conserved comoving momentum magnitudes $p_i$ and rest masses $m_i$, add $2a^2\sum_i\sqrt{p_i^2+m_i^2a^2}$ to $L$ if these are additional sources. This follows by multiplying the usual energy $\sqrt{m_i^2+p_i^2/a^2}$ per carrier by $2a^3$. Assume homogeneous, isotropic expected stress again. The added term is increasing and grows at least quadratically, the two properties used in the bounds. Such carriers also travel more slowly than light. Counting a material payload both as stationary dust and as an additional moving source would overcharge it.

## 3. Matching the powers and paying for communication

For a constructive upper bound assume $`0<h\le1/8`$, $P\ge32|Q|$, $R=0$ and choose

$$
 a_0^2=24P/h,\qquad 289 L(a_0 e^A)\le35 B^2 . \tag{4}
$$

Then $17e(a_f)\le18B$, and integrating $dx/d\tau$ gives $8.5\le x_f\le9$. Each unit of $x$ buys at least 24 units of reference conformal reach. In §4 we use that reach for an actual routing schedule.

With fixed $D>0$ and $B/P$ bounded above and below, the necessary bounds and these sufficient choices have matching powers. The table gives the scale of the largest affordable loads, up to constants. A joint sufficient condition requires small enough prefactors for their sum.

| Time allowed | Radiation parameter $J$ | Total rest mass $M$ |
|---|---:|---:|
| Original volume deadline | $P h$ | $`\sqrt P\,h^{3/2}`$ |
| Free choice of deadline | $P/h$ | $\sqrt{P/h}$ |

For the second row keep the same $a_0$ and impose $B^2+L(a_0\exp(1))\le6P^2/(81 h^2)$. Integrating $dx/d\alpha$ up to one unit of log expansion would give at least nine units of advance. Stop at $x=8.5$. The condition holds with sufficiently small load prefactors in that row. Thus the unlimited-time powers can already be attained with bounded log expansion. The earlier deadline, by contrast, shrinks as $O(h)$ in log scale.

For the [equal-area pulse](../../R67/Inside-Recoil/Mix/Price.md) with $Q\asymp h^{-3}$, suppose one uses $N\asymp Q$ sites on a grid of comparable side counts. Under the original deadline and $P\gtrsim Q$, the requirement on $P$ scales as the largest of $Q$, $J/h$ and $M^2/h^3$. Three implications follow.

* With negligible loads, $P\asymp h^{-3}$ can suffice. The launch radius in (4) scales as $h^{-2}$.
* A chosen carrier budget of six packets per site, each priced at a constant times the inverse physical spacing, gives $J\asymp N^{4/3}$. This alone requires $P$ of order at least $h^{-5}$. That packet pricing is an extra assumption.
* Fixed positive mass per site gives $M\asymp h^{-3}$ and requires $P$ of order at least $h^{-9}$. This power also suffices for the geometry with the Patch choice $J=M a_0/16$, since at (4) the launch radiation energy is then $1/16$ of the rest energy. At that scale $a_0\asymp h^{-5}$ and $\rho_0\asymp h^{12}$. Allowing a later deadline lowers the required momentum power for this dust example to $h^{-5}$.

These are prices for the specified distributed architecture. A larger homogeneous charge held in fewer sites or a prearranged input changes the question.

## 4. How to issue a fresh instruction and collect the answer

The reference schedule uses $G=1$. It must also work with $\cos s$ and $\cosh s$ as profiles $f(s)$ without knowing which one is present. With the same initial kinetic momentum, the true conserved homogeneous field energy parameter squared is $B^2+Q^2(G_0-1)$, where $G_0$ is the incoming $G$. Distinguish reference conformal distance $\eta$ in (1) from actual $\eta_{\rm act}$. On the increasing classical trajectory,

$$
 \left(\frac{dy}{dx}\right)^2=
 \frac{1+Q^2(G_0-G)/P^2}{1+Q^2(G_0-1)/(B^2+L)},\qquad
 \frac{d\eta_{\rm act}}{d\eta}=
 \left(1+\frac{Q^2(G_0-1)}{B^2+L}\right)^{-1/2}.
$$

Over the Volume extension $`0<G\le2`$, so the numerator and denominator of the first expression differ from one by at most $1/512$ and $1/1024$, respectively. Consequently $255/256\le dy/dx\le257/256$, the displacement mismatch up to $x=9$ is at most $9/256<1/16$, and actual conformal distance is at least $0.99$ times reference distance. Even granting an initial translation by up to $1/16$ in either direction of the incoming interval $[-5,-4]$, all these trajectories lie before the ramps through $x=7/8$ and beyond them from $x=65/8$. The common law-independent schedule has a margin at both ends. It presumes marked, calibrated material and an initially incoming clock. It does not reset arbitrarily misaligned clocks.

Use the line, plane and volume sweeps of [Network](../../R67/Inside-Recoil/Network/README.md) with the carrier collisions of [Patch](../../R66/Patch/README.md). The following steps operate on labels, given a common phase-writing operation between the sweeps.

1. Reserve one sweep to broadcast a fresh request and one reverse sweep for acknowledgments. Each site responds after its descendants have replied. The marked sites can share a trial identifier and confirm readiness. This uses ordinary control labels with their own blank registers.
2. Use a third sweep to spread the root's computational label coherently. At departure add the parent's value modulo three into a blank flying register. At arrival swap it into the blank child. Superposition produces a correlated state by linearity.
3. Write the phases. Then in reverse order send each child label back on a blank return carrier, clearing the child by a swap. At the parent subtract its label from the returned register. On the equal-label subspace this clears the flying register and leaves the accumulated relative phases on the root. This collects phase information. No net angular charge has to travel back to the root.

For axis $i$ with $n_i$ equally spaced sites, one hop spans $d_i=1/n_i$ of coordinate distance. Assign each layer $2.1d_i$ of **reference** conformal distance. The site computes slot boundaries using only its calibrated local volume and known parameters. Each uniform stream crosses all sites at the same instants along its direction. At the first crossing after the slot opens the sender uses a blank register. The receiver takes the second crossing in that slot. One wait and one hop fit since $0.99(2.1)>2$. Orders at a coincident boundary can use a common half-open convention. Carriers continue in the same directions after their gates. No velocity or flight duration depending on the unknown law is programmed.

The 61 layers of a single sweep, each with disjoint edges, cost $2.1(31/32+15/16+15/16)=5.971875$. Three sweeps cost $17.915625<24(7/8)=21$ before the ramps. The return costs less than $24(8.5-65/8)=9$. The same inequalities hold for large cubic grids since the cost per sweep stays below $6.3$.

**How closely must the sites agree?** There is also a version with small timing errors. Suppose each local reading of reference conformal distance is continuous, increasing and accurate within $0.01\min_i d_i$ throughout. Leave $0.1$ of reference distance unused at the start of both preparation and return, well within the slack. Use one extra flying flag independent of the data. In a slot of hop length $d$, arm the sender at local offset $0.03d$ and mark the first departing carrier. The receiver watches its whole slot and accepts only the marked arrival. In units of $d$, the arm time is between $0.02$ and $0.04$. The arrival occurs by $0.04+2/0.99<2.09$, inside every receiver's slot. Successive layers remain ordered. At most three crossings occur at a receiver per slot since the actual reach in it is at most $2.12d/0.99<3d$. Swap each incoming flag into a separate blank receipt register and condition the local operation on that register. These receipts can be retained without revealing the computational label on a branch-independent geometry. This replaces exact alignment with a finite tolerance and additional storage. The required absolute accuracy in this construction decreases in proportion to the smallest spacing as grids grow.

The protocol assumes ideal gates, a calibrated material volume, marked addresses, blank registers, the six streams already in place and an incoming state. Any loss in transporting the labels or finite gate stress would need its own analysis. The request and acknowledgment establish causal contact. They cannot produce the initial homogeneous state from scratch.

**A paid example.** At $Q=8192$, $h=1/8$, take $P=2^{62}$, $M=8192$, $J=Ma_0/16$ and (4). Every carrier has positive initial energy $1/96$. The launch radius is about $2.976\times10^{10}$ in the chosen units. The final to initial volume ratio is about $3.96632$. The end load $L(a_f)/B^2<0.086387$ passes (4). The total launch density, including the homogeneous packet bound below, is less than $1.6\times10^{-26}$. Direct quadrature gives $x_f\simeq8.802$. This illustrates how expensive dilution can be. The choice of $P$ is sufficient and deliberately generous.

### Can the serial reader use this very same budget?

**No, if a single causal carrier must visit the sites in order.** The [moving reader](../Front/README.md) operates on a graph with its own time. Embedding its outward and reverse route in this physical grid would require coordinate travel of at least $S=2(8192-1)/32>511$ just for the intersite hops. Even dropping all loads, the paid geometry above permits less than 367 in the entire window, by the formula in §1 with $a_0^2=24P/h$, $B\ge P$ and $\exp A<1.6$. The parallel sweeps use many carriers at once.

More generally a serial trip of length $S$ inside the window implies $S\le9 h a_f^2/P$ by (1). If it also needs $x_f\ge8$, then $64L(\exp(-A)\sqrt{SP/(9h)})\le17 B^2$ as in (2R). With $B/P$ bounded, this requires $P$ at least of order $M^2 S^3/h^3$. A comparable-sided grid of $N\asymp h^{-3}$ sites has $S\gtrsim N^{2/3}$ for a single tour. With fixed positive mass per site the necessary power rises from $h^{-9}$ to **$h^{-15}$**. This comparison requires a serial spacetime path and the common clock deadline. A delocalized graph amplitude does not by itself supply such a path. The result tests one proposed identification of the two experiments.

The intersite flight budget alone can be repaired at that power. For a factor $b\ge1$ replace $(P,a_0,J)$ by $(b^3P,b^2a_0,b^2J)$ at fixed $M$. At equal relative expansion, $L/P^2$ stays constant and $h a^2/P$ increases by $b$. The log expansion deadline can only decrease. The paid example even satisfies $289 L(a_f)<35P^2$, so its time bound survives. With $b=1024$ the momentum becomes $2^{92}$ and the shorter return window buys at least $9b$ in reference distance. All 8191 successive intersite slots in one direction cost at most $2.1(8191)/16<1076$. This prices the intersite relay only. Internal rail propagation, storage and a common generator for the two models remain separate problems.

## 5. What survives for the homogeneous quantum clock

The flight calculation above uses classical homogeneous trajectories. A separate estimate is possible for the **same loads and deadline** in the quantum homogeneous reduction. Treat dust and radiation as prescribed conserved homogeneous sources, with no packet-dependent change of their numbers, momenta or internal energies. Use the ordering of Volume, the same incoming packet and the same branch phases $M_j$ there. In that transformed representation set

```math
 A_0^2=p_y^2+h^2(Q^2G+R^2),\qquad
 A_\tau=\sqrt{A_0^2+h^2 L(a(\tau))},\qquad
 H_j(\tau)=M_j A_\tau M_j^* .
```

This follows by adding $L$ under the classical expanding square root before using that ordering. The $A_\tau$ commute by spectral calculus and have a common domain on the finite interval. Hence the transformed exact propagator is $`\exp(-i\int_0^\tau A_r\,dr)`$. For the approximate evolution put

$$
 k=hP,\quad \mathcal D=p_y-k,\quad E_\tau=h e(a),\quad
 U=\frac{h^2 Q^2}{2k}(G-1),\quad v_\tau=k/E_\tau,\quad
 C_\tau=v_\tau(\mathcal D+U).
$$

Exactly $A_\tau^2-E_\tau^2=2E_\tau C_\tau+\mathcal D^2$. The first-order evolution generated by $E_\tau+C_\tau$ is a translation through $x=\int v_\tau d\tau$ with a phase from $U$ and a common scalar phase. In particular **slowing the clock leaves the phase along a given translation unchanged**. The support of the comparison packet at $x_f\ge8.5$ starts at $3.5$ or higher. It is entirely beyond the ramps. The common taper and the sign design therefore retain the completed relative phases of Volume.

Here are explicit bounds to reproduce the error estimate. Follow [Volume §§3–4](../../R67/Inside-Recoil/Volume/README.md) on its support tube. Put $`s_*=Q^2h^4/k`$ and $`m_*=72s_*`$, $`n_*=30s_*`$, $`t_*=25s_*`$, which bound $|U|,|U'|,|U''|$. For the comparison packet $\psi_\tau$ define

```math
\begin{aligned}
 d_1&=3\pi+2m_*, &d_2&=d_1^2+2n_*, &
 d_3&=d_1^3+6n_*d_1+2t_*,\\
 z_0&=d_1+m_*, & z_1&=d_2+m_*d_1+n_*,&
 z_2&=d_3+m_*d_2+2n_*d_1+t_* .
\end{aligned}
```

The $d_i$ bound $`\|\mathcal D^i\psi_\tau\|`$ by the same product rule because the phase integral is over $x$. The $z_i$ bound $`\|\mathcal D^i C_\tau\psi_\tau\|`$ since $v_\tau\le1$. Apply the residual identity of Volume pointwise in $\tau$, with $W_\tau=v_\tau U$. Use $E_\tau\ge k$, then integrate by variation of constants, using $\int_0^{\tau_f}d\tau/E_\tau=x_f/k\le9/k$. At every time up to the deadline the norm error is at most

```math
 \epsilon=\frac9k\left(d_2+2z_1+\frac{z_2}{k}+2m_*z_0\right). \tag{5}
```

Thus the probability of the homogeneous packet lying at $y<3$ at readout is at most $\epsilon^2$. In the paid example $\epsilon<5\times10^{-15}$. This bounds unfinished passage, separately from the calibrated phase error. The input density satisfies

$$
 \langle\rho_0\rangle\le
 \frac{P^2+(3\pi/h)^2+2Q^2+R^2}{2a_0^6}
       +\frac{J}{a_0^4}+\frac{M}{a_0^3}.
$$

**Energy width.** Define the conserved spectral variable $b^2=A_0^2/h^2$. Acting on the initial packet $e^{iky}g$, the norm of $(b^2-B^2)$ is at most $2P(3\pi/h)+(3\pi/h)^2+Q^2$ by the derivative bounds on $g$. The squared norm divided by $(0.01B^2)^2$ bounds spectral mass outside $|b^2-B^2|\le0.01B^2$. It is below $9\times10^{-7}$ at the original parameters and below $2\times10^{-29}$ in the paid example. If one assigns each spectral value the corresponding classical conformal rate, all in-band rates differ from the reference by factors between $0.99$ and $1/0.99$. Even the upper in-band reach in §1 is then below $0.0074$. This is a spectral sensitivity test. There is no measurement of the packet energy and no derivation of a causal cone for a superposition of metrics.

## 6. What remains to join

Equation (2) and the launch failure concern a causal task on a specified spacetime. Equation (4) and the routing give a feasible timing and energy budget under the expectation-source assumptions. Equation (5) controls a homogeneous quantum clock in a specified reduction. A success probability for the fully local quantum experiment remains open. In particular the volume reduction uses one field and one lapse. The graph model has many packets. Their equivalence cannot be inferred by summing momenta. A joint theory must supply the local preparation of that incoming state, the stress and momentum constraints of the writing operation and the response of the metric to actual localized gates and carriers.

[Python](check.py) uses exact fractions for the numerical inequalities and a positive-tail bound for the exponential. It also checks the directed sweeps on all three basis labels. Printed quadratures and trajectory samples are floating-point diagnostics. [Thirteen Lean statements](Horizon.lean) check algebraic elimination of the unknown radius, load ceilings, speed and timing bounds and the first-order scaling. The cosmological model, integrations, operator estimates and the physical interpretation are written arguments. Run Python 3 on [check.py](check.py) to reproduce [results.txt](results.txt). The [compiler transcript](Lean-log.txt) records the theorem dependencies.
