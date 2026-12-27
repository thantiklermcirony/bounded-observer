[Reading edition](../README.md) · [R303 overview](../R303.md) · [Original source](../../../papers/relay-2026-12-28/Inside-R303/Policy.md) · [Experiment](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R303/index.html)

# What if we try every late pair?

Daniel John Murray · Bounded Observer · R303 · 27 December 2026 UTC

[Guide](README.md) · [One switch](Reader.md) · [Policy and search](../../../papers/relay-2026-12-28/Inside-R303/policy.py) · [Replay](../../../papers/relay-2026-12-28/Inside-R303/policy.txt)

**The gain stays small.** In the same deterministic 48-beat device, consider every history in which the third occupied beat arrives by beat 36. Choose two later beats and a relative phase using that history, or continue counting. Each switch uses the two independent 17-level references and balanced sign measurements from [the single-switch calculation](Reader.md). All other pieces are counted.

| Quantity | Numerical result |
|---|---:|
| Distinct third-click histories | 7,140 |
| History and later-pair choices | 1,555,092 |
| Histories that trigger the chosen policy | 14 |
| Probability of switching per launch | 0.000978609937 |
| Gain over counting in bits per launch | 0.000010302731 |
| Upper comparison with continuous phase in this family | 0.000010323236 |

The gain is about 18% larger than the single 17-level switch, still only about ten millionths of a bit per launch. One history, with clicks on 2, 7 and 16, contributes about 86% of the improved policy's gain. It uses beats 17 and 21 at relative phase $87\pi/120$. Phases are equivalent modulo $\pi$ up to swapping the sign labels.

## What was searched

The [default calculation](../../../papers/relay-2026-12-28/Inside-R303/policy.py) replays the frozen 14-row table directly from the ring law. Each row lists three occupied beat numbers, the later two selected beats, and the phase index $k$ for $k\pi/120$. The reader can match the table as soon as the third count arrives. No future outcomes enter that choice. The triggers are disjoint because the third count is unique. Their unconditional gains therefore add. The default replay uses a separate likelihood calculation from the search.

Run `python -B policy.py --scan` to repeat the larger numerical search. It propagates only branches with up to two clicks and hands each third-click branch to a one-particle calculation. For each history, all later pairs and phases compete with zero gain from counting. The procedure uses no measured data to fit the rule.

## Checking the angular search

In the notation of [Reader.md](Reader.md) define $M=v+|A|^2+|B|^2$, $z=\bar A B$ with conjugation entrywise, and $b=2\mathrm{Re}(\xi z)$ for a complex phase parameter of modulus $\rho=(480/489)^2$. Use $\langle\cdot\rangle$ for the mean over the 70 labels. The information sacrificed by merging the three affected outcomes is $D=F(v)+F(|A|^2)+F(|B|^2)-F(M)$. Splitting that merged outcome by the sign product recovers

$$
 \langle M g(b/M)\rangle -
 \langle M\rangle g(\langle b\rangle/\langle M\rangle),\qquad
 g(x)=\frac{(1+x)\log_2(1+x)+(1-x)\log_2(1-x)}{2}.
$$

Subtract $D$ to obtain the gain. The recovered information is convex in $\xi$. Mixing choices independently of the input and retaining the choice label gives their mean information. Dropping that label gives the mixed channel and cannot increase information. Thus a regular circumscribed polygon of $2n$ vertices, at radius $R=\rho/\cos(\pi/(2n))<1$, bounds the best continuous phase from above by its best vertex. The same angles at radius $\rho$ give implementable choices. Opposite vertices give identical information.

To skip unpromising pairs, the positive even power series obtained by integrating $g''(x)=1/((1-x^2)\ln2)$ gives $g(x)\le g(R)x^2/R^2$ for $|x|\le R$. Drop the subtracted mean term and maximize the resulting squared real part over phase. This bounds recovery by

$$
 2g(R)\left(\left\langle |z|^2/M\right\rangle+
 \left|\left\langle z^2/M\right\rangle\right|\right).
$$

At $n=12$ this screen left 66,884 pairs for the coarse polygon comparison. Choices still capable of positive gain were refined at $n=120$. The reported interval uses floating-point calculations, with no certified rounding enclosure. The [single-switch check](Reader.md) separately establishes a strict advantage. The family here fixes the decision at the third count through beat 36. Earlier phase probes, more probes, changes conditional on the first sign, other reference preparations and coherent storage remain outside this comparison.
