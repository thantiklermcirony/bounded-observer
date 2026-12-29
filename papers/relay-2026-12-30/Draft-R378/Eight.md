# One fixed readout can require eight response directions

**R378 · Written proof and finite test · 29 December 2026**

[Exact calculation](eight.py) · [Output](eight.txt)

The noisy four-site ring has two possible sign readings. Each reading alone gives a time-symmetric record. A particular combination of the two can reveal a direction of motion. A reversible mechanism can still imitate the ring along one of its histories by storing a hidden direction. How much room for that hidden information is necessary?

**Seven response dimensions are insufficient. Eight suffice for the reversible imitation.** With a justified upper bound of seven, a stationary reversible null and the specified noisy ring can be distinguished on one uninterrupted record. The design uses 11,000 blocks, each eight signs long, separated by one ignored event. The false rejection probability is below **4.538%** and the miss probability below **4.680%**. No fresh setting coins, independent blocks or measured waiting times are needed. The cost is a known response bound and a stationary typical-event start under the null.

These are model comparisons, calculated before an experiment. The eighth direction concerns a linear space of responses. A conclusion about eight classical states requires an ordinary classical Markov realization, with all persistent memory included.

## 1. What the observer can do

Each counted event has a pair of potential binary marks $(A,B)$, both even under physical reversal. Reversing a marked channel preserves its two reports. The observer can retain one sign at each event or skip both without changing the source. Every event is counted. The two masks are calibrated, and neither the timing nor the handling of the record can feed back on the source. No assumption on the reversal parity of the hidden states is needed.

**Null.** Start at a stationary typical counted event. The joint potential mark process is invariant under reversal of finite words. At the point four events into a block, consider the following fixed question about the next four events. Read $A,A,A,B$. Report the first two signs $j$ individually and the product $z$ of the last two signs. There are eight outcomes $(j,z)$. Require that the vectors of conditional probabilities of these eight outcomes, given any prior finite history of scheduled signs (unmeasured delays integrated out) of positive probability through that point, span a *common real linear space* of dimension at most seven. The space may depend on the null model. It must cover the possible histories across all blocks, not just those encountered in one run.

This condition holds for a time-homogeneous classical hidden Markov realization with at most seven states at the boundary, since the probability vector is a mixture of at most seven fixed rows. For a fixed $d$-level quantum realization, the corresponding dimension is at most $d^2$ by linearity on Hermitian matrices. Unaccounted detector memory or clock phase could enlarge the effective dimension. Seven is an input to the null, not a number that can be certified by fitting a single observed table.

**Alternative.** At each counted event the site in a four-site ring moves one position clockwise with probability $9/10$ or anticlockwise with probability $1/10$. Number sites clockwise $0,1,2,3$. At the new site the ideal $A$ signs are $(+,+,-,-)$ and the ideal $B$ signs are $(-,+,+,-)$. The chosen report is flipped independently with probability $1/10$. Steps and errors are independent from event to event. The initial site may be arbitrary. The transfer bound in Section 5 covers each starting site individually. A reading of the arrival site is a specification of the alternative's forward rates. Under reversal, paired channels must retain their marks, even if that means reporting a departure site in the reversed branch.

## 2. The experiment and its two tables

Read the same eight-event mask in every block.

| Position | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|
| Reader | B | A | A | A | A | A | A | B |
| Use in forward table | — | — | $i_1$ | $i_2$ | $j_1$ | $j_2$ | $z_1$ | $z_2$ |

Skip one event between successive blocks. Stop after $9N-1=98{,}999$ events for $N=11{,}000$. Keep all $88{,}000$ scheduled readings. For a block of eight reported signs $w$ set
$$
 i=(w_3,w_4),\qquad j=(w_5,w_6),\qquad z=w_7w_8 .
$$
Use sign-pair order $++,+-,-+,--$ and column order $(j,+)$ followed by $(j,-)$. Count each cell $(i,j,z)$ and divide by **the total number of blocks**. This is a $4\times8$ joint frequency table $\widehat M_+$. Apply the identical rule to each block in reverse order, including reversal of the order within each pair, giving $\widehat M_-$. Thus the product in the second table is $w_2w_1$. Stack the two tables into $\widehat M$ with eight rows.

The mask is a palindrome. The reversal of the entire retained schedule, including skipped events, is the same schedule. Reversing the order of blocks does not change the counts. Consequently **under the null**, $\widehat M_+$ and $\widehat M_-$ have the same law. They use the same observations and need not be independent. The argument does not require that the observer can run the device backwards.

## 3. Why the prediction has rank eight

Write $P$ for the ring transition matrix and $M_a(x,y)=P_{xy}\Pr(A=a\mid y)$ for an $A$ report. With $u$ uniform on the four sites and $i=(a,b),j=(d,e)$, let

```math
 H_{ij}=uM_aM_bM_dM_e\mathbf1,\qquad
 H=10^{-6}\begin{pmatrix}
 27684&46116&46116&130084\\
 46116&27684&130084&46116\\
 46116&130084&27684&46116\\
 130084&46116&46116&27684
 \end{pmatrix}.
```

This is the stationary probability table of the four central $A$ signs. The same table applies in reverse. Reflection $x\mapsto 1-x\bmod 4$ preserves $A$ while reversing the stationary walk.

Let $k=(4/5)^3=64/125$. For consecutive ideal reports in order $AB$ the product is the sign of the step between them, with clockwise positive. In order $BA$ the product is the negative of that step sign. Each reporting error has sign mean $4/5$ and the step sign has the same mean. Thus the conditional mean of the last $AB$ product is $k$, independent of the central readings. The first $BA$ product has conditional mean $-k$ given those readings at stationarity. Indeed, with uniform starting site the site after step two is uniform independently of the first two step directions. The subsequent motion and the central report errors are fresh. This is why the two products serve different purposes.

Adding and subtracting the two groups of columns of the stationary prediction gives the block rows $[H,kH]$ and $[H,-kH]$. In the original probability coordinates the prediction is

```math
 M_*=\begin{pmatrix}
 \frac{1+k}{2} H&\frac{1-k}{2}H\\
 \frac{1-k}{2} H&\frac{1+k}{2}H
 \end{pmatrix}.
```

Every row sums to $1/4$. For a matrix use $`\|\cdot\|_\infty`$ for its maximum absolute row sum. For vectors it is the maximum absolute entry. Rational inversion gives

```math
 \|H^{-1}\|_\infty=31529/2048,\qquad
 \mu=\frac{1}{\|M_*^{-1}\|_\infty}
   =\frac{k}{\|H^{-1}\|_\infty}
   =\frac{131072}{3941125}.
```

The second equality follows by inverting the symmetric two-by-two sign matrix with eigenvalues $1,k$. Its inverse has absolute row sum $1/k$. Thus every real $f$ of maximum norm one satisfies $`\|M_*f\|_\infty\ge\mu`$.

The alternative itself uses only four sites. Its *reversed table* comes from retrospectively reordering the record. A reversible explanation must allow both orientations using one common forward response space. That is where the additional four dimensions enter.

## 4. Decision and proof of false rejection control

Set $R=107/5000$ and $c=3/125$. For each of the eight rows $a$ let $\widehat p_a=\sum_j\widehat M_{aj}$, using $j$ here to index all eight columns. **Reject the null if and only if every row satisfies**

```math
 \sum_j|\widehat M_{aj}-(M_*)_{aj}|+c(\widehat p_a-1/4)\le R . \tag{1}
```

The second term compensates for variation in the number of blocks with each prefix. Fix the horizon, mask, constants and decision in advance.

For any one null model, choose a nonzero vector $f$ orthogonal to all its conditional eight-outcome rows and normalize it to maximum norm one. Such a vector exists by the dimension assumption. Fix a row $a$ of $`M_*`$ where $`|(M_*f)_a|\ge\mu`$ and choose the sign of $f$ so this component is positive. These choices are for the proof and depend on the null model alone. No optimization on the observed record is involved.

First suppose the chosen row has forward orientation and prefix $i$. Let $I_\ell$ indicate that block $\ell$ has prefix $i$. At the middle of the block $I_\ell$ is known. For the suffix outcome $J_\ell=(j,z)$, put $Y_\ell=I_\ell f(J_\ell)$. The conditional mean of $Y_\ell$ given the observed past through the midpoint is zero by construction. When $I_\ell=1$ its conditional range has width at most two. Otherwise it is identically zero. Conditional Hoeffding and iteration in chronological order therefore give

```math
 \mathbb E\exp\!\left(\lambda\sum_{\ell=1}^N Y_\ell-
       \frac{\lambda^2}{2}\sum_{\ell=1}^N I_\ell\right)\le1.
```

The same calculation applies to any designated forward row. For a row in the reversed table the event and scalar statistic for that row have the law of the corresponding forward ones by Section 2. No conditioning on a future observation is used.

When (1) holds the chosen empirical row must satisfy

```math
 (\widehat M f)_a\ge\mu-R+c(\widehat p_a-1/4).
```

The row statistic is $\sum Y_\ell/N$ and its row sum is $\sum I_\ell/N$, or the identical formulas evaluated in reversed order. Take $\lambda=2c$ to cancel the random row count in the exponential. Markov's inequality gives
$$
 \Pr_{\rm null}(\text{reject})\le
 \exp[-2Nc(\mu-R-c/4)]<0.045377 .
$$
This holds for each null with its own fixed witness. No search penalty over unknown directions is needed because the decision demands all row constraints simultaneously. In particular, an observed large empirical rank by itself is **not** the proof. The proof bounds fluctuations of a scalar statistic that must be centered in the true forward process.

## 5. An exact upper bound on missing the noisy ring

Failure of (1) on row $a$ implies failure of a signed linear inequality for some $`v\in\{-1,1\}^8`$, since the maximum of $v\cdot x$ over these vectors is $\sum_j|x_j|$. For a physical block $w$ in its original time order, compute the chosen orientation's prefix and suffix. Give it value

```math
 g(w)=1_{\{\text{prefix matches row }a\}}\,(v_{\text{suffix}}+c),\qquad
 h=v\cdot(M_*)_{a,\cdot}+R+c/4 .
```

Failure means $\sum_\ell g(w_\ell)>Nh$ for at least one of the $8\cdot256$ choices. This formulation treats the reversed table as a second function of the actual observations.

For each possible eight-sign word $w$, form the four-by-four matrix $K_w$ by multiplying the eight corresponding marked transition matrices in chronological order and then **one** ordinary step $P$. Its entries are joint probabilities of the signs and the final site given the initial site. Thus $\sum_wK_w=P^9$. A last unobserved step can be appended to the last block because it integrates to one. The nine-step stride changes site parity, and the calculation retains the entire hidden transition, including period two. It never assumes that an ignored step restores stationarity.

For $t=2/25$ put
$$
 L_{a,v}=\sum_w K_w e^{t(g(w)-h)}.
$$
For each initial site $x$, the row sum $`(L_{a,v}^N\mathbf1)_x`$ is the exponential moment of $t\sum_\ell(g(w_\ell)-h)$. By Markov and a union bound,

```math
 \Pr_{\rm ring}(\text{miss})\le
 \sum_{a,v}\max_x (L_{a,v}^{N}\mathbf1)_x < 0.046791 .
```

This covers any starting distribution. The stationary table in Section 3 sets the target of the test. It is not a claim that every conditional table equals it.

The [script](eight.py) enumerates all 256 sign words, computes both oriented tables from the same kernels, verifies the displayed matrices and inverses and bounds all 2,048 transfer powers. Each exponential argument has modulus at most one. The degree-12 Taylor sum plus $3|x|^{13}/13!$ is an upper bound on $e^x$ in this interval. Each positive exponential, weighted matrix entry and ensuing matrix product is rounded **upward** on an integer grid of denominator $10^{26}$. Matrix entries are nonnegative, so repeated squaring preserves the upper bounds. The sum of the upper numerators is $4679001445774467231976062$. The null bound uses the reciprocal of a positive Taylor lower sum for the exponential of the positive exponent. All decision comparisons use integers or fractions, with decimal displays only.

## 6. Why eight is an actual escape

Take a fair hidden choice between the stationary ring and its stationary reversed copy. Each copy has four sites. In the reversed branch the marked transition matrices are transposes of the forward ones because the stationary site law is uniform. For joint potential readings use the transposed joint-mark kernels. Reversal exchanges the two branches, keeping each event report unchanged. Neither branch changes during the run. This eight-state mechanism is reversible under the specified involution. Its tests can use the same passive readings and event timings.

The two branches' stationary forward tables, stacked together, equal $`M_*`$. All eight independent rows occur as subnormalized mixtures of the site responses in the two branches. There is a direct check of rank using observed pasts alone. At the first midpoint condition on $i$ and $s=w_1w_2$. Within either branch, the end products depend on disjoint steps and disjoint errors and are independent of the central four readings by the uniform-site argument. Their means are $(-k,k)$ in one branch and $(k,-k)$ in the other. The central table is $H$ in both, with row sums $1/4$. Averaging over the branch conditional on $s$ gives
$$
 \Pr(j,z=t\mid i,s)=4H_{ij}\frac{1-stk^2}{2}.
$$
The two-by-two sign matrix has eigenvalues $1,-k^2$ and $H$ has rank four. These eight conditional rows have rank eight. Each is an average of rows conditioned on the full sign history, which must therefore also span eight directions.

As a separate check, a bound of seven for this schedule would contradict the test. With probability one half a run is entirely in the forward branch. The rejection probability is therefore at least half the ring's power, exceeding $0.4766$. This contradicts the upper bound for dimension seven. Consequently the observed conditional responses also span all eight directions. This conclusion concerns the full ensemble of possible histories. A single forward history need never visit the other copy.

The proof needs the stationary typical-event start for the reversible null. Selecting a favorable orientation, conditioning on a rare observed prefix before beginning the run, or changing a mask in response to signs can defeat the reversal symmetry of the schedule. The result does not certify the hidden dimension from data, prove that any given laboratory has even channels, or exclude every reversible mechanism. It replaces independent preparation by a different physical premise and exhibits the exact dimension at which that particular protection fails.

Run `python -B eight.py` using Python 3.10 or newer. This is a written proof with a reproducible arithmetic certificate. No laboratory data or Lean verification of this theorem is claimed.
