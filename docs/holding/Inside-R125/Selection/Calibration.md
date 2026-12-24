[All studies](../../README.md) · [Original source](../../../../papers/records-2026-12-25/Inside-R125/Selection/Calibration.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#holding)

# What the detector data can identify

[Selection theorem](README.md) · [Reproduction](../../../../papers/records-2026-12-25/Inside-R125/Selection/check.py) · [Numerical transcript](../../../../papers/records-2026-12-25/Inside-R125/Selection/check.txt)

Two inverse questions need to be distinguished. What input bit does a detector actually respond to? What sharp questions could a reader answer sufficiently well? A detector calibrated at 99% on its own most responsive axis can still answer several slightly different questions. The bounds below quantify both effects. They apply to the same balanced qubit tests as in the main paper.

## 1. A sharp classification for installed binary decoders

Fix one binary decoder per separate register, with outcomes $`s_i\in\{-1,+1\}`$. On an input with Bloch vector $x$ the mean response has the form
$$
 \mathbb E[s_i\mid x]=b_i+a_i\cdot x .
$$
The vector $a_i$ is directly observable by taking half the difference of the two means on each of three antipodal preparation pairs. The balanced contrast for target $n$ is $a_i\cdot n$ with signed labels. Its maximum is $`\|a_i\|`$, attained on the normalized vector if nonzero. The offset $b_i$ cancels. Positivity requires $`|b_i|+\|a_i\|\le1`$. The same calibration can be made by correlation with a trusted reference Pauli triple on half a maximally entangled input, transposing the reference observables in the preparation basis.

For simultaneous output strings $s$ let $\pi_s$ be their observed probabilities at maximally mixed input. The **exact feasibility test** for the observed $\pi$ and $a_i$ is the existence of vectors $v_s\in\mathbb R^3$ satisfying

```math
 \boxed{\quad \|v_s\|\le\pi_s,\qquad \sum_s v_s=0,\qquad
            a_i=\sum_s s_i v_s .\quad} \tag{1}
```

One must also have $\pi_s\ge0$, $\sum_s\pi_s=1$ and $b_i=\sum_s\pi_s s_i$ if the biases are supplied. Necessity follows by writing the joint qubit effects as $G_s=\pi_s I+v_s\cdot\sigma$. Conversely these are positive and sum to the identity. Measure them and write each component $s_i$ into its own register. Thus this test is exact even if the original registers were arbitrarily large quantum systems.

For any vector weights $h_i$ put $g_s=\sum_i s_i h_i$. The largest compatible weighted calibration at fixed $\pi$ is

```math
 \max\sum_i h_i\cdot a_i=\min_y\sum_s\pi_s\|g_s-y\| . \tag{2}
```

For the upper bound subtract $y$ from every $g_s$ and use (1). At a minimizing weighted geometric median $y$, choose $`v_s=\pi_s(g_s-y)/\|g_s-y\|`$ when $g_s\ne y$. The norm of their sum is at most the total weight at $g_s=y$. Otherwise moving a short distance along that sum decreases the objective, by its directional derivative. The coincident terms can therefore cancel that sum without violating their norm bounds. This attains the upper bound. The criterion can include partially trusted calibrations by retaining the corresponding constraints in (1).

If the joint output law is unconstrained, (2) becomes

```math
 \max\sum_i h_i\cdot a_i=\max_{s}\left\|\sum_i s_i h_i\right\| . \tag{3}
```

Use $y=0$ for the bound. For attainment measure the axis of a maximizing signed sum and give each reader the result multiplied by the corresponding sign. A zero maximum is trivial. Thus **the full set of response vectors with unrestricted biases and output law is the convex hull of copied-axis designs**. The two compact convex sets have identical support functions. Random mixtures can be necessary. This is a calibrated-response statement for one installed decoder per output. Alternative noncommuting decoders on the same local register cannot be treated as additional simultaneous answers.

These calculations are related to [compatibility of binary qubit measurements](https://arxiv.org/abs/2407.07711), [approximate joint qubit measurements](https://arxiv.org/abs/0706.1415) and [discrimination with post-measurement information](https://arxiv.org/abs/1804.09693). Their use here is to separate the statistical questions and to retain observed joint frequencies as possible constraints.

## 2. How close must actual detector axes be?

For two installed detectors let $a,b$ be their response vectors and $t=\mathbb E[s_1s_2\mid x=0]$. The outcomes that agree have total probability $(1+t)/2$. Grouping them and the disagreements separately in (1) gives

```math
 \|a+b\|\le1+t,\qquad \|a-b\|\le1-t. \tag{4}
```

These are also sufficient when the detectors can be unbiased. Choose effects

```math
 G_{s,r}=\tfrac14\{(1+sr t)I+(s a+r b)\cdot\sigma\}.
```

At nonzero specified biases use (1) instead. Eliminating $t$ gives the familiar two-vector compatibility test $`\|a+b\|+\|a-b\|\le2`$. For $`\|a\|,\|b\|\le1`$ this is equivalent by squaring to

```math
 \|a\|^2+\|b\|^2\le1+(a\cdot b)^2.
```

If both vectors are nonzero and make acute line angle $\theta$, then

```math
 \sin\theta\le
 \frac{\sqrt{(1-\|a\|^2)(1-\|b\|^2)}}{\|a\|\|b\|}.
```

It is tight whenever the right side is at most one. At 99% reliability on their respective best axes both norms are at least 0.98 and the lines differ by at most **2.363136 degrees**. This is much tighter than the ambiguity of two requested test axes at the same reliability.

## 3. Unknown local basis and one trusted anchor

Suppose only one detector is calibrated. A data-driven direction $`u=\widehat a/\|\widehat a\|`$ is obtained from its fitted nonzero vector. If $`\|\widehat a-a\|\le\delta`$, then $`a\cdot u\ge\|\widehat a\|-\delta`$. Flip the other detector's sign if needed to ensure $t\ge0$. Equation (4) gives

```math
 b\cdot u\ge\|\widehat a\|-\delta+t-1.
```

The sharp guaranteed **absolute** contrast at exact calibration is $`\max(0,\|a\|+|t|-1)`$. For the positive case choose collinear $b$ with this magnitude toward $a$ after relabeling. When zero is allowed choose $b=0$. Both designs satisfy (4). A perfect anchor makes $b=t a$ exact in the original signs. It calibrates a whole network from one input axis using only pair correlations on the maximally mixed input.

As an example, suppose the anchor has fitted norm 0.99 with vector uncertainty at most 0.01, and lower bounds on all the sign-adjusted correlations with it are 0.98. Every other tested detector then reads the same fitted axis with contrast at least 0.96, or 98% balanced success. These are hypothetical margins, not sample estimates. They need simultaneous confidence guarantees if inferred from finite samples. Reusing data to choose signs or maximize a test direction requires coverage for the whole choice procedure.

**No anchor and no controlled input variation.** For any observed output state on the maximally mixed input, the channel that discards the input and prepares exactly that fixed output has the same statistics for every local or joint detector at that input. Every calibrated contrast can nevertheless be zero. Even perfect agreement among a million readers can arise from an input-independent common random bit. A hidden rotation of all input axes is another ambiguity. There is no inference of a specific physical input axis from consensus alone.

## 4. Exact reliability tradeoffs for designated readers

Assign one question $n_i$ to each of $m$ disjoint readers. At any reliabilities the required contrasts $c_i\ge0$ are attainable together if and only if for every set of nonnegative weights $\lambda_i$,

```math
 \boxed{\quad\sum_i\lambda_i c_i\le
 \max_s\left\|\sum_i\lambda_i s_i n_i\right\| .\quad} \tag{5}
```

Apply (3) with $h_i=\lambda_i n_i$. For sufficiency separate the compact convex achievable score set from the target plus the nonnegative orthant if disjoint. The separating functional must be nonnegative on that orthant, contradicting (5). This is an exact test for lower guarantees. Deliberately adding answer noise can reduce any one positive score.

For two readers with projective angle $\theta\in[0,\pi/2]$ and requested contrasts $a,b\in[0,1]$ the criterion is
$$
 \theta\le\arccos a+\arccos b.
$$
The forward construction uses the intersection of the two spherical caps after orienting the axes acutely. Conversely write $\alpha=\arccos a$, $\beta=\arccos b$. If $\theta>\alpha+\beta$, taking weights $\sin\beta,\sin\alpha$ makes the right side of (5) strictly smaller than $\sin(\alpha+\beta)$, the left side. When one sine vanishes use a small positive increase to the corresponding angle that still leaves their sum below $\theta$. This proves necessity including endpoints. For equal demands the optimal common success is $(1+\cos(\theta/2))/2$.

**Three can disagree even when every pair passes.** Take planar lines at $0,60,120$ degrees. Any two can reach common success $0.9330127\ldots$. All three together reach at most $5/6$, since the largest signed sum has length two. Equality is attained by choosing one line uniformly, measuring it and answering each requested question according to the sign of its projection onto that line. Every contrast is $(1+1/2+1/2)/3=2/3$. This needs randomized settings internally and can be copied to arbitrarily many readers. The stronger high-score [selection theorem](README.md) addresses the different case of at least two recipients per question, including incompatible later choices.

## 5. Assumption failures with identifiable consequences

* **Leakage of the question.** A writer told the axis can measure that axis and copy its bit perfectly. This beats the universal bound without needing any advance knowledge of the actual sign. It uses a channel indexed by the question. A preparation-correlated register carrying the hidden question can have the same effect.
* **Overlapping access.** Two claimed readers given the same unmeasured qubit on alternative trials can each pass every test perfectly. Those are not two disjoint records of one run.
* **Selective retention.** Choose $X$ or $Z$ uniformly, measure and copy both the setting and result. Keep only the matching trials for each requested direction. The retained records are perfect for both axes. Assigning fair answers to the missing half gives 75% success on the full sample.
* **Correlated failures.** The correlated isometry in section 5 of the main paper has arbitrarily many readable records with a common error. Treating them as independent exaggerates reliability and the loss of coherence.

A fixed entangled apparatus initially independent of the source is permitted throughout. The crucial restriction is that every calibrated input goes through one and the same channel to the stated set of outputs. When the inferred lower bounds are inconsistent with (1) or (5), the contradiction concerns that entire measurement model. It cannot identify which assumption failed by itself.

## 6. An error budget for an actual audit

Fix the candidate questions, decoder choices, sign conventions and eligibility sets before validation. In each validation trial draw the sign fairly, include every outcome and score $+1$ on success or $-1$ on failure. For $J$ predetermined contrast claims with $N$ independent fresh trials each, the simultaneous one-sided lower bounds at confidence at least $1-\alpha$ are
$$
 c_j\ge \widehat c_j-\sqrt{2\log(J/\alpha)/N}.
$$
Indeed the second derivative of the log moment-generating function is a tilted variance, at most one for a variable in $[-1,1]$. Center, integrate twice and apply the exponential Markov inequality to obtain the upper-tail bound $\exp(-N e^2/2)$, then sum over claims. Separate claims scored on the same trials need no independence from one another. A two-sided audit uses $2J$ in the logarithm. For the three coordinate estimates of an anchor this gives Euclidean uncertainty at most $\sqrt3$ times the simultaneous coordinate error. Model drift, shared failures between trials and choices made after looking at validation outcomes need their own treatment.

If the actual writing channel for each test is within full diamond norm $\delta$ of a common channel, any success probability changes by at most $\delta/2$. Subtract $\delta$ from each contrast lower bound before using the selection theorem. Apply the threshold after all corrections. For example take the six validation lines in [the replay](../../../../papers/records-2026-12-25/Inside-R125/Selection/check.py), with an achievable common contrast of 0.91. If the simultaneous lower bounds on both copies of every question were instead 0.92, then the common-channel model could only survive if the allowed contrast shift were at least 0.01. Their fitted margin is $0.91/0.92<1$ before that correction. This is a hypothetical inconsistency test.

For a different error model suppose at most a fraction $\beta<1$ of trials per claim are arbitrary successes and the rest use one fixed channel, with the contamination drawn independently of the source sign. A measured contrast lower bound $c$ then implies clean contrast at least $(c-\beta)/(1-\beta)$. The same hypothetical six-line demand requires $\beta\ge(0.92-0.91)/(1-0.91)=1/9$. This stronger number uses the specified mixture assumption. It does not apply to unrestricted setting dependence.
