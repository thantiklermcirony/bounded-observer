# When a journey becomes visible, its order can become visible too

**R560 · Consequence for the reader · Written proof**

Suppose a traveler wants the difference between destinations to be visible, while different routes to the same destination look alike. Can the traveler simply repeat each move until the signal is large enough? The [microscopic limit](Microscopic.md) lets us answer for a specified reader.

## The test

Use the equilibrium law in the microscopic paper with a fixed number $q\ge3$ of records and a fixed finite stack. The growing-height extension in its section 5 also works. For two unitary word operators set

$$
 d(A,B)=1-\left|\mathrm{tr}(AB^\dagger)/q\right|^2.
$$

This is a squared distinguishability measure for the normalized vectors of matrix entries. It ignores an overall phase. It vanishes exactly for equality up to such a phase. A reader who has an additional phase reference is a different experiment.

Choose a deterministic maximum number of returns $R(\beta)$, counting one outward and one inward door crossing as a return. Ask whether both of the following are possible as $\beta$ grows.

1. Some word of length at most $R$ stays distinguishable from the idle word with a fixed positive distance and probability bounded away from zero.
2. The maximum distance between two words of length at most $R$ with the same tally of moves tends to zero in probability.

**No choice of $R$ achieves both under these hypotheses.** Even this weak requirement of distinguishing just one nontrivial journey encounters a problem. This result concerns a uniform requirement over allowed paths. An average over a selected collection of paths is different.

## Proof

Put $\epsilon=\beta^{-1/4}$. After removing scalar phases and setting door 5 to the identity, the four other relative doors are $e^{i\epsilon Y_i}$ in the log charts. The rescaled traceless matrices have a tight joint limit with strictly positive density proportional to $e^{-P(Y)}$ on the full four-matrix space. This follows by the dominated convergence calculation in the microscopic paper. Branch choices near a scalar unitary change only the common scalar logarithm.

**Shorter than the resolution scale.** A product of $R$ returns is within $`2R\epsilon\max_i\|Y_i\|`$ in operator norm of some scalar unitary by telescoping unitaries. This one bound covers every ordering. If $R\epsilon\to0$, all distances from idle vanish in probability. Requirement 1 fails.

**At or beyond the scale.** Otherwise there is a subsequence and a fixed $s>0$ with $2\lfloor s/\epsilon\rfloor\le R$. Take $k=\lfloor s/\epsilon\rfloor$. Repeat the return through door 1 and back through 5 exactly $k$ times, and do the same for door 2. Compare the words consisting of those two groups in opposite orders. Their tallies are identical. Their distance converges in distribution to

```math
 d(e^{isY_1}e^{isY_2},\,e^{isY_2}e^{isY_1}).
```

This random variable is strictly positive almost surely. As a function of the real matrix coordinates it is real analytic. It is not identically zero. For example take small nonzero multiples of two different Pauli matrices on a common two-state subspace, with a zero block on the rest. The two products differ on that subspace, while agreeing on the remaining state forces any common phase to be one. The zero set of a nonzero real analytic function on a connected open domain has Lebesgue measure zero. See [Mityagin's proof](https://arxiv.org/abs/1512.07276). Absolute continuity then suffices. Even continuity and one open set with a positive distance would already disprove requirement 2.

Thus along this subsequence the second requirement fails. This exhausts all possible radii. The distance from idle for one repeated return also has an almost surely positive limiting variable on this scale by the same argument.

## A small observable and a test

For a fixed relative return $A=V_iV_j^\dagger$ let $D_1=d(A,I)$ and $D_2=d(A^2,I)$. At fixed rescaled matrices a trace expansion gives

```math
 D_1=\epsilon^2\,\mathrm{tr}((Y_i-Y_j)^2)/q+O_Y(\epsilon^3),\qquad
 D_2=4\epsilon^2\,\mathrm{tr}((Y_i-Y_j)^2)/q+O_Y(\epsilon^3).
```

The remainder is uniform on bounded sets. Tightness and a nonzero leading coefficient almost surely give $D_2/D_1\to4$ in probability. This predicts a ratio of **deficits** from perfect overlap on individual configurations. A printed mean rounded to two decimals cannot resolve it.

The [deterministic check](resolution.py) uses a common return door different from the fixed identity. The product limit is then $e^{is(Y_i-Y_j)}$ by the first-order product formula. At 1,024 repeats the single-return deficit is about 0.0000018 while the long return and order distances are about 0.905 and 0.735. See the [full sequence](resolution.txt). It verifies the scaling calculation on a constructed sequence. It is not an equilibrium sample.

## What the failure tells us

This is a restriction on the chosen way of forming coordinates. The reader may have to keep some information about the route, change its resources with scale, or use a different observable. A physical theory need not erase every path effect. For example, parallel transport around a loop can be observable in a curved connection. The next question is whether this model can separate a reproducible transport law from uncontrolled record loss. Calling every order effect curvature would assume the result.

[Can a better decoder fix this?](Readout.md) The extension treats uniformly stable readouts that may be calibrated to the link matrices.
