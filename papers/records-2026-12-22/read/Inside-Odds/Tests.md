[All studies](../../ORDER.md) · [Original source](../../collection/Inside-Odds/Tests.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# How the clock result could fail in a laboratory

[Guide](README.md) · [Proof](Proof.md) · [Reproduce](Checks.md)

The model requires one reference to fix the generator and price the preparation. That identification can be challenged. No physical experiment or observational data are reported in this edition.

## 1. A test with a genuinely independent reading

In a device with at least three resolved energy levels, estimate stationary populations $p_i$ in a known common basis. Independently measure transition frequencies, for example from phase evolution after a separate coherent preparation. Use one resolved nonzero transition $a,b$ to set the scale. Before inspecting a second transition, predict

$$
\frac{|\omega_{ij}|}{|\omega_{ab}|}
=\frac{|\log p_i-\log p_j|}{|\log p_a-\log p_b|}.
$$

This is a test of the common equilibrium-generator assumptions. It is shared with ordinary Gibbs physics. Fitting a temperature to all the observed frequencies and using those same frequencies to generate the populations would destroy its independence.

**A decision rule.** Preselect the transitions and simultaneous uncertainty intervals, including drift and resolution. Use strictly positive intervals for every population and an anchor whose odds interval excludes one. Propagate the interval endpoints through the logs, differences, absolute values and division, keeping a nonzero denominator. Disjoint predicted and measured frequency-ratio intervals reject the joint assumptions at the stated coverage. Overlap leaves them viable. Near-degenerate anchors are a poor choice. This is a conditional rejection, with loading, coupling to a bath and unresolved levels among possible causes.

For $p\propto(4,2,1)$ the two adjacent frequencies must agree. A device with energies $(0,1,2.05)$ instead gives a ratio of $1.05$. Merely observing that its reference is stationary cannot expose the discrepancy. In the common diagonal basis this reference is stationary for both generators.

### Why a finite test can miss the problem

Let the last energy be $2+\delta$, with $\delta>0$. Compare arbitrary equal-length strings. Let $a$ and $c$ be the differences between their counts of levels zero and two. Their probability ratio is $2^{a-c}$ and the difference of their energies is $-(a-c)+\delta c$. A more probable string with higher energy requires

```math
0<a-c<\delta c.
```

Thus $c\ge\lfloor 1/\delta\rfloor+1$ and $a\ge c+1$. The strings must have at least $a+c$ places. Taking those many outer levels on one side and all middle levels on the other achieves the earliest swap. At $\delta=1/20$ the first violation takes 43 copies. At $\delta=1/1000$ it takes 2,003. The states needed can have extremely small probability.

[Exact histogram enumeration](../../collection/Inside-Odds/swaps.py) · [Results](../../collection/Inside-Odds/swaps.txt) · [All-copy equivalence](../../collection/Inside-Odds/QuietOdds.lean)

## 2. Trying to beat the minimum

[Independent numerical challenge](../../collection/Inside-Odds/hermite.py) · [Results](../../collection/Inside-Odds/hermite.txt)

The optimal spectrum in the proof could mislead a numerical test that only searches over equally spaced energies. We tested the analytic supporting function at and between its contacts and on extra periods. A separate linear program instead chooses probabilities over 4,096 irregularly placed candidates, imposing the centering and Fourier constraints. Across seven cases from $K=2$ to $16$, its minima were between 0.11 and 1.66 parts per million **above** the scalar bound. A restricted grid is expected to overestimate the true minimum. Those numbers refer to the exponential expectation before the logarithm.

For $K=5,t=1$ the scalar minimum is about 3.444896. Drop the fourth moment and the grid reaches 3.323686. This makes the missing condition visible. A clock promised only four distinct readings can evade a five-reading test.

[Mixed clock simulation](../../collection/Inside-Odds/laps.py) · [Results](../../collection/Inside-Odds/laps.txt)

- A three-level stationary auxiliary combined with an optimal ladder gives a rank-three clock. The simulation checks all translated columns at once, the averaged-state residual, the lap split and the return.
- Winding the lowest energy up by $2\pi/t$ rotates the equally spaced ladder, up to a common offset. This preserved the minimum and overturned our initial expectation that every changed winding would cost more. Lifting the highest instead leaves a hole. At $K=4,t=1$ the sampled motion up to a common phase stays the same while the relative entropy rises from 2.587367 to 4.151022. The equilibrium populations can distinguish the cases.
- Price the same pure hand against a uniform reference and use a different generator for motion. Then $D=\log 4=1.386294$, below 2.587367. If the uniform reference also sets the generator, every phase difference vanishes. This counterexample rules out applying the bound to arbitrary clock and reference pairs.
- Shift the level probabilities of the coherent pure preparation 5% toward the Gibbs distribution. The resource falls to 2.489581 nats. Adjacent states now have amplitude overlap 0.038777. An experiment with finite error needs a different threshold.

## 3. A finite-error extension for testing

This extension is a written argument. The machine-checked sharp minimum assumes exact discrimination.

Let $P$ project onto the starting support and suppose $`\|P U^m P\|\le\epsilon`$ for $m=1,\ldots,K-1$ in operator norm. The norm of the sum of translated projections is at most $1+(K-1)\epsilon$. To see it, put the $K$ translated isometries side by side. Their block Gram matrix has identity diagonal and off-diagonal norms at most $\epsilon$. On a block vector the cross terms are bounded using $2ab\le a^2+b^2$. The projection sum has the same largest eigenvalue.

For the interpolant in the [proof](Proof.md), write $T(x)=\sum_{m=1}^{K-1}(C_m\cos mx+S_m\sin mx)$ and $B=\sum_m\sqrt{C_m^2+S_m^2}$. Every centered circular moment has modulus at most $\epsilon$. The supporting function therefore gives $A-B\epsilon$ in place of $A$. The same occupation and logarithm arguments yield, when $A>B\epsilon$,

```math
D\ge\log\!\left[\frac{K(A-B\epsilon)}{1+(K-1)\epsilon}\right].
```

For two readings put $z=\pi/(2t)$. Then $A=\cosh z$, $C_1=-t^{-1}\sinh z$ and $S_1=z\cosh z-\sinh z$. These follow by matching at $\pm\pi/2$. For a pure input the overlap condition can be tested with a return probability bounded above by $\epsilon^2$. For mixed inputs a small average return probability alone does not bound the worst direction in the support. A full-rank noisy state has full support and the norm condition cannot certify a small error. Treating small eigenvalues as zero requires a separate error analysis.

## 4. Same minimum, opposite local answers

**Written corollary.** For any $K\ge2$, any $N\ge2$ and any $t>0$, two clocks on the same $N$ parts can have identical reference, generator, preparation rank, relative entropy and perfect global distinguishability. In one, the first part tells the time exactly. In the other, every proper subset has exactly the same reduced state at all times. This construction uses only a mixture of product states.

Write $|u_m\rangle$ for the cyclic sequence of $K$ orthogonal phase states of the optimal hand in the [proof](Proof.md). Choose the other $N-1$ parts independently and uniformly among $K$ labels each. The reference is the optimal ladder on the hand times a maximally mixed state on each extra part. Its logarithm moves only the hand up to a common phase. Let $x$ be the tuple of extra labels, $s(x)$ their sum modulo $K$ and $r=K^{N-1}$. The two preparations at reading $m$ are

$$
\sigma_m^{\rm visible}=|u_m\rangle\langle u_m|\otimes I_r/r,
\qquad
\sigma_m^{\rm hidden}=\frac1r\sum_x
|u_{m+s(x)}\rangle\langle u_{m+s(x)}|\otimes |x\rangle\langle x|.
$$

- **The global answer is perfect.** With the same tuple, distinct times give orthogonal hand states. Distinct tuples are already orthogonal. Read the hand index and subtract the sum of the extra labels modulo $K$.
- **The price is identical.** Both states have $r$ equal nonzero eigenvalues. Each hand state has identical probabilities in the energy basis. Thus both the entropy and the reference energy agree. The extra $\log r$ in the reference energy cancels the entropy $\log r$. Both preparations attain $P(K,t)$.
- **Every smaller view can be blank.** Losing the hand leaves uniform labels. Losing even one extra label averages the hand over a full orthonormal basis, giving $I_K/K$ independently of all retained labels. The reduced state on every proper subset is maximally mixed. Between ticks the same local unitary acts on that mixture, leaving it invariant. No measurement confined to a proper subset can determine the reading from that state.
- **Where the information went.** In the hidden example the hand's local relative entropy to its reference is $P(K,t)-\log K$. Its mutual information with the other parts is precisely $\log K$. That correlation supplies the missing amount. The visible preparation stores the entire resource on the hand. The reference Hamiltonian and its equilibrium spectrum alone cannot determine the location of the record.

For $K=2$ the labels are just bits. Two fair-looking displays agree at one reading and disagree at the next. Each display taken alone is still fair. A new random draw is not needed at each step. All randomness is in the initial preparation.

The [six numerical comparisons](../../collection/Inside-Odds/laps.txt) trace out every single part in turn, including a check between ticks. They independently check the common price, perfect separation and the difference in first-part readout. This corollary has a written proof and numerical checks. The accompanying Lean theorem establishes the global price and return.

## 5. The next physical boundary

Measuring one part of each joint state in the appropriate basis and comparing the outcomes requires communication. The next question is to minimize the joint preparation cost subject to a specified receiver, a fixed set of allowed controls and a retained output after the hand resets. Count the receiver and its blank memory inside the budget. The [earlier response theorem](../Inside-Atlas/README.md) already tests which ports can be reached. The global price here is a lower bound for such a device. Saturation under restricted operations remains a separate problem.
