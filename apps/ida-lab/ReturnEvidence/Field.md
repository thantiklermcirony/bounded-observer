# What can we learn without anyone’s private diary?

[Return cue study](README.md) · [Exact rational arithmetic](field.py) · [Results](field.txt) · [Lean inequalities](ReturnChoice.lean)

When work was interrupted unexpectedly, one group wrote where they stopped, how to resume and what might be difficult. The comparison group received no special instruction. Across four days, did people who made plans report **both** less lingering attention to the old task and less exhaustion?

[Van Zoonen and Scharp (2025)](https://doi.org/10.1037/str0000362) assigned 58 employees. Fifty returned diaries, 25 per arm. The [authors’ manuscript, Table 2](https://www.researchgate.net/publication/392348289_Managing_daily_work_intrusions_An_intervention_to_reduce_attention_residue_and_exhaustion) gives correlations above the diagonal for averages across days. Use the intervention as the positive group. The listed correlations with the two outcomes are −0.84 and −0.82, and the outcomes correlate at 0.91.

**Conditional inference from those three rounded numbers.** Form all 625 comparisons of a planner and a control. At least **431** must favour the planner on both reported outcomes, provided the entries are ordinary equally weighted Pearson correlations of the 50 person averages, with that group coding and rounding to the nearest hundredth. Even counting every pair involving somebody missing as a failure leaves at least 431 out of at most 841 possible pairs. The true pairing table was unavailable. Different coding, latent correlations or a reporting error could invalidate this calculation.

The same person appears in 25 comparisons. These are dependent comparisons, and 431 is a lower bound on pairs, **never** a count of people helped, a probability of individual benefit or a confidence limit. A planner who ranks well could personally have done even better without planning. The study concerned sudden interruptions and explicitly excluded planned breaks. Its end-of-day responses cannot measure relief during a chosen pause.

## Derivation

Choose independently and uniformly one control and one planner from the observed groups. Standardize each outcome using the entire 50 with population divisor 50. Let $X,Y$ be the control minus planner differences in the two standardized scores. Let $x,y$ be the magnitudes of the two negative correlations, $r$ the outcome correlation, $s=x+y$ and $d=x-y$. Code the groups as $-1,+1$. The arm means of the first standardized outcome are then $x,-x$, and likewise for the second. The average within-arm covariance is $r-xy$.

Write $A=(X+Y)/2$ and $B=(X-Y)/2$. For an independent draw from each arm, the covariance matrix of the differences is twice the average within-arm covariance. Hence

$$
E A=s,\qquad E B=d,\qquad
E(A-c)^2=1+r+s^2/2-2cs+c^2,\qquad E B^2=1-r+d^2/2 .
$$

Strict improvement on both requires $A>|B|$. Set $c=43/20$ and $Q=13(A-c)^2+37B^2$. On any failed pair including ties, $c\le|A-c|+|B|$. Weighted Cauchy–Schwarz gives $481c^2\le50Q$. The constants are a convenient choice made after seeing the table. They need only satisfy the inequality.

Rounding gives $1.65\le s\le1.67$, $|d|\le0.03$, $r\ge0.905$. In $E Q$ the coefficient of $r$ is negative. The expression decreases with $s$ over this interval. Thus $E Q\le13(0.79375)+37(0.09545)=13.8504$. If $f$ out of 625 comparisons fail, summing the witness gives

$$
481c^2 f\le625\cdot50\cdot13.8504,\qquad f<195.
$$

There must be at least 431 favourable pairs. Among 58 people no split produces more than $29^2=841$ cross-group pairs. Enlarging the correlation uncertainty to 0.02 weakens the bound to 410 and loses the majority guarantee for that larger roster.

## A reporting issue worth keeping visible

The article also discusses greater exhaustion using a positive adjusted coefficient of 1.57 in Table 3. This is a conditional model with an interaction and attention residue among its regressors. It cannot be read as an unadjusted group difference. Table 2 points in the other direction under the stated coding. The manuscript gives different standard errors for the −1.42 coefficient in prose and table. We would seek coding confirmation and simple group means before relying on these figures for a new study. The result above uses Table 2 alone.

[Lean](ReturnChoice.lean) checks the pointwise witness, the scalar rounding bound, the integer implication and the maximum number of roster comparisons. The interpretation, moment calculation and summation over pairs are written steps. No private diaries were accessed.
