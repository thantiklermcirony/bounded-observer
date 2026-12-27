# A sharp comparison without a ruler

Daniel John Murray · Bounded Observer · R292 · 27 December 2026 UTC

[Guide](README.md) · [Exact calculation](compare.py) · [Tests](compare.txt) · [Additional restrictions](Bounds.md)

Two stage calibrations allow a useful comparison even when no paths are forbidden. Choose any one-to-one matching $\pi$ from the first labels to the final ones. The success event is that starting at $i$ leads to $\pi(i)$. There is no supplied geometry. Use the equal-rank, complete uniform ensembles, projective readings and common unitary stages of [the table problem](Order.md).

Let the two joint tables be $p_{ij}$ and $q_{jk}$, and define

$$
 C=\sum_{ij}\min(p_{ij},q_{j,\pi(i)}).
$$

**The best positive joint path model has success $C$. The uninterrupted unitary model has success at most $2C-C^2$. Both bounds are sharp as functions of this single number.** The coherent maximum for a particular pair of tables can be smaller. Their full information matters.

## Proof [P]

A positive path table that keeps the two marginals can send at most the displayed minimum through each middle label to the matched end. Allocate those minima first. For each middle label the remaining input and output masses have equal totals and no matched pair still has both sides positive. Couple the leftovers arbitrarily. This attains $C$.

Transport each input projector to the middle by $U$ and its matching output projector back by $`V^*`$. Call them $A_i,B_i$, each of rank $d$. Write $P_j$ for the middle questions. Set $y_i=\mathrm{Tr}(A_i B_i)/d$ and $c_i=N\sum_j\min(p_{ij},q_{j,\pi(i)})$. These are the conditional coherent success and classical overlap. Then

```math
 1-c_i=\frac{\sum_j|\mathrm{Tr}(P_j(A_i-B_i))|}{2d}
 \le\frac{\|A_i-B_i\|_1}{2d}\le\sqrt{1-y_i}.
```

The first inequality follows by taking the signed sum of the orthogonal $P_j$, an operator of norm at most one. The second follows by Cauchy–Schwarz on at most $2d$ singular values. The squared Hilbert–Schmidt norm is $2d(1-y_i)$. Thus $y_i\le2c_i-c_i^2$. Average over the starts, using the nonnegative variance of the $c_i$. This proves the result. In particular the extra success is at most $C(1-C)\le1/4$.

To attain every $C\in[0,1]$ use two labels, target the other label, and apply the same real rotation twice with squared sine $C/2$. Both calibrations change the label with probability $C/2$. The uninterrupted squared sine is $4(C/2)(1-C/2)$. For the maximum gap use a 30° amplitude rotation at each stage. Each alone changes the reading with probability one quarter. Both together change it with probability three quarters. Any one positive trajectory law preserving both short marginals can give at most one half.

## A 675-run comparison [H]

This two-label specialization is a form of the Leggett–Garg test. [Emary, Lambert and Nori](https://arxiv.org/abs/1304.5133) discuss the noninvasiveness assumptions. [Budroni and Emary](https://arxiv.org/abs/1309.3678) explain how changing the measurement instrument changes the quantum bound. The calculation here does not establish priority or distinguish this programme from conventional quantum mechanics.

On each independent run privately pick one of three pairs of times with equal probability. Use a uniform two-level preparation and the two fixed rotations. Read only the chosen pair. Score a point for equal labels on either short pair, or different labels on the long pair. Freeze the apparatus and score before testing. Make no exclusions. An unaccounted loss or dependence on the selector invalidates the ideal comparison.

A joint assignment of three binary labels satisfies at most two of these three demands. Thus a model with a single path distribution independent of which pair is read scores at most $2/3$ in expectation. The ideal rotation model scores $3/4$ on each pair. The [exact binomial search](compare.txt) gives these alternative plans.

| Bound under the path model | Fixed runs | Challenge at this many points or more | Worst false challenge | Power at 75% |
|---|---:|---:|---:|---:|
| 2/3 | 675 | 488 | 0.00095195 | 0.95097263 |
| 2/3 plus 0.01 | 858 | 623 | 0.00096895 | 0.95000471 |

These are the first integer run counts admitting a deterministic upper-tail threshold at size at most 0.001 and power at least 0.95 for this score under independent identical trials. Choose one row before collecting data. The second requires independent justification of the upward bias allowance. It assumes the same 75% alternative when quoting power.

A failure of the path model can arise from disturbance by the middle reading. A classical device allowed to learn the measurement context is a different model. No conclusion about human consciousness, observer intention or a unique underlying dynamics follows. No experiment was run.
