# What was checked

**R493 · [Guide](README.md) · [Names](comparator.json) · [Questions](Questions.in) · [Comparison](compare.py) · [Replay](verify.py)**

Eight named statements in [Curve](Curve.lean) compiled with Lean warnings treated as errors. The [reports](Curve-log.txt) list propext, Classical.choice and Quot.sound. Both con-leche and con-ron accepted all eight exported answers. con-leche caught a negative control replacing $1-5u$ by $1-6u$ in the attained square.

To relate the proofs to [the paper](Qubit.md), use the following algebraic version of its concavity step. For pair $i$ put $x_i=2t_i-t_i^2$ and let $y_i$ denote the half-angle contribution $\sqrt{\kappa_i}\sin s_i/2$. Then $y_i^2=x_i-x_i^2/\kappa_i$. At gap one take weights $a,b=2zw_1,2zw_2$ summing to at most one. Denote the corresponding unnormalized weighted sums by bars.

* **variance**, **arc** and **cost** give $\bar y^2\le\bar x-5\bar x^2/4$ and $\bar x\le2\bar t-\bar t^2$ with those weights.
* **cap**, **before** and **envelope** give the plateau bound and the upper contrast square below it, from the scalar inputs to the preceding step, $0\le D\le\bar y$ and $\bar t\le 2e$.
* **single** checks the polynomial inequality used to compare the alternative one-pair gaps. **maximum** gives the exact attained contrast square from the trigonometric identities and the cost of the construction.

The channel reduction, the list of gaps, the saturation argument, the extensions to conditional states and the choice of angles are written proofs. The machine statements do not formalize quantum dynamics. Question templates are isolated from the proofs.

Synthetic calculations check the constructed matrices at 1,516 budgets, 1,344 other isometries with optimized invariant readouts, 1,604 conditional laws and 10,001 rational comparisons of the two envelopes, with numerical score inversions. The interactive page was exercised at 6,004 slider settings across four widths. These checks are separate from a measurement or independent review.
