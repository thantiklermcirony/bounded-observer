# How many facts can two observers recover independently?

**R521 · Main result · Written proof**  
[Guide](README.md) · [Check the stability premise](Repeat.md) · [Finite precision](Precision.md) · [Rational examples](graph.py) · [Results](graph.txt)

Two people each read one output of an apparatus. Sometimes both can work out which state the apparatus was in, even though their readings usually disagree. Sometimes they agree on almost every reading and can recover no nonconstant common state at all. How many paired readings must a third comparison of their records span to tell which situation holds?

No external coordinate system enters the test. The comparison can be performed by the observers after they exchange records. The two local decoders themselves must work separately. This distinction matters.

## What is being counted

A run has a fixed setting $i$ with weight $\pi_i>0$. Conditional on $i$, the successive pairs of finite symbols $(X,Y)$ are independent with one law $q_i$. Within a pair any correlation is allowed. Merge identical joint laws, leaving $s\le m$ settings. The marginal laws are $x_i$ and $y_i$. Runs can start afresh. All lengths below mean **the length of the available population law**, with every shorter marginal available by summation. No particular finite sample size gives exact probabilities. [Repeat](Repeat.md) supplies a separate test for this model under a memory bound.

A fact here is a finite label of the run setting that either observer, with the model known, can recover from their own record with error tending to zero as it grows. A new shared random bit on each trial is a different question. No claim about subjective meaning enters this definition.

Draw a bipartite graph. Each distinct $x_i$ is a left vertex, each distinct $y_i$ a right vertex. Put one edge for each $i$. Parallel edges are harmless. Let $c$ be the number of connected components.

* If two settings have the same $x$, the entire left record has the same distribution under them. Unequal target labels would force nonvanishing error on at least one, even with randomized decoding. The same holds on the right. Therefore a recoverable label is constant on every component.
* Conversely each side can estimate its own finite marginal type by nearest empirical frequencies. For distinct types separated by at least $\gamma$ in maximum coordinate distance, the error after $L$ trials on an alphabet of size $a$ is at most $2a\exp(-L\gamma^2/2)$. A single type needs no estimation. Either side can therefore name its component.

So $c$ is the **largest number of distinguishable values** of one persistent common label. Every common label is a function of this one, unique up to renaming. The information in bits also depends on the component weights. This is the common-function construction of Gács and Körner applied to **local probability laws**, which can differ sharply from the raw outcomes. See [Prabhakaran and Prabhakaran, Section II](https://arxiv.org/pdf/1206.1282).

## The three thresholds

In the worst case over finite alphabets with $m\ge3$,

| Question about a stable run | Necessary and sufficient length |
|---|---:|
| Can two observers recover any nonconstant common fact? | $2m-3$ |
| How many distinguishable values can the richest such fact take? | $2m-2$ |
| What are all the joint setting laws and weights? | $2m-1$ |

For $m=2$ the lengths are 2, 2 and 3. For $m=1$ the first two answers are fixed and one trial identifies the law. The first test also recovers the count clipped at $m-1$. It can leave the last two possible counts unresolved. Deciding that a common label exists does not by itself construct the local decoding rules.

### Count by comparing two disjoint groups

Write $t=m-1$, $z_i=(x_i^{\otimes t},y_i^{\otimes t})$ stacked vertically and form

$$
G=\sum_i\pi_i z_i z_i^\top.
$$

Every entry is observable from $2t$ paired readings. For instance the off-diagonal block looks at a word from X in trials 1 to $t$ and a word from Y in trials $t+1$ to $2t$. Using the same trials for both can introduce within-trial correlation. Use the same separation for the two diagonal blocks.

Let $G_X,G_Y$ be the diagonal blocks. Then

```math
\boxed{c=\mathrm{rank}\,G_X+\mathrm{rank}\,G_Y-\mathrm{rank}\,G.}
```

To see why, a word of length $t$ evaluates a monomial of degree $t$ on a marginal. Its linear span contains every lower degree polynomial by multiplying by powers of the sum of the coordinates, which is one. At most $m$ distinct vectors can be separated by degree $m-1$. For a chosen vector, for each other vector pick an affine factor zero there and one at the chosen vector. Multiply these factors. Thus the X rows as functions of settings span all functions of $x_i$, and the Y rows all functions of $y_i$. Scaling all functions by the same positive $\sqrt{\pi_i}$ in coordinate $i$ preserves dimensions and intersections. The three Gram ranks give the dimensions of the two spaces and their sum. The dimension of their intersection is exactly $c$ by the graph argument.

### Save a trial when the question is existence

For $m\ge3$ use the rectangular table

```math
H=\sum_i\pi_i z_i (q_i^{\otimes(m-2)})^\top,\qquad
b=\mathrm{rank}\,H_X+\mathrm{rank}\,H_Y-\mathrm{rank}\,H,
```

where $H_X,H_Y$ are the two row blocks. The right group uses both outputs on each of its $m-2$ trials. Then

$$
\boxed{\min(b,m-1)=\min(c,m-1).}
$$

If $s\le m-1$, the right features separate all joint laws by interpolation as before. The same holds if $s=m$ and the joint laws are noncollinear. To isolate a chosen point, some two others have an affine line missing it. Otherwise all points lie on one line. A single affine factor kills this pair while taking value one at the chosen point. Kill each remaining unwanted point separately. This uses only $m-2$ factors. Therefore right multiplication preserves the three row ranks and $b=c$.

In the only remaining case all $m$ distinct joint laws lie on a line. The right feature matrix has rank $m-1$ by univariate interpolation. Each marginal projection is constant or injective on the line. Both can be constant when only the correlations change. An injective side and the whole stack containing it have row rank $m-1$ after multiplication. A constant side has rank one. If both are injective, $b=m-1$ and $c=m$. If one or both are constant, $b=c=1$. This proves the formula in every case.

If exactly $m$ distinct laws are promised, rank $m-1$ of the right features detects the exceptional line, using their Gram matrix on $2m-4$ trials. In this case both projected ranks $m-1$ flag the missing component. If $X,Y$ are independent within every setting, the exception with both projections injective cannot occur. Along a line with two varying marginals some product coordinate has a nonzero quadratic term. It cannot coincide with an affine joint coordinate at three distinct parameters. Under that stronger premise $2m-3$ suffices for the exact count too. When $m=2$ under within-setting independence, even the one-trial cross covariance is the outer product of the two marginal differences times $\pi_1\pi_2$. Its nonvanishing decides existence.

### Recover the whole model

Two measures with at most $m$ atoms have at most $2m$ points in their union. Isolate each point with at most $2m-1$ affine factors. Equality of all word probabilities through that degree implies equality of every weight. This last threshold is an established result for grouped samples. See [Vandermeulen and Scott](https://arxiv.org/abs/1502.06644).

For explicit inversion read $s$ from the rank of the degree $m-1$ joint Gram. Choose a scalar linear projection separating all $s$ types, detectable by a full-rank scalar moment matrix of size $s$. Good projections avoid finitely many hyperplanes. For moments $M_j$ of this scalar, solve $\sum_{k=0}^{s-1}a_k M_{k+l}=-M_{s+l}$ for $`0\le l<s`$. The roots of $u^s+\sum a_k u^k$ are exactly the scalar values by Vandermonde invertibility and positive weights. Solve for the weights with the Vandermonde matrix, then the weighted coordinates using one joint symbol and powers through $s-1$ on separate trials. Near-collisions require a conditioning analysis.

## Why every last trial matters

On $j=0,\ldots,n$ give even positions weights $\binom nj/2^{n-1}$, and separately do the same for odd positions. These laws agree on polynomials of degree below $n$ by the $`n`$th forward difference identity. Degree-$`n`$ moments differ. For affine joint tables each word of length below $n$ is such a lower degree polynomial.

1. **Existence.** Take $n=2m-3$, $p_j=(j+1)/(2m-1)$. Both worlds have half their weight at $X\sim\mathrm{Bernoulli}(p_0),Y=1$. In the other half $Y=0$, $X\sim\mathrm{Bernoulli}(p_j)$, with even weights in one world and odd weights in the other. Each has exactly $m$ settings. In the even world the vertex $p_0$ joins both right vertices. In the odd world it cannot. The worlds have $c=1$ and $c=2$ while agreeing through length $2m-4$. The probability of all X readings equal to one differs at the next trial. Within-setting independence holds here.
2. **Count.** Set $n=2m-2$ and $X=Y$ a single Bernoulli draw with probability $(j+1)/(n+2)$. Use even and odd laws. Every setting has its own component, hence $m$ against $m-1$. Shorter laws agree. This also proves necessity for existence when $m=2$. Adding the same small fraction of uniform joint noise to every table preserves the argument while making all cells positive.
3. **Full recovery.** Repeat the second construction with $n=2m-1$. Both sides have $m$ different joint laws and identical shorter records, with different mixing measures.

[Exact checks](graph.txt) test the formulas on finite graphs and the matching examples. The parity identity also appears as R520 theorem Inside520.Differences.finiteObserver. See the [proof inventory](Kernels.md) for the split between written and formal arguments.

## What a comparison changes

If readers pool their records before decoding, the relevant type is $q_i$. Suppose two individually fair bits are equal in one setting and opposite in another. One joint trial identifies the setting exactly. Neither person alone can ever identify it.

Even reliable copying is insufficient evidence of a stable common fact. Two settings can have distinct types on both sides with edges $(x_1,y_1),(x_2,y_2)$. Add a third of weight $\delta$ connecting $(x_1,y_2)$ and rescale the others by $1-\delta$. The common count drops from two to one. Every run law, however long, changes in total variation by at most $\delta$. [Finite precision](Precision.md) gives one sufficient resolution budget.
