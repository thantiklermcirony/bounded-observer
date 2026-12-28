# Did the reader actually consult the source?

**R328 · Daniel John Murray · Candidate theorem and experiment**

[Guide](README.md) · [Phase lemma](Phase.md) · [Construction](source.py) · [All examples](source.txt)

Give two observers a book. Both can tell you its first word, then its second, eventually the entire text. One has been reading. The other brought a matching text and a plan for reciting it. Can an observer inside the world tell the difference?

There are two ways to attack this. Change a letter after preparation. Or independently bound the order available at preparation. We calculate the second test exactly in a finite model and give explicit rivals for the first.

## The comparison

Keep a $K$-bit source $X$ with $K\ge1$ and count **all** other internal degrees of freedom together as $B$, of dimension $b$. The full dimension is $D=2^K b$. The initial density matrix $\rho$ may be correlated or coherent. Relative to the uniform state, its initial order in bits is

$$
\Delta=\log_2 D-S(\rho).
$$

One fixed unitary leaves the source basis intact. Split source positions into an accessible subword $a$ and a blocked subword $z$ of $m$ bits. Reassemble them in their original order as $x$. The test of blocked access is the hypothesis

$$
U=\sum_x |x\rangle\langle x|\otimes V_{a(x)} .
$$

Thus the reader may possess information about blocked bits from the start. They cannot influence its subsequent tick directly. This is a model of a conserved classical source. It excludes feedback that changes the source, delayed input through another uncounted port and fresh supplies.

A single fixed projective readout on $B$ must report age $j$ and the correct first $j$ bits, for $j=0,\ldots,K$ in order, each for $n_j\ge1$ consecutive positions including the launch. Age zero has an empty prefix. Use a separate unprobed evolution to each tested duration. The source can be checked at that duration. We supply no clock register or independent phase-sector dimension. Equal-duration steps are assumed. Skipping the intervening positions changes the premise.

## The sharp cost

Let $c_j$ count the accessible positions among the first $j$ and define

```math
T=\sum_{j=0}^K n_j\,2^{m+c_j}.
```

Then

```math
\boxed{\Delta\ge\log_2 T,\qquad D\ge T\,\mathrm{rank}\,\rho.}
```

The deficit bound is attained with every source word equally likely. No privileged spatial coordinates, locality or thermal law are used. The initial tensor split and the designated readout matter.

### Proof

Dephase the source and call the resulting state $\bar\rho$. Write $r_{az}$ for the support rank of its unnormalized block on $B$. The support of $\rho$ lies inside the direct sum of these block supports by positivity. Thus $`\sum_{az}r_{az}\ge\mathrm{rank}\,\rho`$.

Fix $a$. For different times, all the translated block supports on $B$ are orthogonal, even for different blocked words. Indeed the prescribed sequence of ages has no shorter period. Translating the two times together places them at a pair of different ages. The translation is by the same unitary $V_a$ or its inverse, so it preserves inner products. For equal times and different $z$, translate to the final full display. The two different final words again force orthogonality.

Let $b_{j,u}$ be the total dimension on the reader side reporting age $j$ and accessible prefix $u$, with any blocked letters. For each $a$ extending $u$, those orthogonal spaces require

$$
 b_{j,u}\ge n_j\sum_z r_{az}.
$$

There are $2^{K-m-c_j}$ such extensions. Sum over extensions and then prefixes. The age sectors are disjoint. With $`r=\mathrm{rank}\,\rho`$ this gives

```math
 b\ge\sum_{j,u} b_{j,u}\ge\sum_j n_j\,2^{m+c_j-K}\,r.
```

Entropy is at most the logarithm of rank. The same argument shows where the extra cost occurs. A correct letter with no causal path from the source must already be recoverable from the reader side before its public appearance.

### A distribution-sensitive improvement

With base-two entropies put $A_{>j}$ for the remaining accessible letters and $X_{\le j}$ for the whole displayed prefix. Then

```math
\Delta\ \ge\ S(\bar\rho)-S(\rho)
 +\log_2\sum_j n_j\,2^{K-H(A_{>j}\mid X_{\le j})}.
```

To see it, fix a prefix and a compatible complete accessible subword. Inside that prefix sector mix the $n_j$ offsets uniformly and the blocked suffixes with their conditional probabilities. The blocks are orthogonal, so entropy equals the sum of the log offset count, conditional suffix entropy and mean block-state entropy. Average this lower bound on log sector dimension over accessible continuations. Combine the disjoint prefixes with their actual probabilities. The logarithm of total age dimension is at least the entropy of the chosen mixture, hence at least $\log_2 n_j+S(\bar\rho)-H(A_{>j}\mid X_{\le j})$. Sum dimensions over ages and rearrange. Zero-weight conditions are omitted. At the simple minimum the launch must be source-diagonal and each remaining accessible subword must be uniform given the prefix.

## Attaining the cost

Use precisely $T$ basis states on $B$. Each label contains the age, an offset in its allowed range, a complete blocked subword, and the accessible prefix at that age. For a fixed accessible input, cycle through the compatible labels for each blocked subword. Fix all incompatible labels. This is one reversible tick. The readout displays only the age and the reconstructed prefix. It hides the offset and any preloaded future letters.

Choose a uniform classical source. Set the reader to the first offset at age zero with the correct blocked letters already stored. Joint entropy is $K$ bits. Thus $\Delta=\log_2 T$ exactly. After the full cycle the preparation returns and the delivered record disappears. The implementation uses a controlled permutation with arbitrary access to the allowed positions. A bound on interaction locality, processing speed or memory architecture could raise the cost.

## The six-bit test

With six positions at each of seven ages, all versions give every six-bit transcript with probability $1/64$, and the same timing. The table gives the minimum over the stated alternatives.

| Source positions barred from controlling the tick | $T$ | Initial deficit in bits |
|---|---:|---:|
| None | 762 | 9.573647 |
| First only | 768 | 9.584963 |
| Last only | 1,140 | 10.154818 |
| First, third and fifth | 1,056 | 10.044394 |
| All | 2,688 | 11.392317 |

The first and last bits each carry one bit. Blocking the last is more expensive because it must stay hidden and available through more stages. The two extreme designs can even have identical total dimension. Add uniform spectator registers of sizes 448 and 127 respectively.

**Intervention.** Start a fresh trial. After the launch is fixed, invert one source bit without touching the reader. Wait for the final answer. In the constructions the final copy follows an accessible flip and ignores a blocked flip. If every bit is blocked, no source-only unitary applied at launch can change the reader marginal at any time. This last fact is a no-signalling consequence of product dynamics, including for correlated launches. Access being permitted does not force an arbitrary device to use it. In an experiment the actuator, timing choice, unchanged reader and absence of an alternative signal path must be checked. These simulations supply the intervention. They do not derive an independent choice from the tick.

**Order budget.** A verified ten-bit upper bound on initial deficit and a verified perfect history would exclude both complete blocking and blocking of the last bit under these assumptions. It would still admit the first-bit rival. An upper bound cannot be inferred from agreement with the cheaper model.

[The noisy test](Robust.md) states what finite precision can exclude. [Controller](Controller.md) deals with the complementary question of how much of a word is unpredictable to an external purification. [Energy](Energy.md) explains how a different stationary reference changes the cost.
