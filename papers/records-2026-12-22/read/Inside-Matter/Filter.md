[All studies](../../ORDER.md) · [Original source](../../collection/Inside-Matter/Filter.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Can a finite reader measure a resolvent?

[Port identity](../../collection/Inside-Matter/Ports.lean) · [Five-state calculation](../../collection/Inside-Matter/filter.py) · [Run log](../../collection/Inside-Matter/filter.txt)

Yes, to specified accuracy, **if the apparatus can coherently vary the rate of the entire Hamiltonian**, including the bit bias. The clock can start in a product state. A single static coupling suffices during the run. Keeping a record of which time elapsed spoils the cancellation in the example below.

## A finite clock

Take finite Hermitian $H$, $z=\omega+i\eta$ with $\eta>0$, $K=H-\omega I$ and $`\|K\|\le B`$. Integrating each eigenvalue gives the contraction

```math
F=i\eta(z-H)^{-1}=\int_0^\infty \eta e^{-\eta t} e^{-iKt}\,dt .
```

The constant factor drops out of the port ratios. Choose $N=2^m$ intervals of length $h=T/N$, put $q=e^{-\eta h}$ and $\mu=1/\eta-h/(e^{\eta h}-1)$. Conditional on the exponential time lying in interval $k$, its mean is $kh+\mu$. Prepare the clock

```math
|a\rangle=\bigotimes_{j=0}^{m-1}
\frac{|0\rangle+q^{2^j/2}|1\rangle}{\sqrt{1+q^{2^j}}},
\qquad C=\frac{\mu I+h\sum_j2^j |1\rangle\langle1|_j}{T}.
```

Evolve under $C\otimes K$ for time $T$ and accept the projection back onto $|a\rangle$. The clock eigenvalues lie in $[0,1]$. The term $-\omega C$ is a physical clock phase. Projecting the clock gives the following operator on the input state, by the binary expansion of $k$.

$$
A=\frac{1-q}{1-q^N}\sum_{k=0}^{N-1}q^k e^{-iK(kh+\mu)}
=e^{-iK\mu}\prod_{j=0}^{m-1}\frac{I+q^{2^j}e^{-iKh2^j}}{1+q^{2^j}} .
$$

This is [linear combination of unitaries by postselection](https://arxiv.org/pdf/1511.02306#page=6). The product also gives a sequential implementation with one reusable control bit, $m$ successful projections and total simulated evolution time below $T$. It needs the ability to pause evolution during resets.

## Error and cost

Truncating and normalizing the exponential changes the operator by at most twice its omitted mass. Within each interval expand the unitary about the conditional mean. The linear term averages to zero, the second derivative has norm at most $B^2$ and the variance is at most $h^2/4$. Therefore

```math
\|A-F\|\le \epsilon_0=2e^{-\eta T}+B^2h^2/8 .
```

For target $\epsilon$ in $(0,1)$ take $T=\log(4/\epsilon)/\eta$ and $N$ a power of two at least $\max(1,BT/(2\sqrt\epsilon))$. Read-time uncertainty bounded by $\tau$ adds at most $B\tau$. A joint Hamiltonian error of norm $\delta$ adds at most $(T+\tau)\delta$ by integrating the difference of evolutions. Arbitrarily large finite biases are allowed in the identity. A uniform finite cost needs a bound on them.

**Local implementation.** If $H=\sum_\ell H_\ell$ has local terms, a shared clock couples to every term. To retain local couplings, distribute its computational labels coherently to local registers by a tree of controlled bit flips on initially blank bits. Each term uses its own rate register, with the frequency shift counted once. The common-label subspace is invariant and the restricted Hamiltonian is exactly the one above. Reverse the distribution before projecting. This costs $O(mL)$ bits and bit flips for $L$ registers on a connected tree. It requires coherent setup, isolation of the registers and a timed read.

**Internal timing option.** Alternatively compile the sequential product into gates and use a [Feynman history clock](https://arxiv.org/abs/0908.4219). Retain the control bits and check all of them at the end. For gates $U_j$ on a programme of length $D$, use static hops $J\sqrt{j(D+1-j)}|j\rangle\langle j-1|\otimes U_j$ plus adjoints. The basis at position $j$ rotated by $U_j\cdots U_1$ reduces this exactly to the [scalar chain](Electric.md). Conditional on the final position the circuit is complete at any read time of nonzero arrival. Arrival contributes a separate factor $\sin^{2D}(Jt)$, averaging $\binom{2D}{D}/4^D$ over a period. Bounded hop strength requires $J$ of order $1/D$. This option simulates an implementable circuit, with gate errors adding in norm by telescoping. It cannot turn an uncontrollable unknown bias into a controlled gate.

## What comes out

For a unit input $\psi$ and output projector $P$, the joint clock and port probability is $`\|PA\psi\|^2`$. Its square root differs from $`\|PF\psi\|`$ by at most the total operator error. For two swapped runs let $a_i,b_i$ be the square roots for yes and no. The corrected estimate is

$$
\widehat p=\frac{a_1a_2}{a_1a_2+b_1b_2}.
$$

Bound it below by lowering both yes amplitudes and raising both no amplitudes by the error, clipping at zero. Reverse for the upper bound. Abstain if the denominator is unresolved. With $M$ independent launches per run, widen each of the four observed probability intervals by $\sqrt{\log(8/\delta)/(2M)}$ before taking square roots for simultaneous sampling coverage at least $1-\delta$ by Hoeffding and a union bound. Clip probabilities to $[0,1]$.

In [the check](../../collection/Inside-Matter/filter.py) a source couples to two gates with amplitudes $\sqrt{p},\sqrt{1-p}$ for $p=1/9$. Each gate couples to its own terminal with unit strength. All energies vanish except a terminal bias of 3 swapped between runs. This tests the filter with a known split. For $z=0.3+0.7i$, $T=24$ and 12 clock bits, the deterministic interval is **[0.1107534, 0.1114696]**. The two runs need on average **7.735 and 26.620 launches per accepted terminal event**, before any extra history clock. These yields need not persist for other biases or longer paths. Sampling the same times and averaging probabilities instead gives **0.1621221**. That difference quantifies the coherence requirement.
