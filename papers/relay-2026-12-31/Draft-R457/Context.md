# How fast can a local device produce a biased stream?

**Bounded Observer R457 · Prior work and scope**

## The cost of preparing a distribution

[Horodecki, Horodecki and Oppenheim](https://arxiv.org/abs/quant-ph/0212019) establish asymptotically reversible transformations using pure states and uniform noise. For a distribution $p$ on $d$ letters the asymptotic nonuniformity is $\log d-H(p)$. The exact single-copy cost in the corresponding resource theory is $\log(d\max_j p_j)$, as formulated in [Gour and coauthors, Lemma 31](https://arxiv.org/pdf/1309.6586). Their operations allow free uniform ancillas and discarding. The finite device here counts its private space and starts with the input ports already in place.

A simple dimension check helps distinguish the questions. If a channel on $d$ levels has $r$ Kraus operators $A_j$, then each $A_j^\dagger A_j\le I$ and therefore

$$
\Phi(I/d)=d^{-1}\sum_j A_j A_j^\dagger\le(r/d)I .
$$

Thus obtaining the basis probabilities $p$ requires $r\ge d\max_j p_j$. Each basis vector of a pure-start environment gives one Kraus operator upon tracing it out, so this also lower-bounds the required environment dimension. It gives only a necessary condition for preparing those probabilities. [Walker's alias method](https://doi.org/10.1145/355744.355749) samples a discrete law by choosing a uniform index and then choosing between that index and its alias. The two choices per index do not bound how many input indices share one output, which matters for a reversible implementation.

## What can cross a cut

[Shi, equation 3.22 and Corollary 3.3](https://arxiv.org/pdf/2212.07444#page=18) bounds the rate of change of subsystem Rényi entropies for bounded local interactions. In the finite-range bound the factor $\alpha/(\alpha-1)$ stays bounded as $\alpha\to\infty$. Integrating first and taking this limit controls the change of $`-\log\|\rho_A\|_\infty`$. This is the relevant precedent for the boundary estimate. A direct proof for the largest eigenvalue avoids any differentiability assumption at an eigenvalue crossing.

There is also a propagation approach. [Haah, Hastings, Kothari and Low, Lemma 5, equation 4](https://arxiv.org/pdf/1801.03922#page=9) give a factorial tail for truncating the evolution of a local observable under strictly local interactions. [Shiraishi and Tajima](https://arxiv.org/abs/1701.01914) combine locality and relative entropy to bound the efficiency of a cyclic heat engine. Here there is no hot or cold bath premise. Each interval already contains its own inputs.

## Why atypical words matter

[Chubb, Tomamichel and Korzekwa](https://arxiv.org/abs/1809.07778) analyse rate and error near optimal majorisation-based conversion. A close classical parallel is [Harvey and Peres, Theorem 1](https://arxiv.org/pdf/math/0309120#page=2). For a finitary map between equal-entropy Bernoulli shifts, finite expected square root of the coding length requires matching information variances. A uniform law has zero variance of self-information, while a law nonuniform on its support has positive variance. Their theorem concerns an infinite shift-equivariant classical code.

R457 asks about finite, possibly nonuniformly designed quantum evolutions and the total variation distance of the **entire word**. The comparison uses a local bound on the largest eigenvalue to limit the probability of unusually likely words in many disjoint intervals. The target supplies independent opportunities to see these events. The simulated intervals may be correlated. This selective comparison makes no priority claim.
