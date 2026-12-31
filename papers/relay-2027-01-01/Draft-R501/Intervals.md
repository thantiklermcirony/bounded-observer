# What can happen between two perfect returns?

**Daniel John Murray · Bounded Observer · R501 · Written proof**

[Forward test](Forward.md) · [Short waits and interactions](Motion.md) · [Counterexamples](resonance.txt)

A perfect sequence of returns need not mean a physical quantity stays fixed between them. This section separates two conclusions. The recovered operators evolve reversibly throughout the interval under a finite Markov assumption. Continuous conservation also depends on which motions could have produced the tick.

## Reversibility within the interval

Assume the actual tick is $T=\Phi_\Delta$ at $\Delta>0$ in a time-homogeneous finite-dimensional Heisenberg semigroup $\Phi_t=e^{tL}$ of unital completely positive maps. This excludes an ideal instantaneous reset with a noninvertible tick, even if the reset leaves the detector unaffected. For a unital completely positive map $S$ write

```math
D_S(F)=S(F^*F)-S(F)^*S(F).
```

Its multiplicative domain consists of those $F$ with both $D_S(F)=0$ and $`D_S(F^*)=0`$. The Stinespring argument in [the detector proof](Forward.md) gives multiplicativity on this algebra.

**Claim.** For every $\Delta>0$ the multiplicative domain of $\Phi_\Delta$ equals the intersection of those domains over all $t\ge0$.

Indeed $D_{RS}(F)=R(D_S(F))+D_R(SF)$. Both terms are positive. Take $S=\Phi_t$ and $R=\Phi_{\Delta-t}$ for $0\le t\le\Delta$. The linear exponential $R$ is injective, regardless of whether its inverse is positive. Zero total defect implies zero defect at every intermediate time, also for $`F^*`$. Analyticity in $t$ then extends both identities. The same product identity proves invariance of the intersection under every $\Phi_t$. The restricted maps are injective endomorphisms of one finite algebra, hence automorphisms.

Consequently the sign algebra recovered in [part I](Forward.md) lies in a continuously reversible algebra. Its trajectory may leave the original local span between ticks. The conclusion needs neither a claim about all degrees of freedom nor an assumption that interactions involve only two sites. For context see the established [structure theory for quantum Markov semigroups](https://arxiv.org/abs/1412.3239).

## When all interpolations conserve the same quantity

First suppose the *full* tick is known and equals $`F\mapsto UFU^*`$. Every such Markov interpolation is then unitary. In finite matrices the generator on the full algebra is a derivation $i[H,\cdot]$ with $H$ Hermitian. This also follows by differentiating the product at zero and using matrix units. For a derivation $\delta$, the matrix $K=\sum_j\delta(E_{j1})E_{1j}$ satisfies $[K,E_{ab}]=\delta(E_{ab})$ by the product rule. The star rule makes $`K+K^*`$ scalar, so its skew part suffices.

**Criterion.** A Hermitian quantity $Q$ is conserved by every time-homogeneous interpolation exactly when it is scalar on each eigenspace of $U$.

Every compatible $H$ obeys $e^{i\Delta H}=e^{i\phi}U$ and therefore commutes with each spectral projection of $U$. Conversely $Q$ must first commute with $U$ to survive even one tick. If $Q$ has different eigenvalues on unit eigenvectors $x,y$ in a single tick eigenspace, take a logarithm $H_0$ scalar on each eigenspace and set
$$
H_1=H_0+\frac{2\pi}{\Delta}|v\rangle\langle v|,\qquad v=(x+y)/\sqrt2.
$$
Both exponentiate to the same tick. At half a tick the extra factor reflects $x$ into $-y$, changing the value of $Q$. For the opposite convention on states the reflection has the same effect.

**The visible tick alone.** Suppose the observed algebra $\mathcal A$ has an inner tick implemented by $U_0\in\mathcal A$, as for the proper rotations on commuting sign triples in [the interaction test](Motion.md). Any unitary $U_0V$ with $V$ in the commutant gives the same visible tick. If the commutant is nontrivial, no nonscalar $Q\in\mathcal A$ is guaranteed conserved by all interpolations. Indeed take a nontrivial projection in the commutant. It splits the Hilbert space in two, respecting $U_0$ and $Q$. If these last two commute, choose a joint eigenvector in each half with different $Q$ values, possible for a nonscalar $Q$. Independent constant phases of $V$ on the two halves create a common tick eigenvalue. Apply the reflection. Noncommuting $Q$ already fails at the tick. These unitary examples are themselves allowed semigroups.

For one visible spin, add a hidden spin turning through the opposite angle. Parallel spins have the same tick eigenphase even when the angle divided by $\pi$ is irrational. [The example](resonance.py) exchanges them at half a tick.

**A resolved phase spectrum.** For a full unitary tick on rotating factors with occupation labels $\mathbf m$, angles $\boldsymbol\theta$ and hidden phases $\sigma_\alpha$, two labels collide if
$$
(\mathbf m-\mathbf n)\cdot\boldsymbol\theta+\sigma_\alpha-\sigma_\beta\in 2\pi\mathbb Z
$$
for available joint eigenstates. A function of occupations is conserved under every logarithm precisely when it agrees across each collision. Thus the connected components of the collision graph give the finest universally conserved distinction among these labels. This test can be made without assuming pair interactions if the whole phase table is known.

## Adding an independent measurement of speed ratios

[The short-wait experiment](Motion.md) provides a different route. Under its saturation hypothesis only one-site and two-site Hamiltonian terms affect the signs. For a common proper return this excludes the three-spin reflection at angle $2\pi/3$ and gives a conserved occupation for each rotation angle. Conversely, under those same hypotheses a nonzero occupation-changing transition between ticks falsifies the joint model. A single finite sample of a derivative cannot certify saturation.

Suppose the short-wait tables give a connected component's Hermitian generator up to positive scale $\gamma$, in the form $`\gamma H_*`$, with at least two different eigenvalues. The tick constrains $x=\gamma\Delta$. Diagonalize $`H_*`$. The required visible tick must be scalar on every energy eigenspace. For each distinct energy $E_j$ and phase $\phi_j$ one needs
$$
x(E_j-E_0)=\phi_j-\phi_0\pmod{2\pi}.
$$
These conditions are sufficient on that factor. If a positive solution exists, it is unique when any two nonzero gaps have irrational ratio. Otherwise write the finitely many gaps as integer multiples of a positive common spacing $d$ with relatively prime integer coefficients. Bézout's identity makes the full set of solutions a translate of $(2\pi/d)\mathbb Z$, restricted to positive $x$. This recovers a scale **in ticks**, subject to the stated ambiguities. The simultaneous change of duration and inverse change of all rates cannot be detected from these records alone.

Even exact uniqueness can be unstable. For finitely many gaps and any positive tolerance, arbitrarily large changes of scale return all phases arbitrarily close. Choose one nonzero reference gap, shift by its period times an integer and partition the unit cube of the remaining fractional phase ratios into equal boxes. Two integer multiples in the same box give a simultaneous approximate return by subtraction. As boxes shrink, the integer differences grow without bound unless an exact common return exists, in which case every multiple works. A physical upper bound on the allowed scale or a second kind of data is vital for robust calibration.

No part of this argument specifies why a world should present these particular detectors, interactions or scales.
