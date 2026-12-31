# What the rate measures and what a simulator must supply

**Bounded Observer R453 · Related results and scope**

## The same optimization appears in quantum metrology

[Gardner et al., Theorem 1 and equations (16) and (23)](https://arxiv.org/pdf/2501.03364#page=4) give both optimizations in [Rate](Rate.md). Take their signal operators to be $F_a$ and omit background noise. Their nuisance span then contains only the identity. With a noiseless reference and arbitrarily fast control, the optimal quantum Fisher information for estimating $\sqrt{\gamma}$ as the common signal rate $\gamma$ tends to zero is $4T R$ over duration $T$. The minimum over scalar shifts and the maximum sum of variances are equal. Their protocol repeatedly measures and resets the optimal preparation. [Reset](Reset.md) asks how closely a fixed Hamiltonian and fresh memory layers can reproduce the sensitive preparation during a single run at finite rates.

Two other results clarify the centering argument.

* [Grover and Singla, Theorem 3.5](https://arxiv.org/pdf/2101.06059#page=7) give a general operator approximation criterion. Apply it to the column $`J=(F_a-c_a I)_a`$ at minimum norm, with scalar columns as the comparison subspace. The witnessing state satisfies $`\mathrm{tr}\,\rho J_a=0`$ for each $a$ and $`\mathrm{tr}\,\rho J^\dagger J=\|J\|^2`$. These are the centering and top-eigenspace conditions in Rate.
* [Lucas and Hornberger, equations (23)–(24)](https://arxiv.org/pdf/1312.1167#page=4) minimize the instantaneous jump rates separately for each time and previous record. The optimal shifts subtract the conditional means. R453 fixes one list in advance and bounds the worst preparation.

## When a jump count is Poisson

[Li and Wang, equation (24)](https://arxiv.org/pdf/2212.02051#page=7) expand general Lindblad evolution in ordered jump times separated by dissipative propagation. [Borras and Marvian, equations (19)–(20), (52) and Lemma 7](https://arxiv.org/pdf/2509.10425#page=6) use an exact Poisson clock when the sum of jump squares is $\sum_a F_a^\dagger F_a=\Gamma I$. They show why amplitude damping falls outside that class. The inequality $S\le RI$ in R453 gives **Poisson domination**. A freely decaying qubit still need only jump once.

[An, Liu and Lin, Theorem 1](https://arxiv.org/pdf/2303.01029#page=2) give the Cauchy average of unitary **amplitudes** for a positive dissipative part, even with time ordering. Set their $L=S/2$ and $H=B$ to obtain $N_s$ in [Cap](Cap.md). Averaging **channels** instead leaves a completely positive surplus over $\rho\mapsto N_s\rho N_s^\dagger$. This preserves a common contribution to both records at the last slot. The unmatched probability is bounded by the jump tail before discretizing the offset and frequency window.

## Which finite resource is counted?

* **Exact continuous motion.** [Vom Ende, Theorem 1](https://arxiv.org/pdf/2211.08351#page=4) excludes a bounded autonomous Hamiltonian for an exact dissipative semigroup. [His approximation theorem](https://arxiv.org/pdf/2306.03667#page=7) allows a time-dependent Hamiltonian and an environment of dimension $4n^2$ for a specified Lipschitz channel curve on an $n$-dimensional system.
* **Repeated interactions.** [Cleve and Wang, Theorem 4](https://arxiv.org/pdf/1612.09512#page=24) require $\Omega(\sqrt N)$ total normalized Hamiltonian time in their $N$-stage amplitude-damping test. [Ding, Li and Lin, Theorem 1](https://arxiv.org/pdf/2311.15533#page=8) give high-order simulation with a freshly initialized ancilla at each step. The stage count $N$ and laboratory spectral width $W$ measure different resources.
* **One channel.** [Lancien and Winter, §1](https://arxiv.org/pdf/1711.00697#page=3) explain how an entangled reference can obstruct Kraus-rank compression. In Reset the laboratory itself builds many nearly orthogonal output directions, even from a single specified pure launch.

R453 holds the source and coupling fixed across laboratories of width at most $W$. Laboratory memory can grow. Between successive Poisson-tail thresholds the bounds compare the power of $W$ in the required private dimension for pure launches. For a mixed launch of rank $r$, the laboratory-only lower bound controls $mr$. Bounding $m$ directly in the marked version requires access to the specified source report.
