# When two recorded bits need three explanations

[Back to R100](../README.md) · [Counts](counts.json) · [Replay](check.py) · [All results](results.txt)

**A retrospective study of 600,000 Sycamore shots across three layouts.** Read a parity meter twice. Keep those two answers as the past. Ask what must cross a boundary to account for the next two answers. At the same physical coordinate **(9,3)** in three layouts, a single classical bit with a common later readout fails. In the stated error balls the minimum classical alphabet has **three labels**. A single qubit can reproduce the very same fitted tables. All three tables use one common four-outcome qubit measurement.

That last observation cuts both ways. Three labels give a precise target for modelling the record. The data leave open whether the dependence comes from changing parity, apparatus, shared conditions, or a quantum carrier. This is a way to put a lower bound on a description, before assigning physical meaning to its coordinates.

## What crossed the boundary?

Let $h$ be the first two results and $f$ the next two, each in the order 00, 01, 10, 11. A classical explanation with $r$ labels that screens off the future from the history has

```math
P(h,f)=\sum_{z=1}^r P(h,z)\,P(f\mid z).
```

This covers arbitrary noisy copying of a bit followed by a common readout, including arbitrary dependence *within* each side. It also covers a binary hidden Markov model with round-dependent transitions and emissions, cut after round two. There is no assumption of equal error rates. If a sweep setting, time drift or another part of the apparatus also reaches the later readout, its information can count towards the required record.

The Euclidean norm below measures discrepancies between frequency lists. It imposes no geometry on physical spacetime. The matrix has ordinary rank at most $r$. For the empirical table $T$ normalized to sum one, write $D_r(T)=\sqrt{\sum_{j>r}\sigma_j(T)^2}$ for the Frobenius distance to matrices of rank at most $r$. Any reordering of the same outcome cells preserves the error norm. A large $D_r$ rules out every such explanation at that tolerance. A small value alone cannot supply positive probabilities, so we construct those too.

| Layout | $D_2$ for rounds 1–4 | Three-label error | Local forecast error for six readings |
|---|---:|---:|---:|
| 000 | 0.014936 | 0.002980 | 0.086632 |
| 001 | 0.013824 | 0.003584 | 0.061983 |
| 003, reserved site check | 0.016069 | 0.004331 | 0.106843 |
| Comparison radius | 0.012500 | 0.012500 | 0.018000 |

The first two columns use all shots. The forecast uses separate fitting and scoring halves, as described below. These are norms of probability errors over whole tables. They are neither percentages nor probabilities that a theory is true.

In 000 and 001 we screened all 20 measurement qubits and all 17 consecutive four-round windows. The two crossings were at (9,3), both at rounds 1–4. The highest distance at any other site was 0.0089385. In 003 we inspected only the selected meter. Six of its 17 windows exceeded the radius. The same coordinate occurs in all three layouts, with the same immediate data neighbours (8,3) and (9,4). The effect could follow this neighbourhood. It cannot be assigned to one component from these tables.

### A reserved test, including the missed transfer

After examining 000 and 001, we fixed three checks in a [local note](Archive-plan.txt) before opening later samples. Take the first of 002 through 011 with (9,3) as a measure qubit. Expect $D_2>0.0125$ on the first four rounds, error below 0.0125 using the fixed right factor with input weights refitted, and six-reading local forecast error above 0.018. Metadata excluded 002. All three conditions held on 003. The note was private and lacks an independent timestamp. This is a reserved check in an existing archive, with shared hardware and no prospective registration.

The refit sees the whole target table. For a stronger test after opening 003, we pooled the first two fitted models, froze their conditional future distributions and supplied only the new history frequencies. Error was **0.018832**, outside the full-sample radius. Simply copying the whole 000 table scored 0.011441. Copying 001 gave 0.032973. The common three-label description survives, while the attempted forecast of its weights fails.

## Exact arithmetic for the four-reading result

**Lower bound.** In count units the radius is 2,500. Delete row 01 from the 4 by 4 count matrix to obtain $C$. For each layout, all leading principal minors of $CC^\top-2500^2 I_3$ are strictly positive by integer arithmetic. Thus every unit row direction $u$ has $`\|u^\top C\|_2>2500`$. A rank-two surrogate must have a left null vector on those three rows and hence incurs greater error. This step does not depend on floating-point singular values.

**Upper bound.** The integer matrices in [the replay](check.py) give $`Q_s=A_s B/\sum_{hf}(A_sB)_{hf}`$, with a separate nonnegative $A_s$ per layout and the shared matrix

```math
 B=\begin{pmatrix}
658&104&41&26\\
50&23&74&124\\
12&94&84&139
\end{pmatrix}.
```

The first two left factors and $B$ came from nonnegative least squares on the stacked discovery tables, rounded to integers. In 003 the code searches all active sets for each row using the frozen $B$, then rounds the left factor. Exact integer comparisons after clearing denominators show each error below the radius. Absorb row totals of $B$ into $A_s$ to read each product as a mixture. Minimality here concerns a distribution in each **four-reading** ball. It says nothing about an exact fit to every longer word.

**One qubit with the same outputs.** Normalize each row of $B$ to obtain $R$. Take three pure qubit states with Bloch $(x,z)$ coordinates $(1,0),(-3/5,4/5),(-12/13,-5/13)$. Write $S$ for the matrix with rows $(1,x,z)$. Column $f$ of $S^{-1}R$ gives the coefficients of the effect $E_f=c_f I+x_f X+z_f Z$, where $X,Z$ are Pauli matrices. The script checks $c_f>0$, $c_f^2>x_f^2+z_f^2$ and $\sum_f E_f=I$ exactly. The three states therefore give exactly the three desired distributions. Mixing the states with the classical weights reproduces each fitted table. A one-dimensional quantum system with a single common readout would give rank one. Hence the minimum compatible Hilbert dimension for this cut is two. The experiment cannot distinguish that construction from the classical mixture. This is a representation of the joint future outcome, with no inference about the internal gate sequence.

## Could mixing different preparations make the third label appear?

A setting that changes between blocks can do this in principle. We therefore ran a second, exploratory check **inside each fixed preparation**. It uses a stronger sampling assumption. Within a given layout and sweep block, suppose shots are independent with the same law. Let that law vary freely across blocks, with independent sampling between blocks and layouts. Test the null that **every block** admits its own two-label explanation of the first four readings.

In each block make three lists of shots with histories 00, 10 and 11, in file order. Take one from each list, repeatedly, stopping with the shortest list. No shot is reused. Group futures as 00, 01 and either 10 or 11. If the three futures repeat a category, score zero. Otherwise score the sign of the permutation of these three categories. Given the history lists, the expected sign equals the determinant of the three conditional future rows by expansion over permutations. Under the null it is zero, since row normalization and column merging preserve the rank bound. The two signs are therefore equiprobable conditional on a nonzero score. Disjoint triples are conditionally independent under the assumed sampling law.

| Layout | Negative | Zero | Positive |
|---|---:|---:|---:|
| 000 | 289 | 2,445 | 224 |
| 001 | 313 | 2,701 | 240 |
| 003 | 348 | 2,575 | 233 |

Of 1,647 informative triples, 950 were negative and 697 positive. The exact two-sided fair-sign tail is $4.93\times10^{-10}$. A conservative union over all triples of layouts among the first twelve, up to 20 common sites, 17 adjacent windows, four choices of omitted history and six choices of merged future pair gives $1{,}795{,}200$ tests and a bound of **0.000885**. This check was devised after all three layouts were read. The correction covers that finite family with the fixed pairing rule. It cannot account for unrestricted analyst choices. The signal counts are pooled across blocks only *after* matching distinct shots within each block.

The result from a single matching is pairing-sensitive. [Averaging over every pairing](../Matching/README.md) uses the same shots, includes a dependent-shot counterexample and tests shorter blocks.

Under these stronger assumptions, changing the preparation mix alone is inadequate. This test does not identify a specific failing block. Short-timescale drift, serial correlation and other shared conditions could break its assumptions. The aggregate rank calculation above remains a separate statement with its own sampling target.

## The same readings can make memory look much larger

Take six readings at rounds 1, 2, 10, 11, 19 and 20. First compare the first three with the last three. Next put rounds 1, 10 and 19 on one side and 2, 11 and 20 on the other. Every event and every frequency is identical. The second comparison crosses the stream three times.

| Selected readings | Minimum classical labels at a middle time cut | Lower bounds when separating alternating readings |
|---|---:|---|
| 1, 2, 10, 11, 19, 20 | 2 throughout | 6 to 8, with 8 in 36 of 40 tables |
| 1, 2, 7, 8, 13, 14, 19, 20 | 2 throughout | 6 to 14 |
| 1, 2, 5, 6, 10, 11, 15, 16, 19, 20 | 2 throughout | 5 to 19 |

Each row describes 40 meter/layout combinations in 000 and 001. A separate binary Markov chain fitted to each spaced table supplies the chronological upper bounds. The worst fitted norm was 0.006162. Rank one lies outside every ball. The interleaved lower bounds count singular-value tails above 0.0125. With six readings an eight-label upper bound also follows by transmitting the entire first side. The different chain fits need not be mutually consistent. In particular the four consecutive readings above preclude one common binary chain for all these marginals at that site.

If all readings were conditionally independent records of a single unchanging bit, **every** split would have rank at most two. That account fails across all 40 combinations. A changing bit can generate high interleaved rank using ordinary dynamics. For example, draw one fresh fair bit per adjacent pair and repeat it once. The alternating table is the identity divided by $2^k$ for $k$ pairs. A chronological cut requires at most a single bit. This is why apparent growth of the record depends so strongly on the question asked. It is also why interleaved rank alone cannot certify extra physical memory at one instant.

The experiment uses sequential readouts of reset measurement qubits in an error-correction circuit. There are no independently collected environmental fragments here. The analysis tests the static conditional-independence assumption on real records and has no power to certify objective redundancy, coherent memory or a particular microscopic noise process.

## What the local model missed

For each layout the sweep file has 200 distinct preparation patterns, each stored in a contiguous block of 1,000 shots. Use the first 500 per block for training and the remainder for scoring. The estimator sees only adjacent three-round histograms from the training half. It builds one 20-step model per meter, marginalizes all unqueried steps, then scores the three spaced distributions on the other half. The split preserves each preparation mix. It was designed after examining the overall data. It is a diagnostic, with no claim of blind validation on 000 and 001.

For positive short-range covariances let $C_{ij}$ denote covariance of the binary readings and $T_{ijk}$ their centred triple moment. For neighbours $i,j,k$ in order, estimate hidden probability $p_j$ and emission contrast $b_j$ by

$$
g=\frac{T_{ijk}}{\sqrt{C_{ij} C_{jk} C_{ik}}},\qquad
p_j=\frac{1-g/\sqrt{4+g^2}}{2},\qquad
b_j=\sqrt{\frac{C_{ij}C_{jk}}{C_{ik}p_j(1-p_j)}}.
$$

These formulas follow because the three observations are independent conditional on the middle hidden bit in this model. Conditional means are affine functions of the bit. Pair covariances are products of the two slopes and the bit variance. The triple moment is the product of three slopes times $p_j(1-p_j)(1-2p_j)$. Choose orientation for positive slopes. At the two endpoints take the observation as the latent bit itself. For each adjacent latent pair use covariance $C_{ij}/(b_i b_j)$, and between latent and observed bit use $b_j p_j(1-p_j)$. Clamp each proposed joint one-one probability for given means $p,q$ to $[\max(0,p+q-1),\min(p,q)]$. The resulting kernels are stochastic even under model mismatch. The same construction on triples *within* a scored distribution gives the separate in-sample fits in the table above.

For all three schedules the local forecasts fell inside the scoring radius for 38/40 combinations in the first two layouts. The two misses were both at (9,3). Their six-reading errors were about five and three times the scoring radius. The reserved layout also missed. A score within this broad radius does not establish that a model is calibrated. A failed forecasting algorithm by itself cannot exclude every other estimator. The direct four-read inequality is what rules out the whole two-label class under its stated assumptions.

## A finite bound with changing shots

For a given table let $Y_i$ be the one-hot indicator of a word on shot $i$ and $p_i$ its conditional expectation given the preceding shots. The target is the average of these conditional distributions along the sampled sequence. This permits drift and dependent shots. It gives a statement about the pooled, history-averaged predictive law. A separate binary model with a different readout for every setting or time can evade the bound on a **common** two-label explanation.

Here is a proof of the radius. Put $X_i=Y_i-p_i$ and $S_n=\sum_{i\le n}X_i$. Then $`\|X_i\|\le\sqrt2`$, the conditional mean is zero and the conditional second moment of its norm is at most one. For $`F(s)=\cosh(\lambda\|s\|)`$ the Hessian norm is at most $\lambda^2 F(s)$, by its radial and tangential eigenvalues and continuity at zero. Along one increment $F$ grows by at most a factor $e^{\lambda\sqrt2}$. Taylor expansion and conditional expectation therefore give

```math
\mathbb E[F(S_n)]\le\exp(n\lambda^2 e^{\lambda\sqrt2}/2),\qquad
\Pr(\|S_n/n\|\ge\epsilon)\le
2\exp\big[n(\lambda^2 e^{\lambda\sqrt2}/2-\lambda\epsilon)\big].
```

Take $\lambda=\epsilon$, with 0.0125 at 200,000 shots and 0.018 at 100,000. Cover all 20 meters in layouts 000 through 011, including unused slots in this search. Per meter allow 17 consecutive four-read tables, 15 six-read and 13 eight-read windows explored in development, and three spaced schedules, plus the three half-sample scoring tables. Repartitioning a table preserves its norm. The union bound is **0.00518635**. Independence across tables is unnecessary. This bound covers only this specified family, with fixed shot selection by archive indices and a filtration in the order used. It is not a project-wide significance level. The stratified sign calculation above has its own assumptions and multiplicity bound. The study is exploratory and the target can differ from the law of a new run. These are separate marginal confidence regions. Simultaneous coverage does not guarantee all independently fitted witnesses arise from a single process.

## Reproduce and challenge it

Run `python check.py` with Python 3.10+ and NumPy. Compare with [the complete transcript](results.txt). No network is required. For a byte-level source check use `python check.py --source /path/to/google_sycamore_repetition_code_d21.zip` or point it at the extracted `sycamore_repetition_code_d21` directory. This recomputes the counts and member SHA-256 hashes. The local replay used HTTP byte ranges, ZIP member CRC checks and the extracted members. The whole 4.9 GB archive was not downloaded or hashed.

The [data](https://doi.org/10.5281/zenodo.11403595) are from **Google Quantum AI**, *Data for “Optimization of decoder priors for accurate quantum error correction”*, v1.0.0 (2024), under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The derived [counts](counts.json) and data tables retain that attribution and licence. Changes include selecting layouts and times, splitting shots and aggregating binary words. The original [experimental paper](https://doi.org/10.1103/PhysRevLett.133.150603) studies decoding. The record tests here are our secondary analysis. For related methods see [Snyman, Fox and Bryant on rank across tree partitions](https://arxiv.org/abs/2111.14961) and [Zwiernik and Smith on binary tree moments](https://arxiv.org/abs/1004.4360).

We used the [Stim b8 format](https://github.com/quantumlib/Stim/blob/main/doc/result_formats.md#b8), with byte-aligned shots and least-significant bit first. Individual metadata and circuits give 20 meter rounds plus 21 final data readouts, despite a generic archive note referring to 21 cycles. Each measurement shot contains 421 bits. Meter order comes from the circuit's `M` lines, with positions mapped through `QUBIT_COORDS`. All 19 successive round differences for all 20 meters matched the released detector bits in each of the three measurement files. Final data readouts and decoder outputs play no role. Each count array orders words lexicographically, earliest bit most significant. Source and file indices start at zero. Reported rounds start at one.

**Next discriminating test.** In a fresh run, keep the first-four prediction fixed at (9,3), counterbalance preparation blocks and change the neighbouring pair or the assignment of the meter. Repeat with a matched reference site, preserve acquisition order and analyze fixed settings separately. If the excess follows a neighbour or disappears within settings, the common-channel interpretation changes. If it travels with the physical meter after those controls, that narrows the search for a mechanism. Distinguishing a classical mixture from a quantum realization would additionally require controlled, incompatible readouts after the same boundary.
