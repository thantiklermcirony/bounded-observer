# The missing observation in a two-copy experiment

**R579 · A raw Bell-SWAP comparison that can be replayed**  
[Reader](paired.py) · [Mathematical checks](paircheck.py) · [Results](paircheck.txt) · [Lean certificate](PairCounts.lean) · [Log](PairCounts-log.txt) · [Cost comparison](BellCost.md)

## The smallest example worth keeping

Suppose two experiments each produce 64 binary returns. The first has 40 positives and the second 28. With the fixed decision below, the same marginal histograms permit evidence **129.746** and **0.1302** at the endpoint. One exceeds the threshold of 100 and the other falls far below it. Which occurred depends on **which observations came together**. For this test one additional integer resolves the ambiguity.

The comparison grew out of Agent 3's simulated BO-QVC proposal. The result applies to one contrast of two specified recorded signs. A raw signal can be produced by many mechanisms. This procedure cannot certify the underlying state, a device, calibration, subsequent behavior or communications security.

## 1. Declare the comparison before measuring

Each arm implements a two-copy joint measurement on four corresponding pairs. For the supplied 8-bit layout, give an outcome sign $-1$ if an odd number of adjacent bit pairs read 11 and $+1$ otherwise. The sign is invariant under reversing the order of the two bits within any pair. Other layouts need independent verification. The experimental round consists of a vacuum-arm sign $X$ and a precursor-arm sign $Y$. Predefine the pairing. Collect all attempted pairs and handle losses by a stated rule. The reader here requires complete pairs and abstains on declared missing observations.

The one-sided null is

$$
 \mathbb E[X_t-Y_t\mid\mathcal F_{t-1}]\le0
$$

for every step, given the history through the previous complete pair. A protocol with arbitrary dependence across pairs is allowed if this inequality holds. It is stronger than a bound on the final average. Drifting equipment with all vacuum runs first can produce a false physical interpretation. Interleaving, randomized order, logged pairing and prior controls on carry-over matter. A null about raw readout must be justified separately from any null about quantum states.

Fix $0\le\gamma<1$ before observing outcomes and use

$$
 E_t=\prod_{j=1}^t(1+\gamma(X_j-Y_j)/2).
$$

The conditional mean of each positive factor is at most one. The nonnegative process starts at one. Stop at the first crossing of 100 or a finite horizon. Conditional expectation bounds expected stopped value by one, so crossing probability is at most 0.01. Increase the horizon to get the same bound without a predetermined stopping time. This is a specialization of the established [betting approach to bounded observations](https://arxiv.org/abs/2010.09686). We do not claim the underlying statistical inequality as a discovery.

## 2. Exact information cost

Write $N,k,l$ for block size and the number of positive signs in the two arms. Let $z$ count double positives, so $p=k-z$ and $q=l-z$ count favorable and unfavorable disagreements. The contribution to the process is

$$
 (1+\gamma)^p(1-\gamma)^q,\qquad
 \max(0,k+l-N)\le z\le\min(k,l).
$$

Every integer in that interval is attainable. The four cells are $z,k-z,l-z,N-k-l+z$. The product is minimized at the smallest possible $z$. Increasing $z$ by one divides the product by $1-\gamma^2$. Thus the **sharp lower evidence** given both histograms is obtained by the largest possible number of disagreements. This conclusion uses no independence assumption. [The Lean proof](PairCounts.lean) verifies the finite table argument, the extremum and two expectation steps. The pathwise reasoning and the limit above are written arguments.

Knowing $m=p+q$ fixes both counts,

$$
 p=(m+k-l)/2,\qquad q=(m-k+l)/2.
$$

For the implemented $\gamma=1/2$, the evidence is exactly $3^p/2^m$. The reader compares integers to determine crossings. In the opening example $m=12$ gives $p=12$ while $m=60$ gives $p=36$. Counting the disagreeing pairs recovers the exact endpoint. For nonzero $\gamma$ every distinct feasible $m$ gives a distinct value. An exact summary must distinguish $\min(k,l)-\max(0,k+l-N)+1$ possibilities in the worst case for those marginals. This many symbols are sufficient and necessary. No per-pair record needs to be shared to recompute this one endpoint if the summary is trusted.

**Checking during acquisition.** Keep the order of blocks. At each completed block, multiply its exact contribution or its sharp lower bound if the disagreement count was lost. That product is at most the true process at that endpoint for every compatible sequence. Thus crossing by the lower bound is contained in crossing by the original process. No assertion that the lower bound itself is a supermartingale is needed. If endpoint factors happened to decrease later, an earlier threshold crossing still counts. Missing within-block order cannot recover an earlier crossing inside that block.

Merging blocks can reduce the guaranteed evidence. Write $z_j=\max(0,k_j+l_j-N_j)$ and $`z_*=\max(0,\sum_j(k_j+l_j-N_j))`$. The pooled lower bound equals the product of the separate lower bounds multiplied by $`(1-\gamma^2)^{\sum z_j-z_*}\le1`$. A finite observer controls exactly how much of this evidence is recoverable by choosing what to record.

## 3. Replay and protocol

The [two recorded](ibm_heron_observations.json) [simulation streams](quantinuum_observations.json) were generated with [the native Aer script](observe.py) using the archived vacuum and precursor circuits, 2,048 shots per arm per style, separate fixed seeds and groups of 16. Pairing is by shot index. The simulator is ideal and the runs are generated separately. The script stores the two raw histograms and the disagreement count per block. Read the [native transcript](observe.txt), [first report](ibm_heron_decision.json) or [second report](quantinuum_decision.json).

~~~text
python -B paired.py ibm_heron_observations.json
python -B paired.py quantinuum_observations.json
python -B paircheck.py
python -B observe.py
~~~

The first observed threshold crossings were at 96 and 80 pairs. These are two specific simulations. The [matched cost calculation](BellCost.md) gives the power and expected cost under the chosen model. Each stream is a separate comparison. Reporting success if either crosses needs an adjusted threshold, for instance 200 for each of two tests with a shared 1% budget. The current reader always evaluates one stream at 100.

The input examples define the format. The source label may be local-simulation or external-observations. The pairing, ordered-block and inclusion flags are **declarations**. A JSON file alone cannot establish their truth. Use independent acquisition logs, retain the planned experiment and record which outcomes were actually observed. The optional disagree field can be omitted from any block. The reader uses maximal discordance there. Unknown or malformed observations should remain inconclusive. A result that fails to cross cannot certify absence of a difference.

The [checks](paircheck.txt) cover all 91,389 binary tables through 36 pairs, conditional null schedules, missing and mixed disagreement counts, parity checks, a crossing followed by a reversal, and both example reports. They provide exact arithmetic controls for the decision. They cannot validate physical preparation, the conditional null itself, unobserved side effects or hardware execution.
