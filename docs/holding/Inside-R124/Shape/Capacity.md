[All studies](../../README.md) · [Original source](../../../../papers/records-2026-12-25/Inside-R124/Shape/Capacity.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#holding)

# What a finite observer must lose

[Summary theorem](Merge.md) · [Four-label errors](Error.md) · [Examples](Examples.md) · [Numerical checks](../../../../papers/records-2026-12-25/Inside-R124/Shape/capacity.py)

There are two very different approximations in the summary theorem. A stored record might reproduce future cost differences only approximately. Or it might preserve comparisons perfectly but charge the two inputs unequal losses. Here are guarantees for each situation and a failure of the theorem if a random record is assessed only on average.

## 1. A sharp finite capacity law

Fix a nonnegative table $c$ with zero diagonal on $N$ records. Require a single summary for each pair whose comparison error for **every** later action pair is at most $\epsilon$. This is the first condition of [Merge](Merge.md) with absolute tolerance. No loss-balance assumption is needed.

For fixed actions $z,w$, order the distinct values of $c(x,z)-c(x,w)$ over records $x$. Two adjacent values must differ by at most $2\epsilon$ because otherwise no value approximates their midpoint. Using $z,w$ themselves as records shows
$$
 c(z,w)+c(w,z)\le 2\epsilon(N-1).
$$
This is [formally checked](../../../../papers/records-2026-12-25/Inside-R124/Shape/Merge.lean). If the most separated pair has cost one in each direction, at least $1+\lceil1/\epsilon\rceil$ labels are required.

The bound is sharp for every $N\ge2$. Use the equally spaced grid of $N$ points on $[0,1]$, squared loss and the nearest grid point to the midpoint. Its worst comparison error is $1/(N-1)$ because changing the midpoint by $\Delta$ changes any cost difference by $2\Delta(w-z)$. The absolute imbalance of the two losses at the summary is at most $1/(N-1)$ as well. Exact balance is not asserted.

In a binary summary tree each fork gives the children equal weight. The comparison error of the final record and the excess cost incurred by using its own action are both at most $\epsilon$ times the mean number of forks on a random root-to-leaf path. Error averages from the children before adding the local error. Taking the final action against an optimal one gives the cost guarantee. These tree statements are also in [Merge.lean](../../../../papers/records-2026-12-25/Inside-R124/Shape/Merge.lean).

## 2. More than one independent comparison

Form the vector $`s_x=(c(x,z)-c(x,w))_{z,w}`$ for every record. Let $r$ be the affine dimension of these vectors and use the largest absolute coordinate as the norm. This dimension is measurable from the table. It is not a postulated count of spatial directions. If $r\ge1$ let $K$ be their convex hull and let $\rho$ be its inradius in that norm, measured inside its affine span. Then
$$
 \boxed{N\ge\left(\frac{\rho}{(\lceil\log_2 r\rceil+2)\epsilon}\right)^r .}
$$

**Proof.** Each point of $K$ is a convex combination of at most $r+1$ records. To see it, for a longer combination vary the weights along an affine dependence until one reaches zero, retaining nonnegativity. Encode the remaining weights by consecutive intervals partitioning $[0,1]$. Bisect until a dyadic interval belongs to one record. At depth $k$ at most $r$ unresolved intervals can contain a boundary in their interior. Thus the mean depth is at most
$$
 \sum_{k\ge0}\min(1,r2^{-k})\le\lceil\log_2 r\rceil+2 .
$$
Truncate the tree at depth $m$ by assigning unresolved leaves arbitrarily to a contributing record. This changes the target by at most the diameter of $K$ times $r2^{-m}$. The finite tree guarantee shows some stored point approximates the target to within this extra error plus $(\lceil\log_2 r\rceil+2)\epsilon$. Let $m$ increase. The stored set is finite, so the target lies in one of its closed balls with the latter radius. Comparing volumes in the affine span with an inscribed ball proves the bound. Only ratios of volumes for homothetic copies of the same norm ball enter.

For fixed $r$ the exponent is attainable. Use a regular $m$-point grid in each coordinate of the unit cube with squared Euclidean cost. Differences of actions span exactly $r$ independent affine directions. Rounding every coordinate of the midpoint gives comparison error at most $r/(m-1)$, with $m^r$ labels. Thus at fixed nonvanishing inradius the required number of labels grows as $\epsilon^{-r}$ up to dimension-dependent constants. This calculation prices realized records. Counting their binary storage bits gives a logarithm of that number.

## 3. If comparisons are exact but balance is imperfect

Suppose now comparisons are preserved exactly and the two input costs at every chosen summary differ by at most $e$. This case allows an infinite set of records. For any line of mixtures of two finitely supported preparations let $H(t)$ be its optimal common-action cost. Let $P(t)$ be the quadratic through its values at $0,1/2,1$. Then
$$
 |H(t)-P(t)|\le48e\quad (0\le t\le1).
$$
The constant is a bound, with no claim of optimality.

On a dyadic line use the same supporting action as in [the exact proof](Merge.md). For a chord of length $l$ its increment differs from $l$ times the supporting slope at the midpoint by at most $e$. For nested centered chords of lengths $l$ and $l/2$, move one midpoint slightly to the left or right on the dyadic grid. Concavity orders the supporting slopes at distinct centers. Taking the two limits bounds the discrepancy of the longer increment from twice the shorter by $e+2e=3e$. Approximate any chord by these interior ones. The same inequality holds for arbitrary endpoints by continuity on each finite face, using approximations in the respective faces. It also holds with reversed orientation.

Subtract $P$ and write the remainder as $f$. On nine equally spaced samples $f_0,\ldots,f_8$ the five residuals $r_i=f_{i+4}-f_i-2(f_{i+3}-f_{i+1})$ have magnitude at most $3e$. Expansion gives
$$
 8 f_2-3 f_0-6 f_4+f_8=3r_0+6r_1+4r_2+2r_3+r_4 .
$$
Take a maximum of $|f|$ at $x$. Choose an oriented segment whose quarter point is $x$. For $x\le1/4$ use $[0,4x]$. For $x\ge3/4$ start at 1 and finish at $4x-3$. Otherwise use endpoints $2x-1/2,3/2-2x$ so the midpoint is $1/2$. Since $f$ vanishes at $0,1/2,1$, the identity gives $8\max|f|\le7\max|f|+48e$. The [Lean proof](../../../../papers/records-2026-12-25/Inside-R124/Shape/Chords.lean) checks the contraction and interpolation from the residual bound and continuity. This is a statement on each line of mixtures, not a global bound on the distortion of an embedding.

## 4. A false shortcut

On any finite set with symmetric costs, return a fair random choice between the two input records. Every comparison is preserved **in expectation** and the two expected costs are equal. This works even on the ring and the hub, which violate the quadratic group rule in opposite directions. On a particular run the chosen record can preserve one input perfectly and discard the other. The deterministic guarantee used in the theorem is stronger. Replacing it by a guarantee about the mean changes the conclusion.

[Formal finite and tree results](../../../../papers/records-2026-12-25/Inside-R124/Shape/Merge-log.txt) · [Formal chord results](../../../../papers/records-2026-12-25/Inside-R124/Shape/Chords-log.txt) · [Transcript](../../../../papers/records-2026-12-25/Inside-R124/Shape/capacity.txt)
