# A sharp limit on an unseen energy draw

**Daniel John Murray · Bounded Observer · R194 · Conditional mathematical result**

[Guide](README.md) · [Lean](Reuse.lean) · [Calculation](reuse.py) · [Results](reuse.txt) · [Counting trials](Sampling.md)

Suppose a detector occasionally performs a task that appears to gain energy. An internal clock or controller may be paying. It is tempting to look at the controller afterwards, see that it hardly changed, and rule that out. The relevant questions are how often the task succeeds, how many energy levels the controller can use, and whether its state was checked **on success**.

## 1 · What counts as the controller

Let $R$ include everything omitted from the reported energy difference, including the measurement device, memory and any system that pays for selection or timing. Use a complete energy grading of $R$ at the two ends of the experiment. Assume every successful transition in the hypothesis to be tested lowers this energy by a strictly positive amount. This would follow from closed total energy conservation for a definite positive visible gain, additive energy at the endpoints, sharp initial and final visible energy sectors and a success readout that supplies no unaccounted energy. A sign reversal can be treated by reversing the order of levels.

A positive gain only **in expectation** does not suffice. If individual successes include transfers in both directions, the following one-direction result need not apply. A finite number of displayed digits or a finite detector memory does not imply a finite spectrum for the whole reservoir.

Represent a success by a completely positive trace-nonincreasing operation with operators $K_a$. Write

```math
 \Phi(\rho)=\sum_a K_a\rho K_a^\dagger,\qquad
 p=\mathrm{tr}\,\Phi(\rho)>0,\qquad
 \sigma=\Phi(\rho)/p .
```

The input $\rho$ must include any initial correlation needed for this description, or a preparation with a fixed visible input must define this operation on the controller. The successful operators are strictly lowering in the chosen ordering. The state $\sigma$ includes any disturbance of the controller caused by physically recording success.

## 2 · One sharp inequality

Use $L$ ordered levels, counted from $0$ to $L-1$. Degenerate levels may have any finite multiplicity. Let $P_j$ project onto all levels with index at least $j$, with $P_0=I$ and $P_L=0$. Put

$$
 x_j=\mathrm{tr}(P_j\rho),\quad y_j=\mathrm{tr}(P_j\sigma),\quad
 \epsilon=\max_j|x_j-y_j|.
$$

For every $`j<L`$ one has $P_j K_a=P_j K_a P_{j+1}$. Therefore

$$
 \sum_a K_a^\dagger P_j K_a\le P_{j+1},\qquad p y_j\le x_{j+1}.
$$

Indeed the sum is supported in $P_{j+1}$ and bounded by $\sum_a K_a^\dagger K_a\le I$. This uses no assumption of a diagonal input or of a classical transition process. The largest measured tail change is at most the trace distance between the controller states.

**Theorem.** With $L\ge2$, a successful draw necessarily leaves a tail change of at least

$$
 \epsilon\ \ge\ D_L(p)=\frac{p^{L-1}}{1+p+\cdots+p^{L-2}} . \tag{1}
$$

If $L=1$, success with a strictly positive draw is impossible.

**Proof.** The first constraint gives $x_1\ge p$ exactly, since $y_0=1$. For $`1\le j<L`$ we have $x_{j+1}\ge p(x_j-\epsilon)$. Iterating to $x_L=0$ gives (1). Applying an error allowance to the first constraint would lose sharpness.

The same argument works with an upper bound on the number of levels. If every draw is at least $\delta>0$ and the energy range has width $W$, use ordered bins of width $\delta$ with the top endpoint included in its actual bin. Then $L=\lfloor W/\delta\rfloor+1$ suffices. For an arbitrary directed acyclic transition graph one can instead grade states by the maximum number of remaining downward jumps. The measured cuts are then cuts on that grade. They need not be ordinary energy thresholds. For example take equal initial masses on energies 1 and 4, sent deterministically to 0 and 3. A cut on remaining jump count changes by one while any ordinary energy cut changes by at most one half.

## 3 · A closed interaction attaining equality

Use a ladder with spacing $\Delta$, a two-level receiver of gap $\Delta$, and a swap between $|0,j\rangle$ and $|1,j-1\rangle$ for every $`1\le j<L`$. Leave the two unmatched endpoints unchanged. This is a unitary preserving total energy. Start the receiver in its lower state and define success by its upper state. The successful operation on the ladder is the truncated lowering shift. The receiver stores its own success flag.

Write $S=1+p+\cdots+p^{L-2}$. Choose the input diagonal probabilities

```math
 \pi_0=1-p,\qquad \pi_j=p^j/S\quad(1\le j<L).
```

The probability of success is $p$. After success every interior probability is identical to its input value. All that changed is a mass $p^{L-1}/S$ moved from the top to the bottom. Every nontrivial upper tail drops by that amount, as does the optimal distinguishing distance between the two states. Thus (1) is sharp even for trace distance.

| Success probability | Four levels | Ten levels |
|---|---:|---:|
| 1 | 0.333333 | 0.111111 |
| 0.8 | 0.209836 | 0.031005 |
| 0.5 | 0.071429 | 0.000978 |

An exact numerical example is a controller with four levels and $p=1/2$. Its probabilities are $(7,4,2,1)/14$. On success they are $(8,4,2,0)/14$. Only one part in fourteen moves despite the receiver gaining a full quantum on every successful trial. On failure the controller is at the bottom. Comparing only successful runs discards the largest part of the expense.

## 4 · The repeated-operation version

There is a formulation without an energy measurement. If $\Phi^L=0$ and $\epsilon$ is the trace distance from the input to the normalized success state, use

```math
 x_j=\mathrm{tr}\,\Phi^j(\rho),\qquad y_j=\mathrm{tr}\,\Phi^j(\sigma).
```

These are probabilities that the next $j$ applications all succeed with no controller reset. Each difference is bounded by trace distance, and $p y_j=x_{j+1}$. Consequently (1) holds for any operation that cannot succeed $L$ times consecutively. With imperfect suppression and $x_L\le b$, the numerator of (1) becomes at least $p^{L-1}-b/p$, clipped at zero. Measuring the repeated successes has its own cost. A changing protocol can invalidate the iteration.

The [Lean recurrence](Reuse.lean) also allows an additive bound $\lambda$ on the error in each step, $p y_j\le x_{j+1}+\lambda$. With $S_k=1+p+\cdots+p^{k-1}$ and $S_0=0$, it gives

$$
 p^L\le x_L+\lambda S_L+p\epsilon S_{L-1}.
$$

Do not put a detection error into $\lambda$ unless there is a bound on the actual unnormalized tail inequality. Misreading a final state and losing a physical output are different operations.

## 5 · The price in mean energy, including an infinite reservoir

Suppose success always removes at least $\Delta>0$, the controller energy is bounded below by $E_0$ and the trace distance is at most $\epsilon$. Define

$$
 a_0=1,\qquad a_1=p,\qquad
 a_{j+1}=p\max(0,a_j-\epsilon)\quad(j\ge1).
$$

The measured initial probability of energy at least $E_0+j\Delta$ is at least $a_j$. This follows by the same projected inequalities with the energy bins. Summing tails gives

$$
 \langle H_R-E_0\rangle \ \ge\ \Delta\sum_{j\ge1}a_j.
$$

This lower bound is sharp for $0\le\epsilon\le p$. On the ordinary ladder take probabilities $\pi_j=a_j-a_{j+1}$. They sum to one when $a_j$ tends to zero. The starting tail at $j$ is $a_j$. The tail after success at $j\ge1$ is $\max(0,a_j-\epsilon)$. The tail deficit $\min(a_j,\epsilon)$ decreases with $j$ and starts at $\epsilon$ for $j=1$. Thus only the ground level gains probability and the trace distance is exactly $\epsilon$. The support fits in $L$ levels when $a_L=0$. For $p=1$ and zero error the required mean is infinite.

In particular, for $`0<p<1`$ exact conditional return on an infinite ladder is possible with **finite mean energy**. Take $\pi_j=(1-p)p^j$ for all $j\ge0$. The same swap has success probability $p$ and the conditional state is exactly the input. A failure leaves the ground state. The required initial mean above ground is $\Delta p/(1-p)$. The probability of $j$ consecutive successes is $p^j$. This is entirely compatible with energy conservation.

The swap construction is related to the bosonic bath implementation in [Lostaglio, Alhambra and Perry, Appendix B](https://arxiv.org/pdf/1607.00394#page=21). [Ng and collaborators](https://arxiv.org/abs/1405.3039) analyze restrictions on approximate thermodynamic catalysis. Those are important precedents. We ask specifically about conditioning on a specified successful energy transfer and make no priority claim for the inequality.

## 6 · Application to the geometry test

R193 asks when different kinds of matter agree on a common metric. In the energy formulation each event has sector changes $e_{xs}$ and each named frame has a prescribed transformation of the energy rows. For any nonzero sum of changes an unobserved controller would have to supply the difference or take it away. If either sign would require a strictly ordered change of its finite energy class, then an independently verified return more accurate than (1) excludes that explanation. The argument must hold **in each tested frame and for the matched event class**. It does not create corresponding frames or forbid unmodeled energy sinks.

The formal theorem **reuseToGeometry** applies a scalar certificate to each process in the starting, single and paired settings. The certificate includes the conditional implication from nonzero imbalance to the step inequalities, the endpoint bounds and a strict numerical margin. The theorem proves balance, then uses the R193 [energy kernel](Energy.lean) to infer equal frame coefficients and projected momentum balances when the starting transfer table has only constant weights in its kernel. The input frame equations are stated in [the guide](README.md). The physical implications from an actual interaction to a valid certificate are argued here, not supplied by the original echo law. Statistical confidence requires the corresponding simultaneous tests over all processes. A measurement in one frame is insufficient.

When finite bins certify only transfers of magnitude at least $\Delta$, the resulting inference excludes those magnitudes. It does not give exact zero for smaller transfers. A controller with infinitely many accessible levels, a time-dependent drive, drift between runs or hidden correlations can defeat an inappropriate application.
