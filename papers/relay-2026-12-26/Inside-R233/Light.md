# A timing pulse whose energy is already in the universe

**Daniel John Murray · The Bounded Observer · R233 · Conditional transport construction**

[Research guide](README.md) · [Resource checks](light.py) · [Output](light.txt)

An observer can mark some of the massless particles already passing the station. Another observer can detect the mark. If changing a label leaves the particle's momentum unchanged, then gravity sees the same energy flowing in the same directions whether or not anyone sends a message. The energy of the particles still enters the expansion equation.

Here is an exact continuum model of that idea, and separately a finite counting model. Each part has a specific price. The construction grants reversible, energy-degenerate label operations and sensing. Its messenger is an ideal massless kinetic species. We have no demonstration of an electromagnetic device with these properties.

## 1 · Pay for the messengers

Use $x=a^{-3}$, $Y=x+x^2/576$, $`H_*^2=\kappa m n_*/3`$ and energy density units $`m n_*`$. On $31/32\le x\le4125/2$, replace the earlier material by

$$
 \rho_b=Y-\epsilon x^{4/3},\qquad p_b=x^2/576-\epsilon x^{4/3}/3,
 \qquad \epsilon=10^{-3}.
$$

Then $x\rho_b'=\rho_b+p_b$. The inequality $x^{2/3}>192\epsilon$ gives positive pressure and positive pressure derivative. Also $\rho_b'-p_b'=1-8\epsilon x^{1/3}/9>0$. The material has positive energy and $`0<dp_b/d\rho_b<1`$ throughout the run. The prescription concerns this interval only.

Give the missing energy to an isotropic bath of massless particles. With $`d\eta=H_* d\tau/a`$, write the metric as $`(a/H_*)^2(d\eta^2-h_K)`$ where $h_K$ has constant curvature $K$. Null particles follow unit-speed spatial geodesics in $\eta$ and carry constant comoving energy $q=aE$. The first statement follows by removing the common conformal factor on null rays. For the second, the momentum contracted with $\partial_\eta$ is conserved because the Lie derivative of the metric along that vector is proportional to the metric and its contraction with a null tangent twice vanishes. Any homogeneous isotropic distribution $F(q)$ therefore solves free transport. The proper number density scales as $a^{-3}$ and energy per particle as $a^{-1}$. Isotropy averages the direction dyad to $I/3$ in a local rest frame. Thus $\rho_\gamma=\epsilon x^{4/3}$ and $p_\gamma=\rho_\gamma/3$ with suitable normalization. The combined density and pressure equal the earlier ones exactly. For the kinetic background see [Lee, Nungesser and Tod on massless Einstein–Boltzmann cosmology](https://arxiv.org/abs/1903.06067).

Divide the bath into 1,024 distinguishable channels of equal number fraction $f=1/1024$ and equal mean comoving energy $`E_*`$. Within each, use labels ambient, zero, one and spent. Labels have the same stress coupling. Between devices every label distribution obeys the same Liouville equation. At a device each momentum undergoes a permutation of labels, possibly controlled by a degenerate material memory. Consequently the sum over labels at **every momentum** remains the original distribution. Both the kinetic stress and the four-momentum transferred to the apparatus are unchanged. For instance, an emitter interchanges ambient and the chosen symbol. A receiver can interchange the pairs (symbol, blank) and (spent, symbol) independently for each symbol. Spare memory or a first-event latch keeps a returning spent tag from undoing the earliest observed event. We grant a one-run supply of initialized memories. We do not assume free resetting.

This is a change in the material equation of state relative to the previous recorder, made identically in both universes being compared. An additional bath on top of an unmodified recorder would change the reference expansion. Making other clocks run from the same $x$ and mean stress remains an assumption.

## 2 · A finite source and a finite aperture

Use comoving lengths, set $r=10^{-8}$ and denote the shortest distance between station centres by $D$. Mark a ball of radius $2r$ at the source. Watch inward crossings of a receiver ball of radius $r$. Require $`3r<D\le0.801`$. In the reference design $0.399\le D\le0.801$. The bounds on station size constrain timing blur. Their dimensions do not serve as calibrated interstation distances.

First consider a simultaneous local label change at a shared density threshold. A common trigger offset up to $r$ is allowed. In a variant, allow a spatial skew $\eta=\eta_e+\zeta(P)$ around the actual trigger with $|\zeta|\le r/10$ and spatial Lipschitz constant below one. A null trajectory crossing this surface does so exactly once since $\eta-\zeta(P(\eta))$ increases strictly. We can extend $\zeta$ to the neighbourhood of the ball, marking only events inside it.

**Early rays.** Consider unlabelled bath trajectories inside the receiver at time $\eta_e+D$. For each position choose any shortest backward direction to the source centre. Let $S_K(t)$ be $\sin(\sqrt Kt)/\sqrt K$ on a sphere, $t$ at zero curvature and $\sinh(\sqrt{-K}t)/\sqrt{-K}$ at negative curvature. Following the chosen direction for distance $D$ ends within $r$ of the source centre, by the triangle inequality. Varying the direction within angle $\alpha$ moves this endpoint at most $|S_K(D)|\alpha$, since the angular length at fixed geodesic radius scales by $|S_K(D)|$. This bound uses length along the angular curve, so it survives a conjugate point.

* On a simply connected sphere use $\alpha=r/D$. Here $|S_K(D)|\le D$ for **every** positive curvature. For the skewed surface use $0.9r/D$.
* For $-1/256\le K\le0$, $S_K(D)\le1.01D$ by the hyperbolic sine series. Use $\alpha=0.98r/D$, or $0.85r/D$ with skew.

In both cases the selected trajectory was inside the marking ball at its write event. The additional $r/10$ in the skew case is covered by unit propagation speed. Thus each selected carrier has reached the receiver by the comparison instant. No knowledge of $D$ is needed to open the detector. It listens continuously. The comparison with $D$ is solely for the analysis.

**Shortest-path guarantee.** No mark arrives before $\eta_e+D-3.1r$ since every path between the balls has length at least $D-3r$. If a selected carrier is detected on first ingress, the earliest genuine arrival is between this bound and $\eta_e+D$. A longer path cannot invalidate the bound, even when many directions wrap around a sphere. First-encounter detection and retention are essential. A procedure that arbitrarily selects a later echo fails this test. For unrestricted negative curvature in a simply connected space all geodesic segments minimize, so any genuine arrival is within $3.1r$ of the nominal travel time before trigger offsets. A uniform count lower bound in that case is not asserted. No arrival is inconclusive. Spatial identifications, extra light paths, scattering and lensing require a different analysis.

Grant up to $3r$ conformal time from local receipt to recording the trigger at the station, including collection and processing. This is consistent with a radial distance at most $r$ traversed at half light speed and another $r$ for processing. It is a response assumption on degenerate internal controls, not a consequence of the material sound speed. Including the $r$ launch offset gives absolute travel error at most $7.1r<10^{-7}$ before timing readout errors. A return word must be available at the source in advance of its scheduled write, with sufficient time to distribute it throughout the source ball. We have not implemented a physical board, switch or error-correction circuit.

## 3 · How many carriers?

For finite counting assume a Poisson process of trajectories with isotropic directions sampled from the prescribed kinetic distribution. This is an additional model of sampling. With the scale choices

```math
 H_*/m=10^{-24},\qquad\kappa m^2=10^{-22},\qquad E_*/m=10^{-3},
```

the numbers per unit comoving volume are

```math
 n_*/H_*^3=3/(\kappa m H_*)=3\cdot10^{46},\qquad
 N=3\epsilon/(\kappa E_*H_*)=3\cdot10^{46}
```

for material and bath respectively. These are deliberately chosen example parameters.

The receiver volume is $`4\pi\int_0^r S_K(v)^2\,dv`$. It is at least $4r^3$ for $|K|\le1/256$. For any positive $K$ satisfying the stated disjointness, $\sqrt K r\le\pi r/D<\pi/3$. Since $S_K(v)^2\ge v^2(1-Kv^2/3)$, the volume is at least $(4\pi/3)r^3(1-Kr^2/5)>(13/4)r^3$. Each station therefore contains at least $9.75\cdot10^{22}$ material carriers, rising to $1.2\cdot10^{23}$ in the reference curvature range. A bank of $2\cdot10^{14}$ binary records per incoming timing link fits the carrier count. This counting argument does not establish the necessary operating speed or fabrication.

For $\alpha\le1/3$ the isotropic cap fraction $(1-\cos\alpha)/2\ge0.24\alpha^2$. Combining the volumes and angles above gives a lower bound on the mean number of distinct trajectories that entered early, per assigned channel,

$$
 \mu\ge cN f r^5/D^2,\qquad
 c=3/4\ \text{for simultaneous writes},\quad c=1/2\ \text{with skew}.
$$

The flow is one-to-one on position and momentum, including at the antipode. The count concerns distinct particles at a single comparison instant, even if some have crossed earlier. Conservation of the unlabelled distribution justifies evaluating this mean at the receiving end. Positive curvature therefore does not open an uncontrolled late-echo loophole.

Use ten timing channels and four return words of 128 bits each. Each bit has its own channel carrying either zero or one, so there are 522 channels in use. Each channel has at least 3,424 expected early trajectories for simultaneous writes, or 2,283 with skew. Suppose that each is independently detected and its label read correctly on **first ingress** with probability at least 1%, with no false marks. Poisson thinning and a union bound give total loss below $10^{-11}$ for simultaneous writing and $10^{-6}$ with skew. Even allowing other control and false-read faults of probability at most $10^{-6}$ per channel gives total failure below $10^{-3}$. These bounds apply to the signal and delivery part only. They require preassigned channels independent of their bath realization. The large cost is visible in the $r^5$ factor. Halving both radii at fixed distance and reliability requires 32 times the bath population in this bound.

## 4 · Optional calculation with dark flags

This alternative applies only on a normal patch with $|K|\le1/256$, $0.399\le D\le0.801$, duration at most 2 in conformal units and no recurrent entries. Grant independent detection errors and fixed coarse receiver bins of widths between $16r$ and $32r$, with adequate coverage on both sides of the arrival. Use the twelfth same-symbol flag within a bin as the trigger, timestamped immediately. The entire real pulse at the board spans at most $9.2r$ including relay. It overlaps at most two bins. If there are at least 23 correct flags, at least one bin reaches threshold by the last real flag.

Assume at least 3% correct flags per marked crossing, at most $10^{-8}$ wrong flags per marked crossing, and at most $10^{-23}$ false flags per unmarked crossing. The last requirement is stringent because of the ambient flux. To bound the number of marked hits, observe all trajectories at nominal launch. Candidates lie inside a ball of radius $2.1r$, volume below $40r^3$. At distance $D$ along a candidate ray its endpoint must be within $4.1r$ of the target centre. From the same start point the ray aimed at the centre ends within $2.1r$ of that centre. If their angular separation is $b$, the constant-curvature cosine rule gives $\sin(b/2)=S_K(d/2)/S_K(D)$ where the endpoint distance $d\le6.2r$. Using $S_K(D)\ge0.99D$ and $S_K(3.1r)\le1.005(3.1r)$ bounds the cap fraction by $10r^2/D^2$. Hence the mean marked count is at most $400Nfr^5/D^2$.

The incoming isotropic flux per unit conformal time is one quarter of the channel density times the receiver area, below $4Nfr^2$. With a relay delay at most $3r$, the mean number of wrong flags reaching any one bin is bounded by

```math
 \lambda\le 10^{-8}\,400Nfr^5/D^2+10^{-23}\,4Nfr^2(35r)<1/8 .
```

The correct count has mean at least 68. For a Poisson variable of mean $\lambda$, summing the defining series gives exponential moment $\exp(\lambda(e^s-1))$. Markov's inequality optimized over $s$ gives the upper or lower tail bound $e^{k-\lambda}(\lambda/k)^k$ at threshold $k$ on the corresponding side of the mean. The chance of at least 12 wrong flags in any bin is at most $522\cdot13{,}000{,}000(e/96)^{12}$. The chance of 22 or fewer good flags on any channel is at most $522 e^{-46}(68/22)^{22}$. Together these are below $10^{-6}$. The bin schedule and error rates are hypotheses. This noisy calculation does not extend to a tightly wrapped sphere.

## 5 · Exactness and the remaining cost

The continuum stress is homogeneous pointwise. Even for a fixed microscopic realization, changing only internal labels gives exactly the same stress as the same realization without signalling. A finite random sample itself has shot noise. Its self-gravitating metric has not been proved to be FLRW or even close enough for the geometry test. The probability calculation uses a fixed continuum or mean-stress background. Signal dispersion, fabrication of degenerate switches, local control dynamics, clock noise, density fluctuations and gravitational response to fluctuations need their own estimates. Silently dropping the bath stress would evade the question. The construction pays that stress while keeping those limitations explicit.
