# Read a six-step return with three forward uses

**R481 · [Derivation](Six.md) · [Try the example](Six.html) · [Matrices](six.py) · [Output](six.txt) · [Trial budgets](trial.py) · [Synthetic counts](trial.txt)**

## 1. Measure a label twice

The three carriers have dimension $D$. Use the cyclic permutation $R|u,v,w\rangle=|w,u,v\rangle$. Its eigenvalues are $\omega^i$, $i=0,1,2$, where $\omega=\exp(2\pi i/3)$. A measurement of the label $i$ uses the projector
$$
             Q_i=(I+\omega^{-i}R+\omega^{-2i}R^2)/3 .
$$
This requires a coherent permutation measurement with no extra disturbance within each eigenspace. For example, start a three-level control in the equal superposition, use controlled powers $R^j$, apply the inverse three-point Fourier transform and read the control. Different conventions can reverse **both** labels. The two following events are unchanged.

1. Start with the maximally mixed state of all three carriers. Measure the cycle label $i$.
2. Apply $V=A\otimes B\otimes C$ once using each forward device.
3. Measure the label $j$ again. Count how often $i+j=0$ modulo three and how often $i=j$. Denote the two probabilities by $p$ and $r$.

No coherent control of an unknown device or physical inversion of a history is needed. The apparatus does need known controlled permutations of its slots. The preparation after the first measurement is essential.

The joint probabilities are $\mathrm{Tr}(Q_jVQ_iV^\dagger)/D^3$. Thus

```math
 \begin{aligned}
 \mathrm{Re}\,\mathbb E\omega^{i+j}
   &=\mathrm{Re}\,\mathrm{Tr}(R V^\dagger R V)/D^3
     = K/D^3=(3p-1)/2,\\
 \mathrm{Re}\,\mathbb E\omega^{j-i}
   &=\mathrm{Re}\,\mathrm{Tr}(R^\dagger V^\dagger R V)/D^3
     = T/D^3=(3r-1)/2 .
 \end{aligned}
```

The first contraction is the conjugate of the reverse return before taking the real part, as shown in [Cycle.lean](Cycle.lean). The second traces three separate relative factors. The last equalities use $`\mathrm{Re}\,\omega=\mathrm{Re}\,\omega^2=-1/2`$. With [the earlier notation](Six.md), the commutator cost of the two relative transports is therefore
$$
                 \boxed{J=1-\frac{D^2}{2}(3p-1).}
$$
The observable concerns permutations of the three slots. The same formula applies to an arbitrary unitary pair $U,H$ by using arms $I,U,H$. This connects to [the two-return Wilson calculation](../Draft-R472/Loops.md) by a different measurement. The precision cost can be substantial because the probability signal for $J$ scales as $D^{-2}$.

On each separate pair of arms use the analogous two-outcome swap measurement before and after, with maximally mixed input. If $u_{ij}$ is the probability the two swap labels agree, then $2u_{ij}-1=|\mathrm{Tr}(A_i^\dagger A_j)|^2/D^2$. This follows by tracing the two swaps with the pair operation in between. Put $`u=\sum_{i<j}(2u_{ij}-1)`$. The Bell score of the separately prepared memory in [Six](Six.md) is now predicted by **four experimental settings**,
$$
           \boxed{F=\frac{D^2(2u+6r-3p+1)-10}{12(D^2-1)}.}
$$
These calibration experiments need no logical Bell pair. They predict the result that a separate direct Bell test should find. If the devices fluctuate together, average this linear expression with the same distribution of triplets in all settings. Using unrelated drift distributions can invalidate the prediction. The pure product action in each trial is an assumption. A coupling between carriers or an unrecorded environment need not obey this identity.

## 2. Two devices that hide their difference for five steps

Use a six-dimensional register labelled 0 through 5. Each of the following operators swaps the two ends of each listed edge and fixes every other vertex.

| Device | First edge | Second edge |
|---|---|---|
| $A$ | 0 ↔ 1 | 3 ↔ 4 |
| $B$ | 1 ↔ 2 | 4 ↔ 5 |
| $C$ | 2 ↔ 3 | 5 ↔ 0, weight $\eta$ in both directions |

Take $\eta=+1$ or $-1$. Each operator is its own inverse and adjoint. A closed walk of fewer than six steps crosses the marked edge an even number of times. Indeed a closed walk with odd crossings there has odd crossings on every edge by flow parity at each vertex. Stays have no effect on this parity. Consequently **every** ordinary trace of a word of length at most five agrees. Their finite linear combinations, and products of such trace values, also agree. Both models obey the starting exchange law by its converse.

Every pair return vanishes. Multiplying the three matrices gives a two-cycle and a four-cycle, with weight product $\eta$ on the two-cycle. Thus $\mathrm{Tr}((ABC)^2)=2\eta$. Here $xzy=(AB)(CA)(BC)=(ABC)^2$. The exact predictions are

| Marked edge | $K$ | $J$ | Probability of opposite cycle labels $p$ | Equal labels $r$ | Direct memory score $F$ |
|---|---:|---:|---:|---:|---:|
| $+1$ | 2 | $2/3$ | $55/162$ | $1/3$ | $46/315$ |
| $-1$ | −2 | $4/3$ | $53/162$ | $1/3$ | $47/315$ |

Opposite means the sum is zero modulo three, including the pair $(0,0)$. Both absolute fidelities are low. This example was designed for identifiability. It rules out using only shorter single-carrier traces to predict the exact score universally. It places no lower bound on arbitrary controlled measurements or how the three devices can be used in parallel.

## 3. A falsifiable comparison and its cost

For the specified two alternatives, predict the positive marking if the fraction with zero sum exceeds $1/3$ and the negative marking otherwise. The margin is $1/162$. For independent trials the one-sided Hoeffding bound gives
$$
                  \Pr(\text{wrong marking})\le
             \exp[-2n(1/162-\epsilon)^2]
$$
when systematic probability error is bounded by $\epsilon<1/162$. At zero bias **145,000** trials suffice for error below $1/50000$ for either alternative. With absolute bias at most $0.001$, **210,000** trials suffice. The [script](trial.py) bounds the exponential by finite Taylor sums and gives synthetic counts. The budgets are sufficient. No optimality claim is made.

A different test uses no promise of a marking. Estimate all five frequencies for an arbitrary fixed triplet. An error of at most $e$ in each gives error at most $7e/3$ in $F$, since $D\ge2$. Taking $e=3/700$ and 350,000 independent trials per setting suffices for error at most 0.01 with failure probability below $1/10000$ by a union bound. Both cycle events share one batch. This precision would **not** resolve the small difference of the two Bell scores in the table. The direct sign discriminator uses the cycle sum alone. To test the memory identity itself one must also budget independent direct Bell trials and systematic errors. Disagreement would reject at least one of the specified apparatus assumptions or calculations. Agreement is also predicted by ordinary finite quantum mechanics.

## 4. Checks independent of the formula

[The direct construction](six.py) builds the code projector and three encoded Pauli matrices on the full tensor product. Take $Z=P S_{12}$, $X=P(S_{23}-S_{13})/\sqrt3$, $Y=-iZX$. For $M=P,X,Y,Z$ the trace-decreasing qubit channel has Pauli transfer diagonal $`\mathrm{Tr}(M V M V^\dagger)/\mathrm{Tr}\,P`$. Its Bell score is the sum of these four entries divided by four, by expansion of the Bell projector into Pauli products. Integer scaling eliminates the square roots.

The script enumerates all 364 words through length five and all 729 at length six. It tests both signed examples and 120 further rational cases in dimensions two through six. Gaussian integer numerators and powers of five are used for the matrix comparisons. Matrix entries are held in complex double precision, with integral products and sums exactly representable. For example, each entry of the triple numerator has modulus at most 125 and the Pauli test matrices scaled by $3$ or $3\sqrt3$ have at most six nonzero summands of magnitude at most two in a row. Even bounding a trace by $216^3$ terms of size $12^2\cdot125^2$ stays below $2^{53}$. Separate floating computations form the three spectral projectors explicitly and check both measured frequencies. None of these simulations uses data from a physical device.
