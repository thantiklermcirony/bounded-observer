# When do missed records help or hurt together?

**R264 · Combining the R263 receiver with a seven-output quantum record**

[Guide](README.md) · [State and control](Turns.md) · [Calculation](delivery.py) · [Numbers](delivery.txt)

The hearing of one message is an incomplete description of a receiver that needs several. We can vary whether losses happen together while keeping each individual probability fixed. For the state in this study the best arrangement changes at a calculable threshold.

## 1 · A receiver at a location

At the eighth emission freeze the seven previous outputs in stationary memories at sites $7,6,\ldots,1$ respectively. Give a receiver at zero unlimited local processing and blank memory, with one noiseless qubit per link per tick toward zero. No communication before the clock starts and no correlated side resources are provided. The target qubit is held separately for the eventual joint Bell test. The receiver cannot use it.

At tick $T$ the optimum is exactly $p(S_T)$, where $S_T$ contains the old outputs initially at distance at most $T$. In the backward causal cone only those inputs can affect the delivered system. Conversely, shift all loaded lanes toward zero in parallel, unloading and keeping each arrival. No link needs to carry two outputs at one tick. Apply the best decoder for those particular outputs. This argument treats the decoder time as free, isolating the transport cost.

In the numerical state specified in [Turns](Turns.md), the best probabilities at ticks 5, 6 and 7 are approximately **0.80753, 0.95783 and 0.98853**. Even an ideal receiver needs the sixth tick for a 95% target. Other positions, routing, pre-existing shared memories and gate limits require new analyses.

## 2 · How the 128 scores were calculated

For a received subset $S$ let $\rho=\rho_{AS}$, with $\dim S=s$. In addition to the turn and fixed-marginal bounds, [the numerical routines](dual.py) use two types of witness. For at least five received qubits the small-complement method of [Turns, §4](Turns.md) applies. For smaller subsets use the positive matrix $E$ representing a pulled-back Bell projection. Its exact feasible set is $E\ge0$, $`\mathrm{Tr}_A E=I_S/2`$. In fact $2E$ is the block Choi matrix of the unital adjoint map from the decoded qubit algebra to the received algebra. Conversely every such positive block matrix gives that map.

Any feasible $E$ and Hermitian $Y$ with $I_A\otimes Y\ge\rho$ give

$$
\mathrm{Tr}(\rho E)\le p(S)\le \mathrm{Tr}(Y)/2.
$$

The right inequality follows by pairing the matrix inequality with a feasible effect. To generate candidates start at $E=I/4$, set $R=\rho E\rho$ and conjugate $R$ by $`I_A\otimes(2\mathrm{Tr}_A R)^{-1/2}`$. This renormalizes the partial trace. At each check form $`Y_0=\mathrm{Tr}_A(\rho E+E\rho)`$ and add $\lambda_\max(\rho-I_A\otimes Y_0)I_S$. This ensures dual feasibility in exact arithmetic. The gap is useful without a convergence theorem. The code is for this example, with nonsingular normalizations. See [König, Renner and Schaffner](https://arxiv.org/abs/0807.1338) for the operational recovery formulation.

The worst computed width over the 128 subsets was about $2.7\times10^{-6}$. These are numerical brackets with feasibility checks, subject to floating-point error. They are not directed-rounding certificates. The inequalities and the following conditional crossing proof are analytic.

## 3 · How the first-contact law enters

Each old qubit is now a passive internal label on an independent carrier. The carrier dynamics and the tag transfer of R263 act identically on every label state. At contact the tag keeps the label. At the deadline the receiver can gather every tag coherently, distinguish an empty run and discard the site and age registers. The transfer on the success sector has the form $|\ell\rangle\mapsto|\ell\rangle\otimes|h\rangle$ for a fixed subnormalized vector independent of the label. Its squared norm is the delivery probability $q$. With no tag, trace out the undelivered label. Thus the accessible channel is a flagged erasure, including on entangled inputs.

In the large-distance, velocity-resolved regime of R263, take two modes with opposite group velocities $s,-s$, $`0<s<1`$, within the free bands. Give them enough time for the limiting encounter, $T/L>1/s$. Then

$$
q=\frac{4s}{(1+s)^2},\qquad
s=\frac{1-\sqrt{1-q}}{1+\sqrt{1-q}} .
$$

Independent carriers and distinct blank tags are extra assumptions. The joint-processing stage is also granted here. This is a second architecture, separate from the timed shift line in §1. No formula here assigns a finite-width wave packet its central-mode transmission exactly.

## 4 · A single change in the ranking

If the receiver knows which labels arrived, and the random subset is independent of their internal quantum state, the exact optimum is $\sum_S P(S)p(S)$. The flag separates the branches, so no decoder can beat the conditional optima and a flag-controlled decoder attains their mean.

Let $b_k$ be the mean of $p(S)$ over all subsets of size $k$. Compare two routes with the same marginal reliability $q$.

* Independent deliveries give $I(q)=\sum_{k=0}^7\binom7k b_k q^k(1-q)^{7-k}$.
* A single carrier storing all seven labels gives $C(q)=(1-q)b_0+qb_7$. This assumes the same motion for a much larger internal register. It is a comparison at equal individual reliability, with no equality of construction cost implied.

Write $d_k=b_k-[(1-k/7)b_0+(k/7)b_7]$. Then $I-C$ has Bernstein coefficients $d_k$ with zero endpoints. The [run](delivery.txt) gives the following interior coefficients, rounded.

| Delivered count | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---:|---:|---:|---:|---:|---:|
| Difference | −0.08657 | −0.15473 | −0.19171 | −0.15215 | 0.02400 | 0.07034 |

**Why the switch is unique.** Given these signs, put $x=q/(1-q)>0$ and divide $I-C$ by the positive $(1-q)^7x^4$. Absorbing the binomial factors into positive coefficients gives

$$
ex+fx^2-\left(\frac{a}{x^3}+\frac{b}{x^2}+\frac{c}{x}+d\right).
$$

This is strictly increasing from negative infinity to positive infinity. It has exactly one zero. The [formal source](Record.lean) checks this algebra, strict increase and uniqueness given the signs. The signs themselves come from the numerical example.

The crossing occurs near **$q=0.77483$**, equivalent to equal and opposite speed magnitudes **$s=0.35637$**. At $q=2/3$ the common carrier gives 74.64% against 69.82% independent. At $q=8/9$ independent gives 93.29% against 90.78% common. The ordering reverses.

A 95% Bell target under independent delivery requires approximately $q=0.91329$, or $s=0.54504$. Both motions must be available. In particular the half-speed band cannot supply this target in the stipulated independent single-attempt protocol, even at its most favorable velocities. Changing coding, repeat opportunities, correlations, coin settings or pre-processing can change that conclusion.

## 5 · A way to challenge the result

Use the specified state circuit, record the complete erasure pattern, and compare the two routes at prespecified probabilities on opposite sides of the switch. The statistic includes every launch. The flag law can first be tested with independent random erasures in a circuit. Wave delivery then adds a separate test of R263's transfer law and label independence. A measured recovery above the ceilings, after allowing for preparation and calibration error, would challenge the assumed state, routing or access constraints. Low performance alone could reflect a poor decoder. No experiment has yet been run.
