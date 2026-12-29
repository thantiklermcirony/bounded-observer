# A test that tolerates memory in the detector

**R368 · Extension of the network result · Written proof**  
[Simulation](memory.py) · [Results](memory.txt) · [Source of the synthetic stream](Run.md) · [Main paper](Detector.pdf)

A detector could remember the past, even if the observer cannot reset it. How much could that change our inference about the source? For some candidate dynamics there is an exact test that works even if the source and detector start each block entangled. In a more general case a quantitative bound depends on how the **source** responds to the switches. Neither bound needs a dimension for the detector.

## 1. What is trusted

Partition the system into an exposed root R, the rest H of the source, and a finite quantum memory M inside the instrument. Only R and M interact at a read. They can undergo an arbitrary binary quantum instrument. A classical internal state is included as a special case. Between the two reads a control word W acts on RH while M is idle. The root Pauli controls are trusted. The detector does not receive the word or switch labels, elapsed time, or any side signal. The settings are drawn independently of the joint state. These restrictions are physical premises.

For a probe block use four fresh independent uniform Pauli gates, one before and after each read. Multiply the two recorded signs by the Z characters of the first outgoing and second incoming gates. Call this bounded score S. A fixed outcome indicator in place of a sign works too. The empty probe uses the identical protocol with no intervening word. Use unconditional data including all outcomes.

## 2. A formula before any limit

Let $J_1,J_2$ be the two signed differences of the branch maps. They act on RM. Expand their root-to-root transfer blocks as maps on memory,

```math
(J_\ell)_{ij}(A)=\frac12\mathrm{Tr}_R\big[(P_i\otimes I)J_\ell(P_j\otimes A)\big].
```

Set

```math
D=(J_1)_{z0}^*((J_2)_{0z}^*(I_M)),\qquad
C_W=\frac12\mathrm{Tr}_R[(Z\otimes I_H)W^\dagger(Z\otimes I_H)W].
```

The star is the trace dual. Both operators are Hermitian. The conditional expectation given the entire history just before the fresh choices and pre-block state $\rho$ is

$$
\boxed{\mathbb E[S\mid W,\rho]=\mathrm{Tr}[\rho(I_R\otimes C_W\otimes D)].}
$$

**Derivation.** Averaging the incoming first Pauli leaves $I_R/2$ times the hidden-memory marginal. The signed outgoing average leaves only $Z/2$ times the image of that marginal by $`(J_1)_{z0}`$ on M. The word acts on RH alone. The next signed average selects Z. With the final trace over H the word contributed the hidden effect $C_W$ by cyclicity. The final read and trace on M contribute the functional defined by D. This derivation is linear on correlated inputs. The last outgoing average has no effect on the current score.

For the empty word $C_I=I_H$. Therefore $`\|D\|_\infty\le1`$ since the empty score is bounded for every memory input. Also $`\|C_W\|_\infty\le1`$ by normalized partial trace of a unitary product. For tracial source and independent memory, division by a nonzero empty-word mean gives $\mathrm{Tr}(C_W)/\dim H=a_W$ exactly. On a general entangled input this division can fail.

This argument concerns the source. The detector with memory need not admit a single pair of memoryless outcome maps as on page 8. No recovery of its private dynamics is claimed.

## 3. Finite exclusion with no mixing assumption

Choose the wait probe and the empty probe with probabilities p and q in a larger random menu. The unused choices are scored zero. At step t define

```math
Y_t=\mathbf1_W S/p-a\,\mathbf1_I S/q,\qquad
L=\max(1/p,|a|/q),\qquad e=\|C_W-aI_H\|_\infty .
```

Then $|\mathbb E[Y_t\mid\text{past}]|\le e$ for every pre-block state, and $|Y_t|\le L$. This remains valid even if the device changes between blocks depending on the past, so long as the two branches of the choice use the same read maps for that block and the specified isolation holds. For any candidate value a fixed in advance and failure probability $\delta$, the conditional bounded-range martingale inequality gives

$$
\Pr\left(\left|\frac1n\sum_tY_t\right|> e+L\sqrt{2\log(2/\delta)/n}\right)\le\delta .
$$

There is no reset, stationarity, mixing-rate or memory-size parameter. Each hypothesis makes a separate coverage statement. The witness is particularly useful when $C_W$ is scalar.

**A concrete null family.** In the [stream calculation](Run.md) the rival with $\lambda=0$ has $C_U=(337/625)I_H$ by direct rational calculation. The wait and empty probabilities are 0.3 and 0.2. The fixed null has $e=0$. The 200,000-block synthetic record gives

$$
\widehat s_U=-0.0752,\quad\widehat s_I=0.459625,\quad
\widehat s_U-(337/625)\widehat s_I=-0.3230298 .
$$

The two-sided 1% radius is below 0.024264. The same test rejects the **entire family** satisfying $C_U=(337/625)I_H$ and the isolation assumptions, whatever the detector's prior memory. It also rejects the prescribed tolerance family $`\|C_U-(337/625)I_H\|\le0.29`$ at that threshold. This is a mathematical test applied to synthetic data. The same example motivated its construction. It is not preregistered empirical evidence.

Alternatively apply two simultaneous bounds to the separate scores about their average conditional means. Under the hypothesis that $C_U=aI_H$ for an unknown scalar a, these two conditional means are proportional on every block. If the denominator interval avoids zero, take all endpoint ratios. Here the 99% set under that hypothesis is $[-0.239953,-0.099128]$, rounded outwards. The generating source has **nonscalar** $C_U$. Do not use this as an interval for an unrestricted source. The distinct interval in Run.md uses the actual two models and a separate martingale correction.

## 4. A bound for nonscalar responses

Now suppose the same two-read instrument is used at every probe, including the same unsigned action. The singleton blocks are controls on the source alone, with no detector access. Include identity and the four generators with strictly positive probabilities. Include only pair probes, with all four independent Pauli choices. The menu and device repeat with independent setting draws. The joint conditional state still follows the actual random outcomes.

Write d for the source Hilbert dimension. Conditional on choosing a singleton, let A be its average source channel, and let p₀ be the total singleton probability. Suppose the only joint commutant of the source generators is scalar on the active source. The induced Hilbert–Schmidt norm $\alpha$ of A on traceless matrices is strictly less than one. Equality on the compact unit sphere would require every unitary conjugation to send a norm-one vector to the very same vector. The included identity then fixes that vector, a contradiction.

Averaging the unsigned read over its two surrounding switches gives exactly the tensor product of the root depolarizing map and a channel on M. This follows from the 00 transfer block, also with correlations. Thus the joint mean block channel T is a mixture of

* $A\otimes\mathrm{id}$ with total weight p₀,
* products $S_j\otimes R_j$ for probes, with each $S_j$ a unital trace-preserving composition of root depolarizations and source conjugations, and each $R_j$ a channel on M.

For any Hermitian effect F with zero partial trace over the source, set $\gamma=1-p_0(1-\alpha)<1$. Then

```math
\|(T^*)^n F\|_\infty\le d\,\gamma^n\|F\|_\infty .
```

**Proof.** Expand the nth power into a mixture of product words. For a word containing k singleton averages, the source adjoint has Hilbert–Schmidt norm at most $\alpha^k$ on the traceless part. Its remaining factors are contractions there. Apply the memory adjoint first. It preserves the zero source trace and cannot increase the Hermitian operator norm. To evaluate the resulting source action in any unit vector, compress the memory to that vector's Schmidt support, of dimension at most d. This commutes with the source action. The compressed operator has Hilbert–Schmidt norm at most d times its operator norm. Each source coefficient in a memory basis is traceless, so the source contraction applies throughout. Bounding the expectation and averaging $\alpha^k$ proves the formula.

Take $`a=\mathrm{Tr}\, C_W/\dim H`$ and $F=I_R\otimes(C_W-aI_H)\otimes D$, the conditional score effect for Y. Then $`h=\sum_{n\ge0}(T^*)^n F`$ solves $`h-T^*h=F`$ with

```math
\|h\|_\infty\le H_*=\frac{d\,\|C_W-aI_H\|_\infty}{p_0(1-\alpha)} .
```

With pre- and post-block states $\rho_{t-1},\rho_t$, the corrected increment $Y_t+\mathrm{Tr}(h(\rho_t-\rho_{t-1}))$ has zero conditional mean and conditional range of length at most $`2(L+H_*)`$. The correction telescopes. With probability at least $1-\delta$,

```math
|\widehat s_W-a\widehat s_I|\le
(L+H_*)\sqrt{2\log(2/\delta)/n}+2H_*/n .
```

Use the better of this and Section 3 only with a valid error allocation or a choice fixed from the model before seeing data. For scalar responses Section 3 alone suffices. The new bound can be very loose near a slow source. It requires a source-specific bound on d and the contraction, while the memory size remains unrestricted. In the long run the discrepancy tends to zero almost surely by summability at each fixed positive tolerance. If the observed empty score stays bounded away from zero, the ratio converges almost surely to the tracial source correlation. A vanishing reference signal is an inconclusive outcome. A countable fixed menu gives simultaneous almost-sure convergence for all its words under these conditions.

## 5. A silent clock breaks the argument

Let the source be idle and the detector measure the parity observable $Z_R\otimes Z_M$ projectively. Let the memory rotate by angle θ about X during the delay. At tracial input the signed two-read correlation is $\cos\theta$ after the same Pauli weighting. The empty reference gives one. Thus a source which does absolutely nothing can appear to oscillate. The instrument violates precisely the no-evolution assumption between its reads. This counterexample concerns this statistic. It does not prove equality of every possible record.

The [numerical checks](memory.txt) recompute the synthetic record and the rival's rational identity. They enumerate 1,024 physical branches for each of twelve choices of word and joint instrument, comparing the entire effect matrix to the factorization, which tests all input states simultaneously for each example. An inserted memory flip breaks cancellation in each of the three simulated instruments. The contraction argument is a written proof, separate from those checks.
