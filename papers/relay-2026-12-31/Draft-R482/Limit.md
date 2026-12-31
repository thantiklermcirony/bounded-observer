# What can never be learned by dropping one output?

**Daniel John Murray · R482 · 31 December 2026 · Finite precision theorem**

[Interactive example](Loss.html) · [Moving reference](Moving.md) · [Lower-bound channels](MovingCost.md) · [Lean inequalities](Limit.lean) · [Calculation](limit.py) · [Log](limit.txt)

## The exact price in even dimension

Imagine having perfect experimental knowledge of every five-output restriction of the same unknown six-output process. You may choose every possible input, even entangled with a retained auxiliary system. Each fresh visit draws a new set of six paths. For that visit one output is completely discarded, with no data taken from it. You can have the exact channel for **each** choice of which output to discard. How accurately can these data predict the mean memory score of the relative motions?

Let $e_{\rm omit}(D)$ be the infimum over all estimates of the worst absolute error over the ensembles in [Moving](Moving.md). For all even $D\ge2$,
$$
 \boxed{ e_{\rm omit}(D)=\frac{D^2+2}{16(D^2-1)}. }
$$
The right side is an upper bound for every $D$. The [odd-dimensional theorem](Odd.md) gives $(1+(1+\cos(\pi/D))/D^2)/16$ for every odd $D\ge3$. Thus the error approaches $1/16$ from above. For a qubit the sharp error is $1/8$. These statements concern missing output data even at infinite precision. A small sample or a noisy detector is a separate limitation.

## The interval available to the reader

Put $a=1/D^2$, $u=S/D^2$, $v=T/D^3$, $J=1-K/D$, with $S,T,K$ as in [Moving](Moving.md). Then
$$
 6(1-a)F=1+u-6a+2v+aJ.
$$
Each of the three squared normalized pair traces is available using just four outputs. The Gram determinant of the three normalized matrices and the arithmetic–geometric mean inequality give
$$
 2v\ge u-1,\quad 27v^2\le u^3,\quad 0\le u\le3.
$$
Hence $v\le u/3$. For $u\le3/4$ we get $2v\ge-u/3$ directly. Above $3/4$ the determinant bound gives the same inequality.

The improvement comes from keeping the commutator term. For $X=U_1^\dagger U_2$ and $Y=U_1^\dagger U_3$, set $`c=\mathrm{Tr}\,X/D`$. Then

```math
 \sqrt{2DJ}=\|XY-YX\|_2
 \le 2\|X-cI\|_2=2\sqrt{D(1-|c|^2)}
```

in the Hilbert–Schmidt norm by the [loop identity](../Draft-R481/Six.md) and unitary invariance. Cycle the three arms. The real reverse trace is unchanged by cyclicity, so the three bounds average to $0\le J\le2(1-u/3)$.

All the affine bounds survive ensemble averaging. Use the mean $u$ in the following interval for $6(1-a)\mathbb E F$,

```math
 \begin{aligned}
 L(u)&=1+u-6a+\max(-u/3,u-1),\\
 H(u)&=1+u-6a+2u/3+2a(1-u/3).
 \end{aligned}
```

The width increases to $u=3/4$ and decreases afterwards. Its maximum is $3/4+3a/2$. Taking the midpoint and dividing by $6(1-a)$ proves the asserted upper bound for every dimension. An estimate outside $[0,1]$ could also be clipped. [Limit.lean](Limit.lean) verifies the scalar inequalities, the midpoint and the normalization.

## Why no estimate can do better in even dimension

Let $X,Z$ be the usual two Pauli matrices repeated on $D/2$ blocks. Put $B=(I+i\sqrt3 Z)/2$. Use the following relative triples.

| Hidden choice | Relative arms | Each normalized squared pair trace | $v$ | $J$ |
|---|---|---:|---:|---:|
| Aligned | $I,I,I$ | 1 | 1 | 0 |
| Anticommuting | $I,X,Z$ | 0 | 0 | 2 |
| Opposite rotations | $I,B,B^\dagger$ | $1/4$ | $-1/8$ | 0 |

The first ensemble mixes aligned with probability $1/4$ and anticommuting with probability $3/4$. The second uses opposite rotations every time. In **both** ensembles add the same independent unrecorded changes of input and output frames and conjugate mixing specified in [the six-slot construction](MovingCost.md). These preserve all listed targets in each draw. In expectation the three pair traces agree and $u=3/4$. The first ensemble reaches the upper end of the interval and the second reaches the lower end.

Agreement of only three scalar readings would be too weak. The six-slot channel calculation in [MovingCost](MovingCost.md) shows the full difference has only terms with output factors $L_0\otimes L_0$ and $H_0\otimes H_0$ in its notation, where $L_0$ denotes the imaginary cycle there called $L$. Each factor has zero partial trace over **every** one of its slots. Dropping any one output makes the two channels identical on all inputs. Any estimate must therefore give the same answer on these two data sets, losing at least half their separation in one case. This proves sharpness.

| Local dimension | Low score | High score | Sharp worst error |
|---:|---:|---:|---:|
| 2 | 0 | $1/4$ | $1/8$ |
| 4 | $1/5$ | $7/20$ | $3/40$ |
| 6 | $8/35$ | $51/140$ | $19/280$ |
| 8 | $5/21$ | $31/84$ | $11/168$ |

These examples use deliberately hidden frames. If a reader knows the frames or can repeat the same underlying draw, the class of allowed experiments is different. Keeping all six outputs permits [exact identification from probabilities](Moving.md), with a potentially large [finite-sample cost](MovingCost.md). This is a prediction of a specified finite quantum model. No experiment has been run on physical devices here.
