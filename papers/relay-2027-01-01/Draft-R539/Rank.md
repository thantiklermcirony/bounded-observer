# What a reader's answers reveal about its memory

**Daniel John Murray · Bounded Observer R539 · Main theorem on paper**  
[Physical reader](Stream.md) · [Computations](rank.py) · [Checks](rank.txt) · [Formal components](Cut.lean) · [Counting lemmas](Center.lean)

An observer cannot usually open a second observer to count its internal states. It can vary the past, ask different questions of the future and count how many independent changes appear in the answers. In one exactly solvable problem this count gives the same performance curve as a bound on the energy differences the reader can carry. The first derivation needs no proposed energy spectrum for the reader.

## 1. The decision

Use $n=2m\ge 2$ identical two-level records, labelled by their position in an arrival sequence. Put $N=2^n$, $|x|=\sum_i x_i$ for a binary word and $\bar x=1-x$ for its complement. The equally likely inputs are

$$
 \rho_\pm=N^{-1}\left(I\pm\sum_{|x|=m}|x\rangle\langle\bar x|\right).
$$

Their construction and restrictions to proper subsets appear in [Stream](Stream.md). Each can be made by correlated phase preparations of product states. Every proper subset looks maximally mixed. Guess the sign with a single yes or no.

### Observable table

Prepare equal-amplitude local probes $(|0\rangle+e^{i\theta_j}|1\rangle)/\sqrt2$. Record both outcome probabilities. The table is calibrated on independently variable probe settings, not only on the two test states. We require a consistent linear response over those preparations. In matrix language let $F_+,F_-\ge0$ sum to $I$, and put $D=F_+-F_-$. Their signed difference on probes is

$$
 f(\theta)=N^{-1}\sum_{x,y}D_{yx}e^{i(x-y)\cdot\theta}.
$$

Assume common phase invariance of the decision probabilities. There is no assumption here that the reader carries a prescribed energy ladder. The characters with nonzero total index vanish under this invariance. The local indices are $-1,0,1$. Three equally spaced phases per position recover the entire coefficient array by finite Fourier inversion. This interpolation uses the stated bandwidth. The continuous common-shift premise can also be checked on the interpolated coefficients. Invariance under a third-turn shift alone would not suffice.

For a cut after position $t$, form the matrix of probabilities with earlier settings indexing rows and later settings **and the answer** indexing columns. The complex rank is unchanged by invertible Fourier transforms on the settings and by replacing the two answers with their sum and difference. Define $R$ as the largest such rank over interior cuts. The sum always contributes the constant response. This is an operational rank, related to [observable operator models](https://doi.org/10.1162/089976600300015411). It need not equal the dimension of any physical realization. A reader using only a $d$-dimensional quantum memory across a cut has rank at most $d^2$ there by linear factorization through its matrix space. Include classical routing states in that space if they influence later decisions.

### What is used from the One Law?

The [One Law representation](https://github.com/thantiklermcirony/bounded-observer/blob/main/papers/one-law-2026-12-17/formal/InsideKernel/Law.lean) applies to a compositional system with reversal and complex weights. Let paths $a_x,b_x$ denote the two outcomes. Assume the calibration

```math
 W(a_x a_y^*)+W(b_x b_y^*)=\mathbf 1[x=y].
```

Then the two Gram arrays are positive by the trace representation and their sum is the identity. Put their difference at entry $yx$ of $D$. In particular $|D_{yx}|\le1$. [Cut.signed](Cut.lean) derives this bound from the law and just the two diagonal budgets. Conversely any such finite pair of effects can be represented with path matrices having a single nonzero column given by the corresponding square-root columns, with ordinary trace weight.

The binary slots, calibrated path splitting, coherent phase probes, their composition and common-shift symmetry are extra premises. The rank calculation can be done directly from the table and coefficient bound. No spatial coordinates or background metric are used.

## 2. Sharp rank theorem

Let $A_W(n)$ count length-$`n`$ walks with steps $\pm1$ from zero back to zero, staying in $[-W,W]$ throughout. For $W\le0$ use zero at positive $n$.

**Theorem.** Among the above tables with every cut of rank at most $R\ge1$, the maximum equal-prior success is

$$
 \boxed{P_R(n)=\frac12+\frac{A_{R-2}(n)}{2N}.}
$$

The optimum can also be obtained by a sequential physical reader with memory energy span $R-2$ for $R\ge2$. The two constraints are different. Individual readers satisfying one need not satisfy the other.

**First reduction.** Direct substitution gives

```math
 P-\tfrac12=\frac1{2N}\sum_{|x|=m}\mathrm{Re}\,D_{\bar x,x}.
```

For each such word, the probe frequency $2x-1$ occurs exactly once in the expansion, so its coefficient is $D_{\bar x,x}/N$. Keep words with nonzero coefficient. The set is complement-symmetric by reality. At cut $t$, every earlier mode of total index $d$ couples only to later modes of total $-d$. In particular, different live prefix sums $d_t=\sum_{i\le t}(2x_i-1)$ select nonzero rows with disjoint signed-column supports. All those rows vanish on the answer-sum columns because their earlier frequencies have no zero entries. A constant row is independent of them. Consequently at most $K=R-1$ different heights can be alive at each cut. The heights can change with the cut and need not be consecutive.

If $K<2$, the first step already precludes a surviving word. Otherwise the question becomes purely one of counting. How many returning walks can pass through arbitrary symmetric sets of at most $K$ heights at each time?

## 3. Why a centered band wins

Let $h=\lfloor K/2\rfloor$. At each odd time only $h$ positive odd sites can be live. Count all paths through the permitted sets, thereby possibly adding words. By symmetry the negative sites have the same counts. Let $z_j$ be the count at positive site $2j-1$, using zeros for absent sites. Write $S_l$ for the sum of the $l$ largest counts, with $S_0=0$ and $S_{h+1}=S_h$.

Advance two steps, from one odd time to the next. Before any deletions the folded transition on positive sites has first row $(3,1,0,\ldots)$ and all subsequent rows given by $(1,2,1)$ around the diagonal. The 3 includes the path through zero from the reflected source. Every row and column sums to four. Deleting forbidden intermediate or destination sites only lowers entries. The coefficient from positive site $i$ to positive site $j$ equivalently counts continuations from $i$ to either sign of $j$ by reflection.

Choose any $l\le h$ positive destinations with $l\ge1$. Their total equals $\sum_i w_i z_i$ with $0\le w_i\le4$ and $\sum_i w_i\le4l$. Among any $l$ source sites, the sum of their weights is at most $4l-\delta_l$, where

```math
 \delta_l=\begin{cases}2 & l=h,\ K=2h,\\1&\text{otherwise}.\end{cases}
```

For the loss of one, even in the unrestricted walk those sources reach themselves and one site beyond their maximum. At least one continuation is missing from the chosen destinations. For the loss of two take the $h$ sources and their reflections. These $2h$ odd sites have at least $2h+1$ distinct one-step neighbors, by shifting the set down one and adding the point above the maximum. An intermediate set of size $2h$ misses at least one. By symmetry some positive source loses an intermediate neighbor, possibly zero. Both continuations through that neighbor are lost.

Write $u_l=S_l-S_{l-1}$, $u_{h+1}=0$. Among the largest $l$ entries at least $\delta_l$ units of weight are missing. Moving missing weight outside these entries can gain at most $u_{l+1}$ per unit while losing at least $u_l$. More explicitly, if the lost weight is $a$, the outside weight is at most $a$. Hence

```math
 S'_l\le 4S_l-\delta_l(u_l-u_{l+1})
 =\delta_l S_{l-1}+(4-2\delta_l)S_l+\delta_l S_{l+1}.
```

The [formal transfer and induction](Center.lean) check this last inequality from the weight hypotheses and the propagation of bounds.

**Equality.** Keep exactly the symmetric band $|d|\le K-1$. At odd times the positive counts decrease weakly away from the center. At the first odd time they are $(1,0,\ldots)$. For $h\ge2$, the next vector starts with $3z_1+z_2$, has interior terms $z_{i-1}+2z_i+z_{i+1}$, and ends with $z_{h-1}+(3-\delta_h)z_h$. These formulas preserve nonnegativity and decreasing order by subtraction of successive entries. For $h=1$ the sole term is $(4-\delta_1)z_1$. Summing the first $l$ entries gives equality in the recurrence. All recurrence coefficients are nonnegative, so induction bounds every $S_l$ for every schedule by the centered value. The final return count is twice the largest possible count at positive site one. The centered band achieves this. This proves the counting bound even for changing, disconnected sets of allowed heights.

## 4. A reader attaining the rank limit

Let $T_W$ exchange each admitted balanced word with its complement and vanish on every other word. Use $F_\pm=(I\pm T_W)/2$. These are positive, sum to the identity and commute with the total excitation. They contribute one per admitted word in the success formula.

At any cut, the signed Fourier table splits into at most one outer product per live height. For a fixed height, admission is the conjunction of a valid earlier path ending there and a valid continuation from there to zero. All allowed coefficients have the same weight. The possible heights have one parity in $[-W,W]$, so there are at most $W+1$ of them. The constant answer sum adds one. This proves the required rank bound. The [physical realization](Stream.md) already reads the relative sign on successful returns. For this particular table split the remaining outcomes fairly instead of always reporting a fixed sign.

**Examples.** For eight records the unrestricted optimum uses 70 paths. With $R=3,4,5,6$ the counts are $16,54,68,70$. Thus the first two ceilings are 53.125% and 60.546875%, and the last is 63.671875%. Full performance at $n=2m$ needs exactly $m+2$ ranks because a returning walk reaches height $m$. The same formula supplies a lower bound on persistent memory dimension via $d^2\ge R$ when such a factorization is justified.

## 5. If covariance is approximate

Use calibrated full-support Fourier entries scaled by $N$. Suppose all entries between earlier and later full-support strings whose sums do not cancel have modulus at most $\epsilon$ at every cut. Continue to assume exact response rank at most $R$, normalization, the table model and the unit entry bound. Put $K=R-1$ and $b=\min(1,K\epsilon)$.

Call a balanced word strong if $|D_{\bar x,x}|>b$. At a cut, choose one strong word for each distinct height. If there were $K+1$ heights, their earlier and later strings would form a square submatrix with each diagonal modulus above $K\epsilon$ and all off-diagonal moduli at most $\epsilon$. A nonzero vector in its kernel is impossible by taking a coordinate of maximum modulus. [Cut.largeMinor](Cut.lean) checks this argument. For $b=1$ there are no strong words anyway. The extra normalization row again limits the signed rank on these rows to $K$. The same walk bound therefore applies to strong words. Bounding the remaining coefficients by $b$ gives

$$
 P\le\frac12+\frac{A_{R-2}(n)+b(\binom{n}{m}-A_{R-2}(n))}{2N}.
$$

This is a robustness result for calibrated symmetry errors. An empirical near-zero singular value is not an exact rank bound. Finite precision can be handled separately by bounding the distance to a model of given rank or the physical memory dimension. Scaling the full Fourier entries by $N$ amplifies errors. The probe grid itself grows as $3^n$.

## 6. A counterexample and a way to test the result

Remove the symmetry premise. Measure every carrier in the same externally aligned X basis and retain the parity. The signed probe response $\prod_j\cos\theta_j$ needs only one product plus the constant normalization row. Its rank is two at every cut. Its balanced complementary coefficients nevertheless saturate the unrestricted bound. The common external phase changes what a small reader can do. Averaging over one shared unknown phase before reporting gives an invariant response, but the average now includes shared memory and can increase the rank.

A possible test fixes the input model and the available references ahead of time. For eight records and rank at most four the exact ceiling is $155/256$. With $\epsilon=0.01$ in the scaled units the ceiling is $155/256+0.03/32$. An independently calibrated lower confidence bound above that value would contradict the joint assumptions. Check phase leakage, persistent references, selection of outcomes and the preparation before attributing the finding to a failure of a physical law. The [replay](rank.txt) contains constructed tables and finite adversarial schedules, with no experimental data.

The equal curves under these two budgets hold for this family of sources. The full proof is on paper. The scripts test small cases and the formal lemmas cover only the stated components.

## 7. A finite-data version that allows full numerical rank

The following alternative needs no assumption that a noisy estimated matrix has an exact null space. At each interior cut take the signed Fourier submatrix with every earlier and later frequency equal to $+1$ or $-1$. Multiply it by $N$. Its entries are precisely $D_{\bar x,x}$ reshaped by the cut, now including unbalanced words. Write $\widehat C_t$ for an estimate, $\eta_t$ for a simultaneous bound on absolute entry errors, and $\widehat\epsilon_t$ for the largest measured magnitude at an unbalanced word. Pick an integer $K\ge1$. Let $\sigma_{K+1}$ be the $(K+1)$-st largest singular value, taken as zero beyond the dimensions. Use the same success inequality in section 5 with $R=K+1$ and

```math
 b=\min\left(1,\max_t\{\eta_t+K\widehat\epsilon_t+\sigma_{K+1}(\widehat C_t)\}\right).
```

Indeed if $b<1$, picking $K+1$ strong words with different prefix sums gives a square minor. Its diagonal magnitudes exceed $K\widehat\epsilon_t+\sigma_{K+1}(\widehat C_t)$. All off-diagonal magnitudes are at most $\widehat\epsilon_t$ because the crossed words are unbalanced. The off-diagonal operator norm is at most $K\widehat\epsilon_t$ by the row and column sum bounds. The minimum singular value of the minor would strictly exceed $\sigma_{K+1}(\widehat C_t)$, impossible under row and column restriction by the singular-value min-max principle. The bound follows for each simultaneous error event. The case $b=1$ gives the unrestricted ceiling.

For instance, on each of $L$ independent calibration trials choose all phases uniformly and independently on the three-point grid. Multiply the signed answer by $N$ and the conjugate of each desired character, then average for each mode. There are $N$ complex entries shared by all the cuts. Each real and imaginary component is in $[-N,N]$. The [bounded sum inequality](https://doi.org/10.1080/01621459.1963.10500830) and a union bound give one common error radius

$$
 \eta=2N\sqrt{\log(4N/\delta)/L}
$$

with coverage at least $1-\delta$. This is conservative. The source preparation, common decision rule, absence of memory drift and calibration of the phase grid still matter. A test of the ceiling should use separate decision trials with their own allowance. Without that separation the check can become a restatement of the observations used to build the ceiling.
