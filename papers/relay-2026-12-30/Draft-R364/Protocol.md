# One recording, two questions

**R364 · Operational assumptions and proof · Local research draft**

[Guide](README.md) · [Interaction](Interaction.md) · [Numbers](trial.txt) · [Scorer](trial.py)

## The contract

Labels 0, 1, 2, 3 mean bit pairs 00, 01, 10, 11. Fix the label meanings, source boundary and test before one launch.

* Count all memory able to affect later outputs in the tested complex dimension, at most eight. An isolated clock and one-way record are allowed. Exclude any hidden schedule, time-varying input, relabelling or feedback.
* Read a fixed sharp partition $P_a$. Between readings apply one fixed unitary $U$. Retain the projected state with the usual normalization. The initial state can be arbitrary or mixed. The test uses no uniform reference state, random settings, independent copies or resets.
* Preserve all 105 labels. Never restart at an attractive segment. The first nine must be a rotation of A = 00112233 or B = 01123221 followed by its initial letter. Otherwise report inconclusive. The 16 possibilities are disjoint. Count a failed edge at $t=8,\ldots,103$ if either endpoint differs from the periodic word at its assigned position.
* Predeclare **exact** (zero failed edges) or **tolerant** (at most two). A failed test leaves the source unclassified. A pass proposes the rank list $(2,2,2,2)$ for A or $(1,3,3,1)$ for B. A weaker decision reports only whether the two bits can occupy separate tensor factors.

Each bit separately splits eight directions into four and four in both lists. Two nontrivial local bits require joint ranks that are products of left and right ranks. Conversely a positive two by two integer table with zero determinant admits such a factorization by dividing a row by its gcd and identifying orthonormal bases. Thus A admits a split and B excludes one. [R363](../Draft-R363/Boundaries.md) treats the case with more controls.

## The direct route from the founding law

Take an associative collection of histories with identity and reversal and the programme's [exchange positivity law](https://github.com/thantiklermcirony/bounded-observer/blob/15f96dfe326a6c7d63c5ea7a9b3cbd4dfca117fe/papers/one-law-2026-12-17/formal/InsideKernel/Law.lean) for the complex return weight $W$. Write $`L(x)=\mathrm{Re}\, W(x^*x)`$. A one-copy test gives nonnegativity. In the two-copy test send $`x,y^*`$ through the identity and the swapped pairing with coefficients $1,-1$. Expanding and using invariance under moving the start of a return gives

$$
0\le 2L(x)L(y)-2L(xy).
$$

[Exchange.lean](Exchange.lean) derives this directly in the history algebra. Supply a sharp resolution $`p_a^*p_a=p_a`$ with $\sum_a L(p_a g)=L(g)$ for every history $g$, and a tick $`u^*u=1`$. The law gives integral widths $m_a=L(p_a)$ whose sum is $`\mathrm{Re}\,W(1)`$. For $p_a g=g$ the available transition weights satisfy

$$
C_{ab}=L(p_b u p_a),\qquad
\sum_b C_{ab}=m_a,\qquad
L(p_b u g)\le C_{ab}L(g).
$$

To predict data **add** the operational assumption that conditional probabilities on reachable histories are $L(p_b u g)/L(g)$, with the usual chain rule. Zero-weight branches cannot survive. In a finite matrix realization use the unnormalized trace and an initial square root of a density matrix. The bound also follows for arbitrary supported density matrices from $\rho\le P_a$, with $C_{ab}=\mathrm{Tr}(P_b U P_a U^\dagger)$. [Cycle.lean](Cycle.lean) covers a more general block instrument with mixed preparations. The final Lean result in Exchange assumes a chain inequality for survival probabilities. The identification with actual readings is a written argument.

Both words have eight distinct cyclic ordered pairs. In a lap each label $a$ with $n_a$ visits asks for $n_a$ different outgoing edges. Their conditional probabilities sum to at most $m_a$, even though the histories differ. Their product is at most $(m_a/n_a)^{n_a}$ by AM–GM. All remaining factors are at most one. A wrong table of total width at most eight must have a deficit somewhere. For $n_a=1,2,3$ the deficit caps are $0,1/4,8/27$ respectively. Thus the chance of exact confirmation with a wrong table given any qualifying training record is at most

$$
(8/27)^{12}<458/10^9 .
$$

This bounds the frequency of a false report under a fixed model. It gives no posterior probability that the model is true after a pass. Weighting disjoint training branches by their probabilities gives the same unconditional bound. No independence between laps is used. Repeated searches and discarded launches invalidate the one-attempt guarantee. Without the size bound the argument only tests the componentwise lower bounds $m_a\ge n_a$.

## What if two edges fail?

For a fixed deficient label with $n$ occurrences per lap, consider its $N=12n$ scheduled edges. Success requires both endpoints correct. Conditional on the past through the first endpoint, the chance of success is zero if it is wrong and otherwise bounded by the capacity for that edge. This keeps the argument valid after earlier errors.

Allow a separately justified fixed increase $\epsilon$ in each probability cap, uniformly over all pasts. This is a robustness premise about the recorded process. A general instrument or recording fault need not satisfy it. The capped probabilities average at most $p=(n-1)/n+\epsilon$. A tolerant pass requires at least $N-2$ successes among these edges. For the total $Z$ and $z\ge1$, conditioning successively and applying AM–GM to the resulting factors gives $\mathbb E z^Z\le(1-p+pz)^N$. Set $t=1-2/N$. For $`0<p<t`$ Markov's inequality at $z=t(1-p)/(p(1-t))$ gives

$$
\Pr(Z\ge N-2)\le (p/t)^{N-2}((1-p)/(1-t))^2 .
$$

At $p=0$ the probability vanishes. For $p\ge t$ use one. The bounds below take the worst of the three possible deficits. [Exact fractions](trial.txt) are provided.

| Extra probability per edge | Upper bound on tolerant false table report |
|---|---:|
| 0 | 0.000259 |
| 0.01 | 0.000405 |
| 0.05 | 0.002188 |

For the weaker split decision, the [two-sided budget analysis](Adversary.md) gives an exact-test common bound $(4/27)^{12}$ attained on an incompatible model. For the tolerant split decision with the specified unitary and perfect logging, all bad edges must be in one lap or two adjacent laps. The same clean-lap argument as in [the interaction test](Interaction.md) gives $12(4/27)^{11}+11(4/27)^{10}<6.51\cdot10^{-8}$. These tighter bounds do not include the extra drift allowance.

**Power.** The perfect shift of the [reader model](Reader.md) always passes, for any input. If independent transcription errors occur with probability 0.001 per symbol, the chance of no error or a single error outside training exceeds 0.98679. This lower bound on power for the ideal source does not give a false-report guarantee for corrupted records. Many other sources with exactly the proposed ranks will never train. This is a test for special ordered records, with a different purpose from [reference sampling](../Sampling-R363/Sampling.md).

## What can break it?

A time-dependent controller can print either word on a four-state memory. A larger source can contain a perfectly isolated unused direction. A single extra direction can change A from compatible to incompatible. Four extra directions suffice and are necessary to make B compatible by addition alone. These changes leave all tested records from the original subspace unchanged. Even a full-rank input can give the hidden subspace arbitrarily little weight. One may mix a faithful state into an original preparation with weight $\delta$, altering the probability of any event on the entire tape by at most $\delta$.

Repeated observations as witnesses of memory dimension have extensive precedents. [Vieira and Budroni](https://arxiv.org/abs/2104.02467) study repeated binary measurements. [Vieira and colleagues](https://arxiv.org/abs/2305.19175) study environmental memory. Here the joint label ranks, compatible tensor divisions and least interaction across those divisions are the targets. Evidence about a particular laboratory requires a separate audit of dimension, intervention, stability and the recording boundary.
