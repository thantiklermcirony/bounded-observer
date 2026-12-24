# Recovering the order of a circuit from shuffled records

[R101](../README.md) · [Code](check.py) · [Results](results.txt) · [Sufficient statistics for replay](moments.npz) · [Source and hashes](source.json) · [Earlier archive study](../../R100/Evidence/README.md)

**A secondary analysis of Google Quantum AI's Sycamore repetition experiment.** Remove every field label from a shot and shuffle all 421 columns, mixing the final readouts with the earlier ones. Leave the same shuffle in place for all shots of a layout. Can a reader recover who met whom, the sequence of readings and which contact happened first?

For each of 13 layouts, the revised algorithm recovered a canonical address for **all 421 fields**. The addresses specify a place on a chain and a round, with the direction of the chain set by the two gate layers. We verified the assignments against the experiment's published circuit lists. The last six layouts were scored after fixing the revised rule. The initial rule made four timing errors there. A separate test shows that the simple independent-error model used to motivate the algorithm misses a substantial correlation.

We gave the algorithm a family of experiments. It looks for repeated binary parity measurements on a path, a last readout of the data, and two consecutive layers of disjoint contacts. It was given no coordinates, gate lists, event labels, bit preparations or detector tables to fit. It does know which bits came from one shot, how the two signs are encoded and that field identities persist between shots. **The reconstructed geometry is the intended contact path through a device.** Many different embeddings in space give the same answers. The scores do not determine spatial dimension, physical distances, quantum coherence or a fundamental law of propagation.

## What was tested

We used 200,000 shots per layout. Fit with the first 500 out of each consecutive 1,000, leaving the other 500 to measure a predicted time asymmetry. This is a within-archive split. The circuit comparisons use the intended gate and measurement lists as external answers. Row sampling and the six later layouts give different checks.

| Test | All 13 layouts | Later six, 007–012 |
|---|---:|---:|
| Repeated tracks and singletons, correct partitions | 13/13 | 6/6 |
| Correct contacts from a pair-only baseline given the true terminal fields | 507/520 | 234/240 |
| Correct contacts from inferred triples | 520/520 | 240/240 |
| Wrong temporal assignments using strongest pair product | 48/5,200 | 20/2,400 |
| Wrong temporal assignments using all earlier comparisons | 14/5,200 | 4/2,400 |
| Wrong temporal assignments with the revised local comparison | **0/5,200** | **0/2,400** |
| Correct layer order from an individual neighbour vote on fit rows | 239/247 | 111/114 |
| Correct layer order from the whole path on fit rows | 13/13 | 6/6 |
| Correct layer order from the whole path on held rows | 13/13 | 6/6 |

The individual held votes were 237/247 and 109/114. The 40 contact assignments in a layout share one global orientation decision. They are not 40 independent orientation tests. The 13 layouts are drawn from the same apparatus.

**Design history.** We explored layout 000, including its full records. Layouts 001 and 003 had already been used in [R100](../../R100/Evidence/README.md). We wrote the [initial plan](Plan.txt) before computing any other reconstruction. Across 000 through 006 some late events were interchanged by that rule, although their strongest-pair order was correct. We wrote a [revision](Revision.txt) and [validation plan](Validation.txt) before scoring 007 and 008, and extended the test to 009–012. These local notes have no independent timestamp. The additional check of the model's reverse lag below was introduced after examining the lag means. This is a retrospective method-development study, with no public preregistration.

## The reconstruction

All sign averages below are empirical within one fit set, $+1$ for zero and $-1$ for one. No sample centering is used for the initial pair and triple moments.

**1. Find the tracks.** Connect two fields when the absolute mean of their product exceeds $1/4$. Take connected components. Every layout gave twenty components of size twenty plus twenty-one singletons. This threshold came from layout 000. The algorithm would stop on a different partition.

**2. Find the contact graph.** In each repeated track try every one of its fields with every unordered pair of distinct singletons. Choose the triple with greatest absolute mean product. Call the repeated field the terminal event and the two singletons its contacts. The resulting graph has data vertices at the singletons and one edge per meter. In all 13 cases it was a connected path. We check the degrees and traverse it. A baseline with privileged knowledge of the true terminal fields and singleton set selects the two largest absolute pair moments per terminal field. The preparation ensemble can carry useful pair associations in these data. The baseline still lost 13 contacts.

**3. Reconstruct the time coordinate.** Start each track at its terminal event and walk backwards. At position $t=18,\ldots,1$, where the terminal position is 19, let $b$ be the event already assigned at $t+1$. Let $a$ range over unassigned fields in the track. Keep candidates with $\langle ab\rangle\ge1/4$, falling back to the largest mean if necessary. Give the final unassigned field position zero. We compare three rules.

* The pilot uses the largest $\langle ab\rangle$.
* The first correction uses $H=\sum_j(\sum_{p\in R_j}p)^2$, where $R_j$ is the set of all still unassigned signs on neighbouring track $j$ before the simultaneous step.
* The revision uses only $`H=\sum_j S^{\rm pilot}_{j,t-1} S^{\rm pilot}_{j,t}`$ for its neighbouring tracks.

Both corrections minimize

$$
\frac{\langle abH\rangle}{\langle ab\rangle}
=\langle H\rangle+\frac{\mathrm{Cov}(ab,H)}{\langle ab\rangle}.
$$

A candidate too far in the past spans a change that an earlier neighbour also saw. A true predecessor avoids that extra overlap. The pilot is used only to choose nearby comparisons for the revision. Computing all provisional paths first avoids using the eventual answer to pick those comparisons.

**4. Recover the direction of the gate layers.** Traverse the path from either end. For consecutive meters $i,i+1$ define changes $D_{i,t}=S_{i,t}S_{i,t+1}$. Score the traversal by averaging over 19 pairs and 18 times,

```math
A=\mathrm{mean}_{i,t}\big[
\mathrm{Cov}(D_{i+1,t+1},D_{i,t})-
\mathrm{Cov}(D_{i+1,t},D_{i,t+1})\big].
```

Positive score means the second meter visited their common data bit first. The same bit changed between visits, so the first meter can see the change one round sooner. Reverse the traversal if the score is negative. Each interior vertex has one contact in each gate layer. Given the layer of one contact, the layers must alternate along the entire path. This explains how some incorrect local votes can coexist with exact overall recovery.

The circuit scorer reads the actual measurement order and both controlled-Z layers in all twenty rounds. It uses the secret-to-the-estimator permutation to convert those lists to expected shuffled indices. It orders the 21 data vertices from the endpoint visited first, inserts the twenty incident tracks in path order and compares the complete list of 421 indices. The checked identity is about intrinsic addresses. Physical device names are absent until scoring.

## A sufficient mathematical model

This is a deliberately simple classical model of recorded signs. Its predictions can be wrong even where the mapping procedure works.

Let a data sign at vertex $j$ before the first layer of round $t$ be $X_{j,t}$. Use independent fair initial signs. Let $V_{j,t}$ be a random sign change between the two layers, and $U_{j,t}$ the change between the second and the next first layer. Write $E_{i,t}$ and $F_j$ for independent meter and final read errors. All elementary change and error signs are independent across sites, times and types, independent of the initial signs, with positive means. For meter $i$ between vertices $i$ and $i+1$ and final index $T$,

$$
X_{j,t+1}=X_{j,t}V_{j,t}U_{j,t},\quad
S_{i,t}=X_{i,t}X_{i+1,t}V_{i+1,t}E_{i,t},\quad
Y_j=X_{j,T}V_{j,T}F_j.
$$

The path, recurrent parity checks and two layers enter as hypotheses. The archive's selected preparation patterns need not be independent fair signs. The following statements describe the population moments of the specified model.

**Track and contact lemma.** Every pair of distinct fields outside a common repeated track has zero raw product mean, since some initial fair sign occurs only once. The same argument shows $\mathbb E[S_{i,t}Y_jY_k]=0$ for distinct $j,k$ unless they are exactly the two contacts. Suppose adjacent repeated moments exceed $1/4$, and the correct triple moment is strongest at $T$. The graph and terminal assignments then follow uniquely. The second condition holds, for example, for constant meter reliability and strictly imperfect inter-round persistence. Earlier triples include the residual switches through the terminal layer. In this model raw second moments alone can lose every contact while parity triples recover them.

**Ordering lemma.** Suppose the pilot on every neighbour gives the actual order except for a possible swap of the first two. Suppose each shared $U$ has mean strictly below one. Then the revised comparison uniquely orders each track in the population at every backward step. Indeed, for products $A,B$ of independent signs, cancel repeated factors first. If their means are nonzero,

$$
\frac{\mathbb E[AB]}{\mathbb E[A]}=\mathbb E[B]
\prod_{z\in A\cap B}\mathbb E[z]^{-2}.
$$

Use $A=S_{i,a}S_{i,t+1}$ with $a\le t$ and $B$ the neighbour's pilot change from $t-1$ to $t$. Moving the candidate earlier than the true predecessor keeps every common data switch of the true interval and adds at least the shared $U_{j,t-1}$. It changes meter errors, but these are private to each track. The neighbour interval still includes that switch even if the first two pilot events were reversed. Every summand in the ratio therefore increases strictly. The true candidate passes the cutoff, giving the claim by backward induction. This lemma requires the stated pilot condition. The empirical score is computed whether or not the model holds.

**Orientation lemma.** The left input to $D_{i,t}$ contributes $V_{i,t}U_{i,t}$ and the right contributes $U_{i+1,t}V_{i+1,t+1}$. The first lag product in $A$ shares $V_{i+1,t+1}$, the second shares nothing. The product identity gives positive forward covariance if that switch has mean below one, and zero reverse covariance. Thus the expected direction is strict if at least one shared internal switch is genuinely variable. With no changes between layers there is no such direction signal in this model.

## A data-set stability guarantee

The [output](results.txt) reports the weakest edge of a maximum-weight spanning tree within any track, the largest off-track absolute pair product and the certified number of replaceable fit shots. For $r$ arbitrarily replaced rows in a fit sample of $N=100{,}000$, every fixed sign product mean moves by at most $2r/N$. Let $w$ denote the weakest tree edge, $c$ the strongest unwanted pair and $g$ the smallest winning triple margin. The same partition and contacts, including the terminal event, are forced whenever

```math
2r/N<\min(w-1/4,1/4-c),\qquad 4r/N<g .
```

All tree links then remain connected, no external pair crosses threshold and no winning triple can be overtaken. Integer comparisons in the replay give at least **1,159 arbitrary row replacements per layout**, or at least 1,614 over the later six considered separately. This certifies stability of the spatial reconstruction against edits of the observed table. It does not certify time order or performance on a different experiment.

## A held prediction and a failed explanation

After fitting the local rule, use the orientation chosen on fit rows. In the other 100,000 rows the mean forward minus reverse covariance was positive for every layout. For a separate check within each 1,000-shot block, pair consecutive held shots $a,b$. Replace each covariance of two changes $G,H$ by $(G_a-G_b)(H_a-H_b)/2$ and take the same oriented average. For independent identically distributed shots in a pair this is unbiased for the covariance. It avoids subtracting means taken from different preparations.

Call the paired contrast $Z$, bounded between $-4$ and $4$. Conditional on the fit, if the 50,000 pairs are independent and their average expected contrast is nonpositive, the nonnegative statistic

$$
E=\prod_{\rm pairs}(1+Z/4)
$$

has expectation at most one. Factorize the expectation and use $1+x\le e^x$. Thus the probability of reaching a fixed threshold $c>0$ is at most $1/c$ by Markov's inequality. Dependence of sites or times **in the same shot** needs no independence assumption. Dependence across acquisition pairs or leakage between fit and held rows can invalidate the test. See [Vovk and Wang](https://arxiv.org/abs/1912.06116) on e-values.

The smallest $\log_{10} E$ for the paired direction test was 16.52 across all layouts and 17.47 among 007–012. These are conditional checks of a signed moment, not probabilities for the truth of a theory. The layout-000 development used all shots, and the numbers supply no correction for exploratory choices. We do not multiply evidence across layouts.

**The forward direction won, yet the independent-switch explanation failed a second check.** The orientation lemma also predicts zero reverse covariance. The observed paired reverse covariance averaged 0.00837–0.01104 across the separate layouts. Applying the same statistic to the paired reverse term alone, with the same divisor four, gives $\log_{10}E$ above 44 in every layout. This second diagnostic is exploratory, with the same sampling caveats. Under those conditions the model misses a strong shared component. For example, correlated read errors can affect both lags. This analysis does not identify the cause.

## What observations cannot settle

With $V=1$ throughout, two opposite schedules on the same path give the very same observations for each input and inter-round flip sequence. [The code](check.py) checks all 64 choices in a three-data-bit two-round instance. Inserting a sign flip on the shared data bit strictly between the layers changes opposite meter outcomes under the two schedules. A randomized additional pulse, with suitably timed controls, would test this directly. That intervention has not been run here.

There is a broader ambiguity even with nonzero lag. A shared source can draw a whole transcript from the joint law and distribute its entries to separate local memories. It reproduces every passive statistic without the inferred direct contacts. Its resource requirements differ. An independent internal perturbation cannot affect the prewritten answers if no communication is allowed. This is why circuit agreement is a useful reconstruction benchmark but cannot establish causal influence on its own.

## Reproduction, related work and credit

Run `python -B check.py` with Python 3.10+ and NumPy, with assertions on. Compare with [results.txt](results.txt). The [compressed integer aggregates](moments.npz) hold the shuffled pair matrix C, triple sums V, candidate comparison sums W and H, sign-change sums, adjacent lag products, paired histograms and the separate circuit answer table. The stored candidate moments follow the stated backward procedures. They support replay of those decisions. A different estimator may require the raw shots.

For a complete check use `python -B check.py --source PATH` with the original zip or its extracted sycamore_repetition_code_d21 directory. This re-extracts every statistic directly from the measurement records and verifies [member digests](source.json). The fit receives a permuted array, with the permutation generated separately for each layout from seed 101000 plus layout index. Individual fields retain their signs. The extractor reads the circuit for scoring after fitting. A raw replay uses substantially more RAM than the packaged calculation.

The original [Google Quantum AI archive](https://zenodo.org/records/11403595), *Data for “Optimization of decoder priors for accurate quantum error correction”*, v1.0.0 (2024), and the derived data here carry [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Changes include selecting layouts, unpacking and permuting bits, splitting records, computing moments and extracting scoring labels. The local source check used selected zip members with CRC verification and saved SHA-256 hashes. It did not fetch the entire archive. The [Stim b8 specification](https://github.com/quantumlib/Stim/blob/main/doc/result_formats.md#b8) gives least-significant-bit-first order. There are 421 fields per 53-byte shot with three padding bits. The actual circuit lists contain 20 rounds of 20 measurements followed by 21 data readings.

[Sivak, Newman and Klimov](https://arxiv.org/abs/2406.02700) study decoder priors. Related work includes [Google Quantum AI on repeated error correction](https://doi.org/10.1038/s41586-021-03588-y) and [Takou and Brown on estimating decoding graphs](https://arxiv.org/abs/2504.20212). Here we recover the specific field assignments and intended contact order after hiding even the temporal and final-field labels. No priority claim is made. The analytic steps and empirical replay in this chapter are separate from the project's Lean proofs.
