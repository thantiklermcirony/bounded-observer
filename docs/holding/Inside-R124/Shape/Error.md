[All studies](../../README.md) · [Original source](../../../../papers/records-2026-12-25/Inside-R124/Shape/Error.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#holding)

# What if the small comparisons only agree within error?

[Four-label theorem](README.md) · [Examples](Examples.md) · [Numerical checks](../../../../papers/records-2026-12-25/Inside-R124/Shape/check.py)

A finite observer cannot scan all weightings. This note quantifies the implication of bounded errors, and the additional information needed to replace an infinite set of weights by a finite grid. It concerns the ideal calibrated cost infima. Measuring a single feasible control gives an upper bound on an infimum. It does not certify a lower bound.

Keep the notation $D,V,F,Q$ of the [main proof](README.md). Suppose $D\le L^2$ and
$$
 |V(\mu)-F(\mu)|\le\epsilon
$$
whenever the support has at most four distinct labels, with $`0<\epsilon<L^2`$. The bound must include near-minimizing outputs as possible future inputs. An untested external set of output labels could invalidate this assumption.

**Result.** Put $e=2L\sqrt\epsilon$, $h=16\epsilon$, $r=\sqrt{e+h}$ and $`\gamma=2\sqrt{L^2+h}\,r+r^2+9h/4`$. Then for arbitrary finitely supported probabilities $\mu,\nu$ and any integer $k\ge0$,
$$
 \boxed{Q(\mu-\nu)\ge -4k\gamma-L^2/2^k.} \tag{1}
$$
One can minimize the error term over $k$. It tends to zero with $\epsilon$. This is a conservative bound on violations of negative type. It does not assert a dimension-free bound on distortion for an embedding of the whole set.

## 1. A uniform approximate midpoint

For distributions on a common small set the concavity argument gives $Q(\mu-\nu)\ge-8\epsilon$. For any zero-sum row $u$ on that set, normalizing the positive and negative parts gives $`Q(u)\ge-2\epsilon\|u\|_1^2\ge-8\epsilon\|u\|_2^2`$. Therefore adding $h$ to each **off-diagonal** entry of $D$ makes this small set Hilbert representable. On zero-sum rows this change adds $`h\|u\|_2^2/2`$ to $Q$.

Testing output $z$ with weights $t=\sqrt\epsilon/L$ on $x$ and $1-t$ on $z$ gives $c(x,z)\ge(1-t)D(x,z)-\epsilon/t\ge D(x,z)-e$. Take a common approximate minimizing output $m$ of $x,y$ with excess $\eta>0$ over $D(x,y)/4$. In the corrected four-point embedding with any test point $z$, $m$ is within $r_\eta=\sqrt{e+h+\eta}$ of the midpoint of the represented pair. Both that midpoint and $m$ are at distance at most $\sqrt{L^2+h}$ from $z$. Returning to uncorrected squared distances costs at most $(1+1/2+1/2+1/4)h$ in the midpoint equation. Consequently

```math
 \left|D(m,z)-\tfrac12[D(x,z)+D(y,z)]+D(x,y)/4\right|
 \le 2\sqrt{L^2+h}\,r_\eta+r_\eta^2+9h/4=\gamma_\eta.
```

This holds simultaneously for all $z$. It is not necessary to find a common embedding to choose $m$.

## 2. Accumulation is by tree depth

Merge a list of $2^k$ input labels by approximate midpoints in a balanced binary tree. The average squared distance to any $z$ equals $D(m_\mu,z)+L_\mu$ up to $k\gamma_\eta$, with $L_\mu$ independent of $z$. Each merge averages the two earlier errors and pays one more $\gamma_\eta$. Applying this representation to each of two lists shows their mean cross distance squared equals $D(m_\mu,m_\nu)+L_\mu+L_\nu$ up to $2k\gamma_\eta$. The self comparisons divided by two are within $k\gamma_\eta$ of $L_\mu,L_\nu$. Since $D\ge0$, $Q(\mu-\nu)\ge-4k\gamma_\eta$ for such lists.

Now draw two independent lists of length $2^k$ from the desired $\mu,\nu$. Their expected cross term is unchanged, while each expected self term is multiplied by $1-2^{-k}$ since the sampled diagonal vanishes. The expectation of the empirical $Q$ is therefore $Q(\mu-\nu)+(F(\mu)+F(\nu))/2^k$. Use $F(\mu)+F(\nu)\le L^2$ and let $\eta$ decrease to zero. This proves (1).

For a finite configuration of size $n$, let $B$ be a bound on the magnitude of the allowed negative part in (1). The modified pair table $D+Bn/2$ off the diagonal and zero on it is Hilbert representable. Indeed $`Q(u)\ge-B\|u\|_1^2/4\ge-Bn\|u\|_2^2/4`$ on zero-sum rows. This correction can be too large to be useful when $n$ is large.

## 3. From a finite grid to the hypothesis

Suppose $0\le c\le C$ for all allowed pairs and all tested supports contain at most four labels. Round each weight to a multiple of $1/M$ by largest remainders, preserving total mass. The $L^1$ error is at most $4/M$. Taking an infimum preserves the common Lipschitz bound $C$ of the linear functions of the weights. Expanding the difference of two products gives a Lipschitz bound $L^2$ for $F$. Thus add $4(C+L^2)/M$ to the worst grid discrepancy. Include uncertainty on the grid infima and half of the maximum entrywise uncertainty on $D$ as well.

This statement bounds the continuum of **weights** for each tested label set. It does not turn a few sampled labels into a claim about unexamined ones. An experimental check also needs to bound control error, record misidentification and the difference between an attained cost and its optimum. For finite cost tables one can enumerate all allowed common outputs, as in the [replay](../../../../papers/records-2026-12-25/Inside-R124/Shape/check.py).

## 4. A finite test that must fail

Suppose $D$ has a smallest positive value $\delta$, as in any finite table with some distinguishable pair. For a finite table **one uniform four-path test with at most three distinct labels has discrepancy at least $\delta/16$**. It suffices to test lists $(x,y,m,m)$ including repetitions such as $(x,m,m,m)$.

Indeed choose a pair realizing $\delta$ and an output $m$ with $c(x,m)+c(y,m)\le \delta/2+2\eta$. Suppose the absolute discrepancy is at most $\epsilon<\delta/16$ everywhere on those tests. By concavity the price of the first list is at least $\delta/8$, half the pair price. Its quadratic value is $\delta/16+[D(x,m)+D(y,m)]/8$. Thus $[D(x,m)+D(y,m)]/2\ge\delta/4-4\epsilon>0$. For some $a=x$ or $y$ we have $D(a,m)\ge\delta$. For the list $(a,m,m,m)$, choosing action $m$ implies $c(a,m)/4\ge 3\delta/16-\epsilon$. But then $c(a,m)>\delta/2$ by a fixed margin, contradicting the first bound for sufficiently small $\eta$.

For an infinite label set this proves a supremum bound. In fact if all errors are strictly below $\delta/16$ and the infimum for the chosen pair is attained, taking its minimizing $m$ gives the same contradiction. For a finite table both the worst test and the minimizing action exist. If all pair prices vanish, the test gives no positive bound. See the theorem `quarter_gap` in [Shape.lean](../../../../papers/records-2026-12-25/Inside-R124/Shape/Shape.lean).
