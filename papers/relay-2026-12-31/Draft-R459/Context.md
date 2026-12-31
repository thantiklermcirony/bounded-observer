# What an indirect quantum probe can identify

**Bounded Observer R459 · Prior work and scope**

## From a record to an operator

[Pollock and coauthors, Appendix C](https://arxiv.org/pdf/1512.00589#page=13) give the process tensor construction underlying the experiment. At successive times, swap one half of a fresh maximally entangled pair into the system, keep the outputs and references, and let the same environment carry memory between times. The resulting joint state represents the multitime process. Measuring each Bell label separately would discard the off-diagonal entries used here.

[Wang and coauthors](https://arxiv.org/abs/1902.03606) already reconstruct arbitrary-order bath correlations through sequences of weak measurements mediated by a central system. R459 uses coherent record tomography and the leading short-time coefficients to obtain inner products of ordered products of coupling operators. The distinction between an ideal derivative and an estimate from finitely many trials matters increasingly at high orders.

[Pironio, Navascués and Acín, Theorem 2](https://arxiv.org/pdf/0903.4368#page=12) use a rank condition on a noncommutative moment matrix to extract an operator representation in polynomial optimization. Here the matrix comes from the probe. A full-rank hidden preparation $\rho$ gives a particularly strong interpretation of its kernel. If $\mathrm{tr}(\rho W^\dagger W)=0$ for a linear combination of words $W$, then $W=0$ as an operator. With a singular preparation the same calculation only implies that $W$ kills its support.

## What the algebra says about hidden spins

[Lyons and Walck, Theorem 1](https://arxiv.org/pdf/1107.1372#page=4) give the directly relevant classification for **any** Lie subalgebra of $\bigoplus_j\mathfrak{su}(2)$, despite the paper's emphasis on symmetric states. There are disjoint diagonal spin blocks, a commuting sector with one-dimensional local projections, and inactive sites. This classification applies to the traceless hidden coefficients when visible-to-hidden interactions are pair terms on qubits.

Counting simple ideals therefore counts independent blocks. A block may act on several spins. Under the full tensor-product assumption, a nonzero Hermitian spin component in a diagonal block of $r$ spins has $r+1$ distinct eigenvalues. Consequently the Gram rank of its successive powers, starting with the identity, can resolve the block size even when the abstract bracket alone cannot. This argument gives no count of uncoupled spectators.

## The limits of reconstruction

[Burgarth and Maruyama](https://arxiv.org/abs/0903.0612) recover parameters of a spin network through a suitably placed gateway on a known graph. [Owari, Maruyama, Takui and Kato](https://arxiv.org/abs/1301.2152) treat a finite inaccessible environment, define equivalence under sequences of accessible operations, and reconstruct a representative using a maximal-entanglement condition and a steering protocol. [Kato, Owari and Maruyama](https://arxiv.org/abs/1803.11128) classify the joint dynamical Lie algebra induced by restricted control. R459 asks what the probe records determine about the hidden coupling operators themselves. The joint control algebra and the Lie algebra of those coefficients answer different questions.

In this programme, [R220](https://github.com/thantiklermcirony/bounded-observer/blob/main/papers/relay-2026-12-26/Inside-R220/README.md) priced a missing-link test. [R221](https://github.com/thantiklermcirony/bounded-observer/blob/main/papers/relay-2026-12-26/Inside-R221/Failure.md) showed how label-dependent transport can mimic an extra receiving direction. [R222](https://github.com/thantiklermcirony/bounded-observer/blob/main/papers/relay-2026-12-26/Inside-R222/Pair.md) used cyclic access and calibrated two-particle collisions to test a site assignment. Here the additional information comes from successive interventions on a shared hidden system. All site interpretations remain conditional on the allowed interactions. This comparison establishes no priority.
