[All studies](../../ORDER.md) · [Original source](../../collection/Collective/Sources.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# What the two 2025 manuscripts supplied

[Overview](README.md) · [Reconstruction](Negentropy.md) · [Intervention](Intervention.md)

Daniel J. Murray wrote two different versions of a birth–death proposal. The first specified tests for approaching known continuum physics. The second extended the proposed mechanism across scales. The useful step for the current programme is to separate what each rule updates, what it assumes about the surroundings and what an internal reader could check.

| Manuscript supplied | Location used | File identity, SHA-256 |
|---|---|---|
| FUT ToE Draft 1.pdf, 8 September 2025, 54 pages | pp. 4–5, 9, 14 | `3bce421964506c867f9d398b5904223f6e6b3f884bd1cd1f9d70f911df887ffd` |
| Negentropic_Birth_Death_Theory_of_Everything.pdf, 14 October 2025, 96 pages | pp. 13–18, 22, 50–51, 83–84 | `49c201e1e102af0640d8ca27e7698fca57590f8d97b94053307a4e235e754ad3` |

The October text is identified in the [historical inventory](https://github.com/thantiklermcirony/empirical-architecture/blob/32091d1986e7a9b507a241e2ca6e748cc99056cd/history/manifest.json) as R06. The original PDFs remain outside this edition. The page references identify the source claims before the repairs below. This review focuses on the proposed dynamics. It does not certify the other sections.

## 1. What is already in the room?

September p. 4 and October p. 13 both begin with a finite causal diamond embedded in four-dimensional Minkowski spacetime. Its dimension, causal comparison and volume measure are provided. A process that succeeds there would show compatibility with a prescribed environment. To infer that environment we would need an independent law for the unembedded configurations and a proof that its typical large records have the claimed geometry.

September p. 5 counts finite orders. If positions in the diamond are part of the state, there are continuously many possible singletons. If positions are discarded, the projected order process needs a further property. Two states with the same retained order must have identical transition probabilities to every retained class for the projected Markov rule to work from every starting state. For example, the volume in the future of a singleton depends on where it lies in the diamond. A uniformly inserted point can therefore give different probabilities for extending the same one-point order. Relabelling invariance by itself does not remove the dependence.

## 2. A repair to the mixing argument, and its cost for memory

The positivity conditions A1–A4 bound admissible moves. The proofs on September p. 5 and October pp. 14–15 require a chain of admissible deletions all the way down. This needs an assumption on admissibility. For instance, a size rule allowing deletion only at a hard cap $N\ge3$ traps the size in $`\{N-1,N\}`$ once the cap is reached. Positivity of every admissible choice does not fix that. A spatially distinct survivor also need not be a common atom. This identifies a gap in the route to uniqueness, without asserting that every admissible chain fails to mix.

**One sufficient repair.** Admit the empty state. At every nonempty state require a deletion with probability at least $p>0$ before making the kernel half lazy. Discard all labels, clocks or controller memories at the empty state. Delete down to empty, then use lazy steps to fill the rest of a block of length $N$. For the lazy kernel $K$,

$$
K^N(x,\cdot)\ge\epsilon\delta_\varnothing,\qquad \epsilon=(p/2)^N.
$$

Remove the common part from each row. The remainder, after dividing by $1-\epsilon$, is a probability kernel. Thus total variation contracts by at least the common fraction each block. Iteration gives a unique invariant law by contraction on probability measures in total variation. No finiteness assumption on locations is needed.

Now encode a fair sign in two possible initial laws. If **everything that remembers it** lies in the updated state, the best possible reader of that state at step $t$ has

$$
P_{\rm recover}(t)\le\tfrac12[1+(1-\epsilon)^{\lfloor t/N\rfloor}].
$$

This follows by applying the same contraction to the two conditional laws and using equal-prior discrimination. It allows long memories. A permanently reliable fact needs a persistent sector, continuing input or a change in the limiting assumptions. An observer keeping a separate diary is another physical degree of freedom.

The number quoted after October Eq. 26 cannot be inferred from that bound. The proposed $\epsilon\simeq0.1^{2000}$ and $T\simeq2000$ make its right side of order $2000\cdot10^{2000}\log(1/\delta)$. Actual mixing could be far faster. The bound gives no practical run length in this regime.

## 3. What if all subregions must have the same law?

Here are two tests of a stronger requirement we might be tempted to add. They are deductions about **new hypotheses**, not claims made in the manuscripts.

**One change per global step.** Consider arbitrarily large diamonds in a translation-homogeneous background. For every initial configuration require that restricting the next state to any subdiamond has the same law as running the smaller system alone for the same interval from the restricted state. Suppose any finite configuration can be prepared in arbitrarily many disjoint translated copies inside a larger diamond. If the probability that a given copy changes is $p$, put $m$ copies in the larger system. Their expected number changed is $mp$. A single point insertion or deletion changes at most one copy, so $mp\le1$ for every $m$. Hence $p=0$. This test concerns the point configuration, with order induced by the points and no extra nonlocal state change. A shared finite cap or a clock that scales with region size breaks the premises.

**Continuous single-point jumps.** Use locally finite simple configurations, finite jump rates on bounded regions, births away from occupied sites and one death at a time. Impose the same exact restriction for all configurations at the level of rates. A small subdiamond isolating a point shows that its death rate equals the singleton rate. Translation symmetry and consistency in nested domains make that rate constant. On any subdiamond avoiding the configuration the birth measure equals the empty-state measure. Such subdiamonds cover the unoccupied region and determine its locally finite measure. The empty-state measure is translation invariant, hence proportional to volume. There is no remaining mass at occupied points by simplicity and the no-birth-at-an-existing-point assumption. The resulting generator is constant immigration with independent per-point deaths. It has lost the desired dependence on local redundancy.

Exact isolation of all subregions is too strong for an interacting world. A physically meaningful alternative is to give the observer access to specified incoming influences at a boundary and require agreement for the same experiment **conditional on those influences**. This extra requirement of isolation does not follow from relativity. The [memory intervention](Intervention.md) is an example in which the boundary conditions matter.

## 4. Three different mathematical jobs

**Changing a configuration.** A stochastic rule evolves a distribution on finite orders or embeddings. Its probabilities are nonnegative.

**Propagating a wave.** October Eqs. 33–38 switch to an operator acting on values at points. Even for such a point operator with nonnegative jump weights, the real second moment $M=\sum_y w_{xy}\Delta_y\Delta_y^\top$ obeys $v^\top Mv=\sum_y w_{xy}(v\cdot\Delta_y)^2\ge0$. No overall sign or positive rescaling makes that an indefinite spacetime metric. A signed wave operator, or a larger dynamical state from which wave propagation is derived, needs its own argument. September pp. 9 and 14 kept a separate layer operator and weakly curved controls.

**Selecting geometry.** October Eq. 70 uses $-\sum_{x\in V}\log\rho_{\rm local}(x)$. A density needs a reference scale in its logarithm. Multiplying its numerical value by $c$ changes the expression by $-|V|\log c$, affecting comparisons when the population changes. A reference measure and population cost must be supplied. Matching a target curvature in Eq. 71 still leaves the derivation of the metric variation and coupling to matter open.

On pp. 83–84 Eq. 276 correctly annihilates the fully longitudinal product $k^i k^j k^k k^l$ under transverse projection. Each transverse polarization kills it separately. The sum in Eq. 282 cannot turn this contraction into $k^4/12$. Independent metric tensor terms need independent coefficients. Moreover a regular inverse propagator $D(z)=-z+O(z^2)$ in the sole invariant $z=k_\mu k^\mu$ preserves the root $z=0$. A shift in the speed of this massless branch needs a different argument. The universal dispersion claim is withdrawn from this reconstruction.

## 5. What can actually be recovered?

October p. 50 gives the most useful equations, 236–240. The [reconstruction](Negentropy.md) obtains the potential from a likelihood and the two update moments from detailed balance with a specified redraw rule. These are two different routes. The draft left the passage from a local order process to the population feedback law unspecified. At finite coupling its noise coefficient is positive even at the endpoints of the bounded mean. A continuous stochastic equation on that interval needs a boundary prescription or an explicit approximation regime.

On p. 51 the displayed $K_A\simeq15N_{\rm sites}$ with $N_{\rm sites}=450$ and $\eta\in[0.03,0.07]$ gives $\eta K_A\in[202.5,472.5]$. A missing normalization or different definition would be needed to justify Eq. 241. Even taking $A=1.05$ as given, the extrema, barrier and curvatures in Eqs. 243–245 fail direct substitution. Eq. 246 also needs a physical energy scale and clock. No inference to subjective experience or biological switching rates follows from the reconstructed model.

The remaining central problem is precise. Specify which physical variables supply evidence, which remember it, what flows between them, and what clock times the update. Then show that a change to the memory can leave a separately specified source intact. That is the physical input an entropy deficit alone cannot supply.
