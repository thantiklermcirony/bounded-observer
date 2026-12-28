# How much early error can the test tolerate?

**R328 · A prospective exclusion rule for the [source-access model](Source.md)**

Use the same conserved source, controlled ticks and age schedule. In a fresh launch read only the age, displayed prefix and actual source at one duration. Let $e_t$ be the joint probability of wrong age or incorrect prefix at position $t$ and put $E=\sum_t e_t$. The probabilities must describe the same preparation. Include losses in the error accounting. We need no intermediate measurement of the actual run.

Let $T=\sum_j n_j 2^{m+c_j}$ and $s=\max(0,1-4E)$. Write $d_2$ for binary relative entropy in bits, with the usual continuous limits. For $s>1/T$,

$$
\Delta\ge d_2(s\Vert1/T).
$$

Otherwise this test gives zero. At zero error this recovers the sharp entropy bound. In the six-bit schedule, a total error allowance of 0.02 across all 42 durations leaves **10.078796 bits** as the lower bound for complete blocking. An independent ten-bit upper bound would exclude that rival. The allowance is on the sum of all error probabilities, not a two percent error rate per duration.

## A virtual decoder

This is an inequality on density matrices. The decoder in its proof may require backward evolution. A person inside the apparatus need only estimate the specified end-of-run errors and justify the resource budget. An operational claim about implementing the decoder would need additional controls.

Choose a position $t$ at age $j$ with probability $2^{m+c_j}/T$ per position, independent of the launch. Evolve to that position. The decoder receives the age $j$ and accessible subword $a$. It must report the offset within the age and **every** blocked bit. On the first query it must also pass a check of the age and accessible prefix. The source itself is kept for grading. The decoder acts only on $B$ after receiving the allowed side information. Dephasing the source is harmless, since only basis values are used.

Here is a decision tree. For a set of possible positions with extremes $`u<v`$, there are two different ages at distance $v-u$. Choose such positions $i,i+v-u$ within the word. The one query at relative displacement $i-u$ is in range for every candidate, and splits the extremes. Partition by the predicted age and repeat. No relative displacement need occur twice along a branch. Repeating it would not split the candidates that survived its first use. The [word proof](Ledger.lean) formalizes existence of such a common test.

For each query, use the same age projector conjugated by a power of $V_a$. Include the first age and accessible-prefix check at relative displacement zero. At the final age read the complete prefix, even if that query comes early in the tree. If no such query has yet occurred, query the last position once the offset is known. Store the blocked letters of that answer. Group any unnecessary outcomes. Along a true branch, the corresponding projectors include the correct single-time events and inspect each position at most once.

The chance of leaving that true branch is at most four times the sum of the individual error probabilities, by the [projective union bound](https://arxiv.org/abs/1410.5688). Apply the bound separately to each conditional source value and true position. Average afterwards. The resulting decoder succeeds with probability at least $s$. The code in [phase.py](phase.py) tests the underlying phase trees and the noncommuting projection estimate.

## Why the uniform comparison is so small

Under the uniform state the source and the rest are independent even after evolution. For given $a,j$, let $P_{j,u}$ be the projector of the first check, with $u$ the accessible prefix of $a$. The effects of all correct guesses for different offsets and blocked strings sum to at most $P_{j,u}$. This follows because they are distinct leaves of a single measurement that must first pass that check.

There are $2^{K-m-c_j}$ accessible extensions per prefix. Sum the uniform success probabilities with the chosen position weights. For this paragraph $b=\dim B$.

```math
P_{\rm ref}\le
\frac{1}{2^K b T}\sum_{j,u}
  2^{m+c_j}2^{K-m-c_j}\mathrm{tr}\,P_{j,u}
\le\frac1T.
```

On both the real launch and the reference, the random choice, evolution, decoder and grading implement the same binary channel. Relative entropy cannot increase through it. The uniform reference turns the input relative entropy into $\Delta$, and binary divergence is monotone in the required directions above $1/T$. This proves the exclusion rule. The argument allows arbitrary correlations in the true launch. It needs a stationary **uniform** comparator on the full counted product space.

## A finite trial design

For an exact zero-error observation table with $N$ independent trials per duration, the probability of seeing that table of successes is at most $\exp(-N E)$ for a device with true total error $E$. Use the one-sided 95% upper allowance $-\ln(0.05)/N$ on seeing zero errors, otherwise abstain under this simple rule. At $N=150$ this is below 0.02. The six-bit test would require 6,300 trials. This is a hypothetical design with perfectly calibrated measurements. Systematic error and uncertainty in an independent budget require additional allowances. Reusing a common hidden memory can violate the independence assumption.

**Limits.** Rejection excludes the stated blocked model and resource budget together. A false budget, an uncounted channel, timing correlations or measurement bias can cause rejection. A pass does not identify a causal path. A randomized source change would be a valuable separate test.
