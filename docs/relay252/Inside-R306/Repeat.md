[Reading edition](../README.md) · [R306 overview](../R306.md) · [Original source](../../../papers/relay-2026-12-28/Inside-R306/Repeat.md) · [Experiment](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R306/index.html)

# How many times can one private choice be used?

Daniel John Murray · R306 · 27 December 2026 UTC · [Guide](README.md) · [Calculation](../../../papers/relay-2026-12-28/Inside-R306/repeat.py) · [Results](../../../papers/relay-2026-12-28/Inside-R306/repeat.txt)

A reader counts one of the first eight packets in each trial. Suppose the source can learn which packet was counted **after** it commits the input. This leaves the first score intact. It changes the price of playing again.

* With no feedback about the times, one five-way choice gives the R305 mean guarantee for arbitrarily many trials.
* With every previous time available to the source, a mean guarantee of 0.950612 forces **more than 1.1380 bits of timing entropy per trial**, even allowing correlated schedules and any of the eight times.
* Repeating the specific R305 distribution independently takes 1.87482 bits of entropy per trial. Keeping all 32 times exactly retrievable takes 75 binary cells. Allow a 1% chance of getting the whole word wrong and 67 cells are necessary and sufficient.

These statements concern three different resources. A compact timing mechanism, a durable transcript and a supply of independent classical choices can have different sizes.

## 1 · Who can use the past?

Play $N$ separate copies of the R305 deadline game. In each, the source supplies a fresh pure input with its own isolated reference. The reader has the time and count for that trial and applies a recovery before the next trial. The score is the arithmetic mean of the joint pass probabilities. A timing word $T^N$ in $`\{1,\ldots,8\}^N`$ has a known law fixed independently of the inputs. No score, count, recovered system or other timing evidence feeds back to the source before it commits later inputs, except the past times explicitly allowed below. All recovery resources apart from timing are granted as in R305. There is no collective test across trials.

Write $V(q)$ for the one-trial optimized worst score with private time law $q$. In the ideal game, granting the remaining body, R305 Game and Recovery give

```math
V(q)=\min_X\sum_i q_i f_i(X),\qquad
f_i(X)=\sum_b\|\sqrt{E_{ib}}X\|_1^2\le 1.
```

Here $E_{ib}$ are the two effects of counting at packet $i$ and $X$ is the reduced input state. The ideal value upper bounds the game with 521 collected packets. The R305 certified private strategy guarantees 0.950612 even with finite collection. In order from packet eight down to four its law is

$$
p=(459854,223022,211001,92169,13954)/10^6.
$$

**Public past.** Put $q_{j,h}=\Pr(T_j=\cdot\mid T^{j-1}=h)$. The value of the repeated game with fixed timing law is exactly

$$
\frac1N\sum_{j=1}^N\mathbb E_h V(q_{j,h}).
$$

This identity uses the corresponding one-trial value in either version of the game. The reader can choose an optimal recovery rule separately at each public history. Conversely the source can choose its challenging input separately there. Private knowledge of the future word only randomizes the decoder conditional on the current time and history, already permitted. No action changes the law of future times.

In particular, the exact support-constrained optimum for total score obeys a finite recursion. With at most $M$ possible complete words, let $B_0(M)=0$ for $M\ge1$. Then

```math
B_n(M)=\max_{\substack{m_i\ge0\ {\rm integers}\\\sum_i m_i\le M}}
\ \max_{q:\ q_i=0\ {\rm if}\ m_i=0}
\left[V(q)+\sum_{i:m_i>0}q_i B_{n-1}(m_i)\right].
```

Take nonempty allocations and probability vectors. Split by first letter for the upper bound and concatenate the chosen subtrees for attainment. This counts possible words, without pricing their controller.

**Hidden past.** If the source has no information correlated with the times at any commitment, the same argument uses the unconditional marginal at each trial. For the lower bound ignore the past when decoding. Thus a single private $T\sim p$ used throughout guarantees the same mean as fresh draws. Once any completed time is readable, this particular reuse reveals every subsequent time. By the R305 fixed upper bounds, each such trial then scores at most

$$
0.917405p_8+0.874385p_7+0.863(p_6+p_5+p_4)=0.89055746234
$$

against a suitable source. In a test of the word itself, the total variation distance from independent draws is $1-\sum_i p_i^N$, already above 0.997 at eight trials. A guarantee on the expected score alone gives no concentration bound for the observed average. An outcome or clock signal correlated with timing would also require a different feedback model.

## 2 · Even an alternative high-scoring schedule must keep branching

The following lower bound uses only the certified inequalities from R305 Game and Leak. At a public history set $t=V(q)$ and $\delta=1-t$. In the ideal game let $X_8$ be the worst input at time eight. We have $f_8(X_8)\le0.917405$ and $f_7(X_8)\le0.9948417$. Challenge with $X_8$, then separately with the worst input at seven or any earlier packet. Using 1 elsewhere gives

$$
t\le0.950620,\qquad
a q_8+c q_7\le\delta,\qquad b q_7\le\delta,\qquad
0.137 q_i\le\delta\quad(i\le6),
$$

where $a=0.082595$, $b=0.125615$ and $c=0.0051583$. The same caps hold for finite collection by the ideal upper bound.

Put $A=1/a$, $B=(1-c/a)/b$. The largest atom is at most $A\delta$. The sum of the two largest is at most $(A+B)\delta$. For eight and seven this follows by eliminating $q_7$ from the first two weighted caps. With eight and an earlier time use $B>1/0.137$. Without eight use $A+B>2/b$.

Write $t_0=1-a$, $t_1=1-1/(A+B)$ and $t_2=0.950620$. For $t_0\le t\le t_1$, the vector $(A\delta,1-A\delta)$ padded by zeros majorizes $q$. For $t_1\le t\le t_2$ use $(A\delta,B\delta,1-(A+B)\delta)$ instead. Both lists are decreasing on their stated ranges. Their base-two Shannon entropies therefore lower bound $H(q)$. On each interval entropy of the affine vector is concave, so its endpoint chord is a lower bound.

| Score | Chord height in bits, rounded |
|---:|---:|
| 0.917405 | 0 |
| 0.948903797 | 0.959000 |
| 0.950620 | 1.138866 |

The slopes increase. The two chords with zero below $t_0$ give a **convex** lower bound $L(t)$. The chain rule and Jensen's inequality now yield, for any guaranteed mean score $s$,

```math
\log_2|\mathrm{supp}\,T^N|\ \ge\ H(T^N)
=\sum_j\mathbb E_h H(q_{j,h})\ \ge\ N L(s).
```

The replay encloses $L(0.950612)$ between 1.13802746 and 1.13802747. It uses rational arithmetic, reducing logarithms to $1\le x\le2$ and bounding the tail of $2\sum_{k\ge0}y^{2k+1}/(2k+1)$ with $y=(x-1)/(x+1)$ by a geometric series. This is a necessary rate. Its optimality for the ring is open. It applies to a preselected word stored in a classical seed since deterministic processing cannot increase its entropy. It also applies to a perfectly readable transcript wherever held. It does not force a small quantum control element to start with that much mixed-state entropy.

Thus 32 rounds at this guaranteed mean require at least 37 binary cells for an exact transcript. If the one-trial guarantee must hold at **every** reached history, the two-largest-masses bound gives more. Above $t_1$, no two times suffice at any node. Induction gives at least $3^N$ possible words, requiring at least 51 cells for 32 rounds.

## 3 · Exact storage and controlled errors

If at **every** positive-probability public history the next draw must have law $p$, multiplication gives the product law $P=p^{\otimes N}$. Its support is $5^N$ and entropy is $N H(p)$. Exact persistent distinguishability requires that many orthogonal alternatives somewhere. This includes any copies left at the source that suffice to read the word.

For a general probability vector $P$ sort the masses $P_1\ge P_2\ge\cdots$ and let $K_\epsilon(P)$ be the smallest $k$ with $\sum_{i\le k}P_i\ge1-\epsilon$, for $0\le\epsilon<1$. Two different approximations have the same sharp dimension cost.

1. To simulate a classical word law within total variation $\epsilon$, support $K_\epsilon$ is necessary because all omitted mass counts. Moving the omitted mass onto the largest entry attains it.
2. To encode an actual draw and later read back the **entire** word with average error at most $\epsilon$, even a quantum record needs dimension $K_\epsilon$ in the absence of side information. With effects $F_i$ and states $\rho_i$ in dimension $d$, the success contributions $\mathrm{Tr}(F_i\rho_i)$ lie in $[0,1]$ and sum to at most $`\sum_i\mathrm{Tr}\,F_i=d`$. Hence success is at most the mass of the first $d$ words. Encoding those orthogonally and sacrificing the rest suffices.

The least entropy of a classical law within $\epsilon$ is also explicit. Move $\min(\epsilon,1-P_1)$ mass from the smallest entries first onto the largest. The new leading sums are $\min(1,\epsilon+\sum_{i\le k}P_i)$ for each $k\ge1$, an upper bound for any competitor. Thus this law majorizes all competitors and simultaneously attains minimum support. The entropy statement concerns simulation, with no requirement that its laws have the original marginals.

| Trials | Exact binary cells | Cells for 1% word error | Least simulated entropy at 1% total variation, bits |
|---:|---:|---:|---:|
| 1 | 3 | 3 | 1.8170 |
| 4 | 10 | 9 | 7.3898 |
| 8 | 19 | 18 | 14.8233 |
| 16 | 38 | 34 | 29.6516 |
| 32 | 75 | 67 | 59.3096 |

The replay groups words by their five letter counts, orders exact integer masses with their multinomial multiplicities and splits the final tied group as needed. Entropies in this table are numerical. At total variation $\epsilon$ on the whole word, any fixed bounded mean score in $[0,1]$ changes by at most $\epsilon$, even for source strategies depending on earlier times. Apply the same decoder to both laws and condition on the word. This control is additive for the mean and permits rare badly distorted histories.

If instead the conditional law must be within $\epsilon$ of $p$ **at every reached history**, the exact minimum support is $K_\epsilon(p)^N$ by branching and the minimum entropy is $N$ times the one-letter minimum by the chain rule. Independent copies of the one-letter extremizer achieve both. At 1% this stronger requirement still needs all $5^N$ words.

## 4 · Can a coherent draw be reset?

Suppose a generator of dimension $d$, initially of rank $r$ in state $\sigma$, emits one initially blank timing slot per step by a unitary on generator and slot. No other sinks or fresh random inputs are available. Gates may depend on the step. Require the outgoing slots **jointly**, after tracing out the generator, to have density matrix $`\mathrm{diag}\,P`$ before any external measurement. For independent draws,

$$
dr\ge5^N,\qquad \log_2 d+S(\sigma)\ge N H(p).
$$

Purify $\sigma$ by a reference of dimension $r$. The complement of the slots has dimension $dr$ and the same nonzero spectrum as the slots. Subadditivity gives the entropy bound since the reference entropy stays fixed. At trace distance $\epsilon$ from the target, $dr\ge K_\epsilon(P)$ still holds. Project onto the actual support and use the bound on the target mass in any rank-$`dr`$ projector, obtained by summing its diagonal entries against $P$.

* **Pure generator.** The dimension bound is exact, including the approximate version. Prepare amplitudes equal to square roots of the chosen simulation law on orthogonal word labels and copy one letter at each step to the blank outgoing slot. Distinct word labels remaining in the generator remove all off-diagonal entries on the slots.
* **Mixed generator.** For $N=2k$ the exact minimum is $5^k$. Start with $k$ independent diagonal letters. Swap them successively into the first $k$ slots. The generator holds blanks. For the last $k$ slots create one pair $\sum_i\sqrt{p_i}|i\rangle|i\rangle$ at each step between an unused blank in the generator and its slot. This restores the initial marginal of the generator, correlated with the last $k$ outputs. At $N=2k+1$ a bound is $\lceil\sqrt{5^N}\rceil\le d_{\min}\le 3\cdot5^k$. Use one extra three-state register initially mixed over two groups of sizes three and two with their group probabilities. In the middle step map each group label to a purification of its conditional letter law using that register and one blank slot. The two images are orthogonal by disjoint letter sets.
* **Independent reset.** Returning the generator to its initial state in product with the slots is impossible for any nontrivial classical word under these rules. The global rank would grow from $r$ to $`r|\mathrm{supp}\,P|`$. Restoring the marginal alone, as above, can give correlations across successive uses.

If only a later basis measurement is specified, pure slots $\sum_i\sqrt{p_i}|i\rangle$ prepared independently suffice with a trivial generator. Their joint state is distinguishable from a classical record. Projecting two slots onto the pure product gives probability 1 there and only $(\sum_i p_i^2)^2\approx0.0988573$ for the classical product. External dephasing, readable copies and discarded registers change the accounting. A finite room can relocate the cost of remembered alternatives. No claim here requires every possible history to remain readable after its physical traces are erased.
