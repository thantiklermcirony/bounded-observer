# What earlier results cover

**Daniel John Murray · Bounded Observer R409 · 30 December 2026 · Literature note for review**

These comparisons identify ingredients and differences in scope. They establish no priority or experimental validation for R409.

## A missed event inside the observation window

The property under test is whether the uninterrupted channels at specified times admit one ordered simulation with a classical record. The definitions come from [Bäcker, Beyer and Strunz](https://arxiv.org/pdf/2310.01205#page=2) and [Beyer et al., equations (1) and (2)](https://arxiv.org/pdf/2611.17268#page=2). A pure reset followed by identity on an unknown qubit fails the pair test. After reset only classical data can carry the input forward. They cannot restore entanglement with an isolated reference.

[Burgarth, Facchi, Lonigro and Modi](https://arxiv.org/pdf/2108.05750#page=4) construct a qubit coupled to a field whose delayed feedback evades even interventions throughout an arbitrarily long initial interval. Their memory appears **after** that interval. R409 places the offending pair **inside** the observation interval. For each finite adaptive protocol acting on the visible system, the construction allows a finite autonomous alternative with arbitrarily close record statistics, even when the intervention times are sampled continuously. The alternative can depend on the protocol. Its dimension and spectral width can grow. This is a limit on uniform statistical certification. Exact agreement at prescribed times is the separate [R408 result](../Draft-R408/Interval.md).

Three techniques have direct precedents.

* [Bausch and Crosson, Lemma 2](https://arxiv.org/pdf/1609.08571#page=5) conjugate a propagation Hamiltonian to a clock Hamiltonian using unitaries controlled by clock position.
* [Roggero, equation (16)](https://arxiv.org/pdf/2004.04889#page=4) gives the normalized Fejér kernel in phase estimation. In R409 the triangular energy probabilities come from adding two independent uniform indices. The **absolute overlap** of the doubled clock with a tick equals the single clock's squared overlap. These absolute overlaps sum to one over the grid.
* [Bennett, Bernstein, Brassard and Vazirani, Theorem 3.3](https://arxiv.org/pdf/quant-ph/9701001#page=7) bound the effect of modifying a discrete oracle at lightly queried locations. R409 uses the same telescoping idea with clock overlaps along the reference protocol.

## Why the uniform mean controls the worst return

The energy-difference cosine expansion of survival probability appears in [Levitin and Toffoli, equation (7)](https://arxiv.org/pdf/0905.3417#page=1). The scalar endpoint bound in [Random, section 1](Random.md) is exactly the Cusa–Huygens inequality rearranged. [Zhu, Remark 4.1](https://www.aimspress.com/aimspress-data/math/2020/5/PDF/math-05-05-341.pdf#page=8) gives it for every nonzero real argument.

$$
1-\cos y\le 3(1-\sin y/y).
$$

For $0\le y\le\pi$ the endpoint maximizes $1-\cos(ay)$ over $0\le a\le1$. For $y\ge\pi$ the right side exceeds two. Integrating against the distribution of energy differences gives the factor three for the whole interval. Small two-level gaps make it sharp. The resulting certificate uses a random-delay measurement of **joint** survival, which requires access beyond the visible output.

## From stationary fluctuations to other preparations

[Carabba, Hörnedal and del Campo, equations (17)–(21)](https://arxiv.org/pdf/2207.05769#page=5) express a stationary autocorrelation as an operator overlap and bound it using generator moments. [Wang, equation (4)](https://arxiv.org/pdf/2203.10501#page=2) bounds changes in observable means using relative entropy and reference fluctuations.

For a visible Pauli observable $A$ the effect $M=(A(t)-A)^2/4$ has stationary mean $`(1-\mathrm{Re}\,\langle A(t)A\rangle_\sigma)/2`$. The same scalar kernel controls this mean across a delay interval. Comparing a launch $\rho$ with the stationary reference $\sigma$ by the binary measurement $`\{M,I-M\}`$ costs at most $D(\rho\Vert\sigma)$ in binary relative entropy by [Müller-Hermes and Reeb, Theorem 1](https://arxiv.org/pdf/1512.06117#page=2). This step requires a justified bound on the **joint** preparation relative entropy. Visible stationarity alone supplies no such bound.
