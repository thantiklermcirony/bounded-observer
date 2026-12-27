# What the reader must be able to do

[Main test](Horizon.md) · [Two-output detector](Neighbors.md) · [Countermodels](Memory.md) · [Replay](Checks.md)

The calculations below design experiments. No data were collected. Read every output before a cutoff. Fix the charge width independently. Include the input, all energy-bearing support, and every channel through which charge can leave. A flag can also come from imperfect preparation, misaligned modes or loss.

| Reader capability | Example for width four | What is guaranteed |
|---|---|---|
| General collective projection | 66 outputs | Exact shortest horizon for at least 95% detection with zero ideal flags, arbitrary initial state |
| Two conjugate random rotations across the whole batch | 69 outputs | Sufficient horizon for the same guarantee, 138 modes per energy group |
| Many small four-port comparisons | 11 batches of 36 outputs | At least 95% detection, no reset between batches required |
| Two retained outputs per window | 98 windows of 48 outputs | At least 95% detection without corruption |
| Two retained outputs with conditional corruption and loss bounds | 423 windows of 48 outputs | Both error probabilities below 5% at the specified calibration |

These protocols have different storage and calibration costs. The selected batch sizes are sufficient examples, with exact minimality claimed only in the first row. A low flag rate can exclude a particular finite supply without identifying what supplied the missing charge. A high flag rate alone cannot identify a finite supply.

## Small interferometers in parallel

On an even batch of $N\ge4$ releases choose a uniformly random perfect matching after emission. Give every pair its own fair setting of the [two-output test](Neighbors.md), independently. Count mismatches $T$ and flag the batch when $T>0$. Write $p$ for weight outside the common-phase span. Then

```math
 \Pr(T>0)\ \ge\
 \frac{N(N-3)}{(N-1)(3N-8)}\,p\ \ge\ p/3.
```

**All-pair sum.** Write $S=\sum_e F_e$ over all unordered pairs. Off the common span, $S\ge N/2$. Here is a short justification of the R283 result needed for this bound.

On triplets the spin-one operators $\mathbf S_i$ give
$`F_{ij}=(1-\mathbf S_i\cdot\mathbf S_j)/3+(I-\mathrm{swap}_{ij})/6`$, by evaluating spins 0, 1 and 2. At total spin $J$ the first term sums to $[N(N+1)-J(J+1)]/6$, at least $N/2$ for $J\le N-2$. At $J=N-1$ the highest weights are the sum-zero single lowerings of the fully polarized state. The sum of $I-\mathrm{swap}$ is the complete graph Laplacian, equal to $N$ there. It commutes with lowering. At $J=N$ all edges match.

For clarity the full Fock comparison uses an additional fact about one defective site. The site decomposes under the pair raising and lowering operators into one even triplet, five even singlets and four odd doublets. Mixed parity always flags. On the subspace with a triplet and an even singlet in either order the mean match is at most $1/3$. The settings preserve local parity after averaging. Pair creation commutes with the matched projector and is invariant under the conjugate rotations. The two-triplet sector reduces the effect. The remaining even spin-one sector can be lowered to two particles. With one A and one B, compress the four pulled-back matched directions to even site parity. Their Gram is $(I+(\mathbf 1\mathbf 1^T-I)/3)/2$ from the squared entries of the rotation between settings. The unit ray is in the two-triplet sector, leaving eigenvalue $1/3$. The two-singlet sector has spin zero. These facts and the $1/3$ flag floor on any defective pair imply that the operator dominates the diagonal cost
$[2r(N-r)+\binom r2]/3$ on patterns with $r\ge1$ non-triplets. Its minimum over the endpoints is at least $N/2$ for $N\ge4$. [Local matrix check](ports.py)

**A batch is one measurement.** Put $S_i=\sum_{e\ni i} F_e$. The first and second moment operators for the actual random count are

$$
 B_1=S/(N-1),\qquad
 B_2=\frac{(N-3)S+S^2-\sum_i S_i^2+\sum_e F_e^2}{(N-1)(N-3)}.
$$

A single edge is included with probability $1/(N-1)$ and two distinct disjoint edges with probability $1/((N-1)(N-3))$. Expanding the squares removes every ordered incident pair. The diagonal uses a binary outcome's second moment, hence $S$. Averaging the local settings removes fermionic ordering signs even when routed pairs cross. Disjoint averaged effects commute. This proof needs no assumption of independent flags.

Use $\sum_i(S_i-2S/N)^2\succeq0$ and $F_e^2\preceq F_e$ to replace the numerator of $B_2$ by the upper bound $(N-2)S+(1-4/N)S^2$. For a pure batch $\psi$, apply the inverse of $S$ on the complement of its kernel to obtain $\chi=S^+\psi$. Then

$$
 \langle\psi,B_1\chi\rangle=p/(N-1),\qquad
 \langle\chi,B_2\chi\rangle\le(3N-8)p/[N(N-1)(N-3)] .
$$

Cauchy–Schwarz over the positive measurement effects with nonzero count bounds the squared first expression by $\Pr(T>0)$ times the second. Rearrange, with $p=0$ trivial, then average over pure components. [Every matching of four and six triplet sites](gaps.txt)

By [the endpoint bound](Horizon.md), $p\ge1-M_D(N)$ conditionally on each past record. A new batch can start with an arbitrary memory state as long as its accounting is unchanged. If the conditional flag floor is $q$, the chance of missing all $r$ batches is at most $(1-q)^r$ by iteration. With $N=2(D+2)^2$, $q\ge1/6$ so 17 batches suffice. For $D=4$, optimizing over a finite menu gives $N=36$ and $q\ge0.23993$, requiring 11 batches. [Exact plans](bound.txt)

## Keep just two releases

In two consecutive groups of $m$ outputs choose one uniformly from each and interfere them. Choices must be hidden from the source until it has no opportunity to respond. A five-phase version separates local A/B imbalance and handles arbitrary raw Fock outputs. For the total excess charges $X_L,X_R$ on the groups and mean flag $f$ the [derivation](probe.py) gives

$$
 3f+\frac{E[X_LX_R]}{m^2}
 \ge 1-(1+1/m)\cos(\pi/(D+2)).
$$

The exchange operator moves one unit across the cut. The possible left charges in each residue class form at most $D+1$ sites. The largest eigenvalue of the symmetric nearest-neighbor matrix with entries one half on this path is the cosine above. This controls the transverse spin term even when the two sides are correlated. Since $4X_LX_R\le(X_L+X_R)^2\le D^2$, one obtains a flag floor without separately measuring the transmitted charges. [Operator and sample calculations](probe.txt)

## Loss and false decisions

A conservative binary protocol treats every declared loss as a flag. Let $\epsilon$ bound unreported outcome alteration conditional on every past history. Let $\ell$ bound declared loss under the ideal source. For an idealized closed-source floor $q$, the conditional flag probability is at least $q-\epsilon$ under that source and at most $\epsilon+\ell$ under the common-phase source. Use a fixed sample size and binomial tails at those endpoints. Coupling each conditional draw to a fresh uniform variable proves the bounds without assuming independent source states.

At $D=4,m=24,\epsilon=0.0025,\ell=0.005$, take 423 windows. Reject the bounded model on **six or fewer** flags. The two modeled risks are at most 0.049979 and 0.042338. These rates require external calibration of the conditional bounds. Dropping failed windows, choosing a stopping time after seeing the results, or hiding charge in a loss port invalidates this plan.
