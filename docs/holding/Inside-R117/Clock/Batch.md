[All studies](../../README.md) · [Original source](../../../../papers/records-2026-12-25/Inside-R117/Clock/Batch.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#holding)

# Exact versus approximate return after a complete energy reading

[Repeated repair](README.md) · [Integer calculation](../../../../papers/records-2026-12-25/Inside-R117/Clock/batch.py) · [Results](../../../../papers/records-2026-12-25/Inside-R117/Clock/batch.txt) · [Lean](../../../../papers/records-2026-12-25/Inside-R117/Bridge.lean)

Here the detector resolves energy completely and the reader must recreate a **known** pure target. For several signals all energy readings occur first and the return is assessed by one joint projection at the end. This differs from assessing the mean fidelity of individual signals over time.

## 1. The whole tradeoff in one sorted list

Write $p_e$ for the energy weights of the target, combining degenerate components. Suppose the clock can be designed on any subset of a given finite set $S$ of allowed energies, in a state independent of the readout, and spent once. No other independent source of time coherence is available. Assume additive energy at input and output and unrestricted energy-conserving dilations with stationary energy offsets as in the [setup](README.md). The optimum return probability is
$$
                  F(S)=\max_b \sum_{e\in S-b}p_e .
$$
If only the number of occupied energies $d$ is bounded, with arbitrary placement, it is the sum of the $d$ largest energy weights, padded with zeros when necessary.

**Upper bound.** After the irreversible energy measurement condition on the sharp result. Subtract that energy and any stationary input energy from the total, so the purified output lies in the total energy subspace indexed by $S$. The squared overlap with the target times any pure waste vector is at most the squared norm of that product projected onto these sectors. If the waste has weights $q_b$ after these shifts the norm squared is $\sum_b q_b\sum_{e\in S-b}p_e$. This is at most $F(S)$. Maximizing over the waste gives the target return probability. The same argument works with mixed inputs by decomposition. A translation covers at most $d$ target energies. [Lean](../../../../papers/records-2026-12-25/Inside-R117/Bridge.lean) checks the averaging and ordered-mass inequalities.

**Attainment.** Use a clock carrying the normalized restriction of the target amplitudes to a maximizing translate, shifted onto $S$. Conditional on the measured energy, map each occupied clock component to the corresponding normalized target sector and leave the same waste state for every component. This map preserves total energy with the chosen offset. Its squared overlap is exactly the selected weight. The controls, blank register and discarded measurement information are resources. A clock with the right energies in an incoherent mixture does not in general attain the formula. When an unknown logical message rides on equal isometric copies at each energy, the energy label can be restored in this same way while preserving the message. An unknown phase between those copies is a different input.

## 2. Paying for accuracy instead of exactness

For $N$ identically prepared independent targets, use the distribution of the **sum** of $N$ energies. Degenerate histories at one sum form one coherent target vector there. Sort the probabilities after combining them. The least count for a required joint fidelity is the first prefix reaching it.

Let $r$ be the rational rank of the energy gaps. At fixed finite support and fixed positive weights, exact return needs order $N^r$ occupied energies. For any fixed $0<\epsilon<1$, fidelity at least $1-\epsilon$ needs order $N^{r/2}$. Constants depend on the signal and the tolerance. The degenerate case $r=0$ needs one level.

**Proof.** Represent the gaps as integer vectors in a basis of their generated group. Distinct lattice vectors give distinct energies. Include zero. The support of the sum lies in a box of side order $N$. Choosing zero and $r$ independent vectors already gives $\binom{N+r}{r}$ sums. For approximate return, the mean squared displacement of the sum from its expectation is $N$ times the single-step variance trace. By Markov's inequality a box of side order $\sqrt N$ captures $1-\epsilon$ of the probability. This uses a convenient basis for counting and assumes no spatial distance law.

For the matching lower bound take the characteristic function $\phi(\theta)=\sum_v p_v e^{i\theta\cdot v}$ on $[-\pi,\pi]^r$. Unit modulus requires every occupied phase to agree with the zero phase. The support generates the lattice so this occurs only at zero. Near zero,
$$
 1-|\phi(\theta)|^2=\sum_{v,w}p_v p_w[1-\cos(\theta\cdot(v-w))]\ge c|\theta|^2
$$
for some $c>0$ by the independent vectors paired with zero. Off a neighborhood of zero the modulus is uniformly below one by compactness. Integrating $\phi^N$ against a unit Fourier character extracts each sum probability by orthogonality. Its magnitude is bounded by the integral of a Gaussian of width order $N^{-1/2}$ plus an exponentially small remainder, hence at most $C N^{-r/2}$. A fixed positive mass therefore takes at least a constant times $N^{r/2}$ levels.

**Example.** With equal probabilities at three energies, the [calculation](../../../../papers/records-2026-12-25/Inside-R117/Clock/batch.txt) gives the following counts for 256 signals.

| Gaps | Exact | 99% joint fidelity |
|---|---:|---:|
| 1 and 2 | 513 | 68 |
| Two rationally independent gaps | 33,153 | 1,419 |

These are energy-support counts under exact conservation and perfect control. A physical device has finite resolution. Nearly coincident levels, noisy selection or a finite-time interaction can change the operational problem. This calculation supplies neither a coherence-generation cost nor an experimental inference of irrational ratios.
