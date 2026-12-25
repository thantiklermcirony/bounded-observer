# Can a wave carry a message even if it always decays?

**Daniel John Murray · Bounded Observer R147 · 25 December 2026 · Research draft**

[Interactive comparison](index.html) · [Aperture proof](Aperture.md) · [Energy thresholds](Edge.md) · [Lean](Escape.lean) · [Numerical test](check.py) · [Results](check.txt) · [What was checked](Checks.md)

**Yes, in an explicit model.** Every fixed positive momentum loses the original wave. Yet a sender can get a message through at twice the speed of the stable waves, with error approaching zero. The sender has to change the packet as the distance increases. Both ends must have more room. Even a very long series of successful transmissions would leave open whether radiation was forbidden.

This matters for the common clock geometry sought in R146. There the absence of strict energy crossings on a suitable network orders the speeds until they agree. Here we test a possible reason for that premise. Does a need for reliable communication itself rule out the crossings? **It does not for the resource class below.** We also give an alternative sufficient condition using the lowest energy available at each momentum. Neither condition follows yet from the existence of a bounded observer.

## 1. Decide what counts as a received message

A source sends the vacuum for zero or one excitation in a specified mode for one. The vacuum stays fixed. A receiver tests for this original mode within a spatial interval at time $T$. A click records one. This ideal detector has zero false positives. Radiation products are inaccessible. Receiver error is the unconditional miss probability for one, including any loss to radiation. Sender error is the probability mass of the prepared wave outside the source interval. The worst of the two errors is $\eta$. No successful events are selected afterwards.

In dimensionless units, put $x=4/3$, $y=2/3$ and $b=1/6$. The fast wave has nominal energy $xp$ at momentum $`0<p<1`$. The receiving interval is centred at $xT$ and the source at zero. Write $L$ for the smaller length and set

$$
\ell=(bT)^{1/3},\qquad C=L/\ell .
$$

**[D] For the coupling $bp^2$ below, the best error tends to zero exactly when $C$ tends to infinity.** For growing $C\le\ell^2$ the optimal error is between constant multiples of $(\log C/C)^3$. A transmitter and receiver of fixed size cannot use this construction. Equipment growing as slowly as $\ell\log\ell$ suffices. The ratio of either such length to the journey tends to zero. The [full proof](Aperture.md) gives both directions, the cost of accuracy and what happens at the boundary. Its one-sided momentum restriction matters.

A free wave of energy $y|k|$ at positive momentum translates perfectly at speed $y$. It can use the same initial packet, with exactly its initial tail, and arrives at the same distance at $2T$. Thus two different arrival slopes are usable. The fast slope belongs to a family of increasingly narrow resonances. Calling it a second exact particle eigenvalue would give a false account of this example.

## 2. A channel with an energy crossing

Use the vacuum, two distinguishable free slow species with dispersions $y|k|$, a fast level, and a sector with one of each slow species. Couple the fast level to that pair. Assign additive charges 2 to the parent and 1 to each daughter. The Hamiltonian conserves momentum and this charge. It is an effective model truncated to these sectors. Take slow momenta in $[-2,2]$ and leave unused parts of the pair sector free.

At each $p$ take the pair momenta $p(1+r)$ and $-pr$, where $r=(2+\cos k)/4$ and $`0<k<\pi`$. Here $k$ parametrizes a relative degree of freedom. Their momentum is exactly $p$ and their total energy is

$$
yp(1+2r)=xp+2bp\cos k .
$$

There is a strict crossing at $k=\pi/2$. The density of pair states in this coordinate is regular there. This is a two-body analogue of the three-body crossing in R146. It avoids treating an unstable parent left in the outgoing state as an exact asymptotic particle.

Use the pair representation $L^2((0,\pi),dk)$ on that strip. For the ordinary pair momentum measure, the change of variables has Jacobian $p\sin k/4$ in absolute value and multiplication by its square root gives this unitary representation. Couple the fast level to the normalized function $\sqrt{2/\pi}\sin k$ with coefficient $`bp\,g(p)`$ and include the adjoint. This gives a nonzero coupling at the crossing for every $p>0$. Under the sine basis $\sqrt{2/\pi}\sin(nk)$ for $n=1,2,\ldots$, multiplication by $2\cos k$ is nearest-neighbour hopping on that half-line. Calling the fast level site zero, the coupled block is exactly

$$
H(p)=xpI+bpJ_g,
$$

where the first link is $g$ and all others are 1. The chain coordinate counts internal modes. Physical position is conjugate to total momentum. Taking the direct integral gives one time-independent, translation-invariant, self-adjoint law. For $`0<g\le1`$ the norm of $J_g$ is at most 2 by the row and column sums. The coupled block is positive, bounded below by $(x-2b)p=p$. The full evolution is unitary. No external damping is inserted.

The form factor, momentum cutoffs and restricted number of particles are choices. The model does not have an established finite-range microscopic realization in physical space, a complete network of reactions, or the fully internal clocks of R145. It tests the inference from transmission to protection on an individual open channel. It does not contradict the conditional R146 theorem.

## 3. The difference between two orders of limits

Strip off the phase of free translation. The bare amplitude is $m(p,T)=\langle0|e^{-ibpTJ_g}|0\rangle$. The exact spectral density derived in [the appendix](Aperture.md) gives, for $s=bpTg^2$,

$$
|m|\le\min(1,2/(\pi s)),\qquad
|m-e^{-s}|\le 2g^2/(1-g^2)\quad (g<1).
$$

The second approximation has a uniform **absolute** error. Far out in the tail, an exponential can be a poor relative approximation. For any fixed $p>0$ with $g(p)>0$, the first inequality forces eventual disappearance in this channel. Integrating against any **fixed** normalized momentum distribution gives the same conclusion by dominated convergence.

If $g=p$, then $s=bp^3T$. Every member of the sequence can decay, yet by sending a different packet with $p\ll T^{-1/3}$ the source makes radiative loss arbitrarily small. Narrowing the momentum range spreads the packet in space. The aperture proof finds the optimal tradeoff.

**A more general dividing line [D].** Take $g=p^\alpha$ with fixed $\alpha\ge0$ and $d=1+2\alpha$. The scale for vanishing errors is now $(bT)^{1/d}$. Both lengths divided by that scale must diverge, and this suffices.

* For necessity put $q=p(bT)^{1/d}$. For every fixed $a>0$, the supremum of $|m|$ on $q\ge a$ stays bounded away from one at large times. At large $q$ use the first inequality. On compact intervals away from zero use the second for $\alpha>0$. For $\alpha=0$ the multiplier is the Fourier transform of a fixed continuous probability density on an interval evaluated at $q$. Its modulus is strictly below one for every positive $q$ since the phases cannot all agree. Thus vanishing receiver error forces the input and remaining output mass to concentrate in $`0<q<a`$ for every $a>0$. A unit packet supported there has spatial mass at most $Ca/(2\pi)$ in an interval of scaled length $C$, by Cauchy–Schwarz. The rest contributes vanishing norm. Either bounded scaled aperture therefore rules out vanishing errors.
* For sufficiency use any fixed normalized smooth packet supported in $[1,2]$ in a variable $v$. Dilate it unitarily to $q=v/\sqrt{C}$ with $C$ the smaller scaled length. Spatial lengths in the original packet's units grow as $\sqrt C$. The multiplier tends uniformly to one on this support, by the second bound or continuity at zero for $\alpha=0$. Translation and Plancherel give both claims.

In particular, **changing just the coupling from $bp^2$ to $bp$ closes this escape for every sublinear pair of apertures**. Even one aperture of order $T$ fails to give asymptotically perfect transfer. The energy crossing, conservation laws and nominal slopes stayed fixed. Allowing $L\gg T$ mathematically also allows overlapping source and receiver regions, which by itself would say little about communication.

## 4. A finite comparison anyone can repeat

At $T=196608$ the receiver sits $262144$ units away and $\ell=32$. Set $q=\ell p$, $W=16\ell/L$ and use the unit momentum amplitude $\sqrt{2/W}\sin(\pi(q/W-1))$ for $W\le q\le2W$, zero elsewhere. Give both ends length $L$. This is a convenient test packet. The proof of optimal order uses a different family.

| Length | Initially inside | Survives anywhere | Arrives inside | Upper bound on arrival with coupling $bp$ |
|---:|---:|---:|---:|---:|
| 1024 | 99.34% | 43.42% | 43.03% | 0.000155% |
| 2048 | 99.34% | 89.66% | 89.07% | 0.000619% |
| 4096 | 99.34% | 98.64% | 97.99% | 0.00248% |
| 8192 | 99.34% | 99.83% | 99.17% | 0.00990% |

The middle columns use $bp^2$. The last uses the same packet in each row and the bound $[2/(\pi W\ell^2)]^2$, rounded upward in the table. All numbers are model calculations. The [code](check.py) integrates the exact density and the spatial window and compares against direct diagonalization for shorter times. The width change includes retuning the emitted packet. Merely enlarging the receiver cannot bring lost bare amplitude back.

## 5. The cheaper state was there all along

In this very model two forward slow waves with momenta adding to $p$ have energy $yp$. They lie outside the chosen coupling strip. The triangle inequality and the lower bound $p>yp$ on the coupled block put the bottom of the full charge-2 sector exactly at $yp$. A relative wave function supported on forward partitions can translate at $y$ in the coordinate conjugate to total momentum.

The bare fast input has mean energy $xp$ and standard deviation $bp^2$ for $g=p$, directly from the first column of $H(p)$. Its uncertainty relative to its mean goes to zero. Its excess above the minimum, **half its mean energy**, persists as a fraction. Even arbitrarily sharp relative energy, high transmission probability and accessible lower states together do not establish that a carrier sits at the minimum. The Hamiltonian does not couple the prepared wave directly to those forward states.

The [threshold comparison](Edge.md) gives a different sufficient route to common slopes. Charges that can be exchanged at vanishing cost have the same minimum energy as a function of momentum under the specified cluster assumptions. Lines that approach this minimum to first order share its slope. To use that result, show that the relevant readable excitations are forced to approach the floor and that the necessary clusters exist. The truncated example does not assume a full cluster law. **Finding one cheaper state can disprove saturation.** Missing a decay, however precisely, cannot establish it.

## 6. How to distinguish the mechanisms

An experimental analogue could measure the unconditioned population in the original mode for several narrow bands of momentum. Independently calibrate the pair bandwidth and coupling, vary the run time at each momentum, resolve radiation as a cross-check and control for finite boundaries and ordinary detector losses. With $g=p$, the model predicts bare survival approaching $e^{-2}$ at $T=1/(bp^3)$ as $p$ decreases. With $g=1$ survival there is bounded by $4p^4/\pi^2$. A protected, isolated bare eigenstate would retain unit survival. Finite bandwidth, readout response and other channels need independent error estimates before applying these ideal comparisons. No such experiment has been run here.

The boundary chain is an instance of [Longhi’s exactly solvable model](https://arxiv.org/abs/quant-ph/0611164). The question here concerns its momentum-dependent embedding and the joint optimization of launch and readout. [Katz and colleagues](https://arxiv.org/abs/cond-mat/0206234) measured suppression of quasiparticle collisions at low momentum in a condensate. That supports taking the distinction between an available channel and a measured rate seriously. It supplies no measurement of our exponent, our packet cost or vacuum propagation. No priority claim is made.

This calculation leaves a precise decision for the programme. If nature only requires that some carrier can get through at long range, the proposed deduction of a common speed fails here. If the records must be held by a particular set of lowest-energy carriers, we need a physical argument for that stronger requirement. Neither alternative supplies a field equation for gravity or a classification of matter.
