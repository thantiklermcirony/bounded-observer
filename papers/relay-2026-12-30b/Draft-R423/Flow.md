# One marked particle carries a count

**Daniel John Murray · Bounded Observer R423 · 30 December 2026 · Written theorem for review**

[Guide](README.md) · [Uniform current](Current.md) · [Lower bound](Paths.md) · [Simulation](flow.py) · [Output](flow.txt)

The [small-component clock](Wall.md) needs an increasing number of weak couplings to the signal qubit. We can remove that assumption too. In a chain where particles cannot pass one another, a single marked particle records the answer to a counting question. This construction uses a large, ordered initial supply of particles. The energy shift at the signal site is the only unknown term.

## 1. Statement

Let $D\ge1$ be the overlap distance from the changed term to the support of the reading. Fix $0<\delta\le1/8$. A visitor must report zero when $|d|\le\delta$ and one when $|d-1|\le\delta$. Require worst-case probability of error at most $\epsilon$ at every inspection time in $[3T/4,T]$, with a common launch and a fixed one-bit measurement.

Under time-independent finite quantum evolution, allow sites of dimension at most three, at most four sites per interaction, at most three interaction terms incident on each site, and a sum of incident term norms at most $J$ per site on the promised bands. Use $H_d=A+dB$ with fixed $A,B$. The only signal term $dB$ acts on one qubit and $`\|B\|\le J`$. Then for sufficiently small $\epsilon$ the infimum obeys

```math
 JT_{\min}=\Theta_\delta\!\left(D+\log(1/\epsilon)\right).
```

In fact the construction uses a product state and nearest-neighbor motion along a line. It assumes an interaction graph and an operational notion of a local experiment. Nothing in the theorem identifies that graph with spacetime. The base task requires **one** visitor. [Repeated readings](Readers.md) treats any finite schedule of ideal flag copies. [The 105-position example](Certificate.md) gives a separate finite guarantee for one visitor.

The lower bound is exactly [the two independent bounds in Relay](Relay.md). They use the per-site strength budget and the norm of the single signal coefficient. The unrestricted Hamiltonian norm can grow. This matters here.

## 2. Fixed local Hamiltonian

Use dimensionless time $\tau=Jt/2$, horizon $U=JT/2$, hopping strength $h=1/8$, $R=hU/\pi$ and $M=\lceil100U\rceil$. Choose $D\le R/10$. On sites $-M,\ldots,M$ use the states empty, ordinary and marked. Encode site zero by two qubits with legal states $00,10,11$, where the first bit is occupied and the second means marked. The forbidden code is decoupled from hopping. The only signal term is $d$ times the occupation bit at zero. Add one flag qubit at the link $(D-1,D)$.

Between neighboring sites exchange a particle and a vacancy at amplitude $h$ in both directions, preserving its type. On the flag link and only when the moving particle is marked, apply $X$ to the flag in the same matrix element. There is no hopping through an occupied site, exchange of two particles or hidden timing controller. Terms multiply by $J/2$ to give the physical generator.

The exchanges within one link are on orthogonal pairs of sectors, hence the combined link norm is $h$. This includes the controlled flip. The incident strength at either bit of site zero is at most $`(J/2)(9/8+2h)<J`$. Every other incident sum is smaller. A link touches at most four physical sites even with both the split site and the flag. From the signal qubit to the flag there are exactly $D$ overlapping common link terms. There is no physical connection from the flag to the distant initial position of the marked particle.

## 3. Encode the threshold once

Initially fill $-M,\ldots,0$ and leave the right side empty. Put

$$
 q=\lceil 2R/5\rceil
$$

and mark the $`q`$th particle counting from the right, at position $1-q$. Initialize the flag at zero. This preparation depends on the desired horizon, not on the unknown signal. The sign read by the visitor is **one minus the flag**. A high energy at zero suppresses the current.

Let $K$ be the number of particles in $1,\ldots,M$ and $K_D$ the number in $D,\ldots,M$. Then $0\le K-K_D\le D-1$ in every configuration. The marked particle is in $D,\ldots,M$ exactly when $K_D\ge q$. This tests a threshold with one binary label. No list of previous crossing times is stored. [Changing the question](Record.md) determines which other decisions fit into one bit.

The same statement is true in a coherent superposition. Map each uncolored occupation basis vector in the fixed particle-number sector to the colored vector with marker at rank $q$ and flag $\mathbf1_{K_D\ge q}$. This is an isometry. Every permitted hop preserves order and toggles the flag precisely when the marker changes sides. Every diagonal term has the same value before and after the map. Thus the isometry intertwines the uncolored and physical generators, and hence their entire evolutions. Backward crossings undo earlier flips. The flag records a property of the present configuration. It does not count all crossing events with their signs removed.

## 4. From the mean current to reliable answers

The uncolored evolution equals the exterior power of the one-particle propagator. Indeed, in the ordered basis a nearest-neighbor hop to an empty site changes no ordering, so the exterior signs of removal and insertion cancel. A collision vanishes by antisymmetry. The initial filled positions form one Slater determinant.

Let $V$ have as columns the evolved initially occupied one-particle vectors and $P_+$ project onto the positive sites. Then

$$
 \mathbb E z^K=\det[V^\dagger(I+(z-1)P_+)V]
 =\prod_j(1-\lambda_j+\lambda_j z),\qquad
 0\le\lambda_j\le1 ,
$$

where $\lambda_j$ are the eigenvalues of $V^\dagger P_+ V$. Expand the determinant by row subsets using Cauchy–Binet. Each term is the squared modulus of the configuration amplitude times $z$ to its positive-site count. This proves the formula. Thus the count is **distributed as** a sum of independent Bernoulli variables. The actual particles need not be independent. The mean $\mu=\sum_j\lambda_j$ is exactly the trace computed in [Current](Current.md).

Use its uniform estimate for all sufficiently large $U$ and $3U/4\le\tau\le U$.

* On the low band, $\mu\ge2R/3$. A wrong decision implies $`K_D<q`$, hence $`K<R/2`$. Since $\mathbb E e^{sK}\le\exp[(e^s-1)\mu]$ for real $s$, take $s=-\log(4/3)$ to bound its probability by $\exp[(\log(4/3)/2-1/6)R]\le e^{-R/50}$.
* On the high band, $\mu\le R/5$. A wrong decision implies $K\ge K_D\ge q\ge2R/5$. Take $s=\log 2$ to get $\exp[(1/5-2\log(2)/5)R]\le e^{-R/50}$.

It is sufficient to take

```math
 U\ \ge\ \max\!\left(U_0,\frac{10\pi D}{h},
                   \frac{50\pi}{h}\log(1/\epsilon)\right),
```

where $U_0$ is a uniform threshold in Current. This proves the upper order with the explicit resource counts above. A large proof threshold is not an estimate of the smallest working device. The [simulation](flow.py) tests the isometry and the full counting law at small sizes independently.

## 5. What resource replaced the central clock?

The initial occupation pattern is very special. It contains a known boundary, an empty region, a prepared particle supply, and a tagged rank chosen for the target deadline. Replacing that preparation by an arbitrary equilibrium state would invalidate the current proof. The number of sites grows with the horizon. The strength at any one site stays bounded.

There is an additional useful distinction. At launch, only the link $(0,1)$ can move a particle. All other hopping terms annihilate the launch, and the unknown diagonal term simply multiplies it. The energy variance is therefore exactly $(Jh/2)^2$ for every signal and every size, conserved by autonomous evolution. Energy variance in this state and the spectral width of the whole occupied space are different quantities. A bound on the former does not imply the uniform spectral cap assumed in [the exact single-excitation analysis](../Draft-R422/Chain.md).

The [survival lower bound](Memory.md) remains intact. In the present construction the flag measures the position of a selected particle in an ordered current. The signal acts on a site within a many-particle state, and successful operation does not require an entire initially uniform subspace to empty.

## Context

Free-fermion counting and defect transport are established subjects. See [Abanov and Ivanov on generalized binomial counting](https://arxiv.org/abs/0902.4151), [Gamayun, Lychkovskiy and Caux on two initially separated chains](https://arxiv.org/abs/1911.01926), and [Capizzi et al. on spreading past an impurity](https://arxiv.org/abs/2210.02162). The specific task here combines a physical rank marker, a local flag, an uncertain signal, distance and a required read interval. The argument is given for this device. It makes no claim of priority for transport, counting statistics or a new fundamental law.
