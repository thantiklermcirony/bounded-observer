# How far does one imperfect observation reach?

**R517 · Rank-free extension and finite-error bounds for review**

[Exact result](Three.md) · [Lean identity](Trine.lean) · [Test designs](Trials.md)

The finite R514 model supplies several conditions for free once its assumptions hold. To see which conditions do the work, we can replace that model by records defined only through their histories. This section also separates error in the observed statistic from error in the comparison laws. No limit on the number of predictive distinctions is needed.

## 1. Exact history version

A recipe specifies a way to prepare a record, possibly the returned record given a prior transcript. Take formal finite real sums of these recipes. The weight of each recipe is one. Extend the two probability-weighted branch operations bilinearly. Assume independent preparations, a stable symmetric device acting only on its two records, and hidden independent mixing of recipes. Signs and returns are both kept. Every zero-probability branch supplies the zero record.

Use the two R515 identities of grouping and reuse from [Three](Three.md). Pass to the quotient by the weight-zero vectors pairing to zero against every future probe under $G$. For clarity, grouping makes this kernel stable under $J$. The trilinear discrepancy $G(2N(x,y)-t(y)x-t(x)y,z)$ is symmetric in $x,y$ and vanishes at $z=x$ by reuse. Polarizing makes it antisymmetric in $x,z$, so it vanishes. Thus $N$ is arithmetic modulo the kernel and the kernel is stable for both branches. Following a replaced input along the unique path to the root of a transcript proves operational equivalence.

For the three designated normalized sources require only the following further tests for the bound and equality case.

1. $B_x(x,x)\le G(x,x)$ for each designated $x$, and similarly for the other two. These compare a three-input sign product to a two-input sign.
2. $B_x$ is positive semidefinite on each list $x,y,z,w$ with one arbitrary additional available probe $w$, and likewise when anchored on $y$ or $z$. These are four-by-four matrices of triple means, allowing repeated names.

Here $B_x(u,v)=G(x,J(u,v))$. For the lower bound alone it suffices that the three $Q$ terms from [Three](Three.md) be nonnegative, since the product of two signs is always at most one. To recover the table, when $Q_x=0$ use the second test on $y+z-x/2$ against $w$. The first test forces $G(x,x)=1$, hence $x^2=x$ in the quotient. The weight and probe proofs then go through verbatim. The Lean theorem Trine.three uses the stronger formulation with a Device and a positive quadratic form on all directions, with no finite dimension typeclass. The reduction to just these named lists and the history construction here are written arguments.

For the clock conclusion also require nonnegative overlap of physical records and nonnegative $G$ on weight-zero differences, and a step that preserves the quotient and sends normalized records to normalized records. The diameter endpoints in the proof can be approached by physical recipes. All inequalities needed for the image and target endpoints are polynomial in the ray coefficient, so they pass to the limit. They imply $G(m-c,m-c)\le0$ with $m=Tc$. Nonnegativity on the weight-zero subspace gives equality and orthogonality of $m-c$ to that subspace by polarization. Also $G(m,m)\le1/2$, $G(m,c)\ge1/2$ force $G(m-c,c)=0$. Since $t(c)=1$, the difference pairs to zero with everything. It is therefore zero in the quotient. This proof needs neither a complete ambient space nor a claim that infinite histories can be prepared.

## 2. Finite deviations in the laws themselves

This separate estimate assumes a stable symmetric comparator with positive bilinear branches on independently prepared inputs, preserving total weight. Work in the formal space before taking any quotient. Write $J$ for the signed operation and $N$ for the ignored one. For any normalized $p,q,r$ use
$$
C(p,q,r)=G(J(p,q),r),\qquad
\bar C=\text{average of }C\text{ over all six permutations}.
$$
Suppose the following uniform upper errors hold on the indicated probes, returns and mixtures. Each is a condition on sign means or on explicitly specified small matrices.

| Error | Required bound |
|---|---|
| $\epsilon$ | Any two permutations of the same $C$ differ by at most this amount. |
| $\beta$ | $\lvert G(N(p,q)-(p+q)/2,r)\rvert\le\beta$ on normalized inputs. |
| $\alpha$ | $C(x,x,x)-G(x,x)\le\alpha$ for the three sources. |
| $\lambda$ | Adding $\lambda I$ makes the four-slot matrix $\bar C(x,\cdot,\cdot)$ on $x,y,z,w$ positive semidefinite for each anchor and each probe $w$. |

Here and below errors are nonnegative. In the second row one may use nine times the maximum reuse error by the midpoint polarization calculation in R514. The fourth row treats the probe slot as separate even when its recipe duplicates another slot. The bounds are assumptions about actual means. Estimating many of them requires simultaneous uncertainty control.

Let $P=C(x,y,z)$ and put
$$
\Delta=24(P+1/8+\epsilon)+27\lambda,\qquad
E=\beta+\Delta+\alpha,\qquad
L=\tfrac12\sqrt{\Delta(1+\lambda)}+5\epsilon+\tfrac52 E.
$$
Then $\Delta\ge0$. The terms in the exact budget identity applied to the symmetrized tensor satisfy
$$
\sum_{\rm cyclic}\big[4(\bar Q_x+9\lambda/4)+1-C(x,x,x)\big]\le\Delta .
$$
Each term is nonnegative since the coefficient vector of $u_x=y+z-x/2$ has squared length $9/4$. The two-sign product is always bounded above by one. In particular $1-G(x,x)\le\Delta+\alpha$.

Measure errors in a signed record by

```math
D(v)=\max\{|t(v)|,\ \sup_w|G(v,w)|\}
```

over normalized probes. Any normalized physical record has $D=1$, so any representation as a weighted linear combination supplies an upper bound by the sum of absolute coefficients. We get
$$
D(J(x,x)-x)\le E,\qquad D(J(x,u_x))\le L .
$$
For the first, $N(x,x)-J(x,x)$ is twice the minus branch with weight $1-G(x,x)$ and $D(N(x,x)-x)\le\beta$. For the second, Cauchy–Schwarz on the corrected four-slot form bounds the mixed entry against the fresh slot by $\sqrt{\Delta(1+\lambda)}/2$. The correction has zero mixed entry there. Restoring the desired ordering costs at most $5\epsilon/2$. To bound the weight $G(x,u_x)$, replace $x$ by $J(x,x)$ at cost at most $5E/2$, then use the same mixed-entry argument with the extra probe equal to $x$. The displayed $L$ allows another $5\epsilon/2$ for permutations.

Solving the three row sums now gives

```math
D\!\left(J(x,y)-(x+y-z)/4\right)\le3L/2+3E/4 .
```

Let $M=\max(E,3L/2+3E/4)$. This is a quantitative version of the trine multiplication table. A table of three exact sign probabilities alone does not bound all four errors.

## 3. What an entire transcript can inherit

Let $T$ denote the linear map sending the three ideal trine records to the actual ones. Here $T$ translates models and is unrelated to a clock step. An ideal normalized disk state with direction vector $v$ has coefficients $(1+2u_i\cdot v)/3$ on the ideal trine directions $u_i$. Their squared sum is $`(1+2\|v\|^2)/3\le1`$. Thus the sum of their absolute values is at most $\sqrt3$, also valid on subnormalized ideal returns.

For a fixed transcript with two child errors bounded by $e_1,e_2$ in $D$, the parent error is at most

```math
e_1+\sqrt3\,e_2+K,\qquad
K=\frac{(1+\sqrt3)^2}2(\beta+\epsilon)+\frac32(\beta+M).
```

One may put the larger error first. Start with zero at the leaves. In particular the resulting bound controls the absolute probability error of the transcript, without dividing by any branch probability.

To verify the recursion write a child error $A=X-Tx$ as the actual subnormalized output minus the translated ideal one. Its sum of absolute recipe weights is at most $1+\sqrt3$. For a normalized physical $p$,
$$
D(F_\pm(A,p))\le D(A)+\tfrac12(1+\sqrt3)(\beta+\epsilon).
$$
Indeed the trace follows from total weight and $G(A,p)$. In a comparison against $w$, replace $N(A,p)$ by the arithmetic return and move $J(A,p)$ across the triple form to pair $A$ with $J(p,w)$. The latter is a difference of branches of total weight one. The errors of these replacements give the displayed bound. Use the same estimate with a translated ideal sibling by linearity at cost $\sqrt3$. Telescope the parent difference first with an actual sibling, then with a translated ideal sibling. On the two translated ideal inputs use the basis residuals $(\beta+M)/2$ times the product of coefficient costs, at most three. This proves the recursion.

For a tree with $n$ input leaves a simpler bound is $K(n^a-1)/\sqrt3$ where $a=\log_2(1+\sqrt3)$. Put the larger subtree first. For $m\ge l\ge1$, $`(m+l)^a-m^a\ge\sqrt3\,l^a`$ by monotonicity in $m$. Induction gives the bound. Sum it over the relevant transcripts for an event, or take half the sum over all complete transcripts for total variation, capped at one. This bound can be loose.

For a **finite** menu of protocols the proof uses only the probes reached by expanding these recursions. To find them, follow each replacement toward the root. For a trace comparison use the sibling itself as a probe. For an incoming probe $w$, keep $w$ and add each normalized nonzero branch of the comparison of the sibling with $w$. Expand nominal siblings in their three source coefficients. Include the permutations, source repeats and extra slots for each occurrence of a bound. There are finitely many such expressions, although the count can grow rapidly. A uniform statement for arbitrary future experiments needs correspondingly stronger coverage.

## 4. Limits of the estimates

For varying contexts the argument applies within each one. Take expectations of the bounds, using concavity for the square root when the other errors are uniform. A positive pooled probe matrix need not be positive within each configuration. This is a reason to keep the fixed-setting result under the exact conditional laws separate from the proposed audits of those laws.

The square-root dependence on the mean deficit cannot in general be replaced by linear dependence. For three pure qubit directions the deficit is $`\|u+v+w\|^2/8`$. Turning one trine direction by $h$ gives $(1-\cos h)/4$ while a pair mean shifts to first order in $h$. See [the checks](path_test.txt).

Even a very small deficit need not give an exact physical trine anywhere. Restrict the ordinary Bloch ball to vectors satisfying $`v_3\ge h\|v\|`$, for $`0<h<1`$. This is a convex generating sector after homogenization. The plus return points along the sum of input directions and the minus return is centered. Hence both branches stay in the sector and the R514 laws are inherited. Three lifted trine directions $`(\sqrt{1-h^2}\,u_i,h)`$ have deficit $9h^2/8$ approaching zero. No three pure directions in this sector can sum to zero. The observed statistic can converge to the exact optimum while exact attainment remains impossible.

Finally, a bound on sign transcripts does not automatically bound an additional operation on hidden record distinctions. An approximate return theorem for arbitrary positive external steps requires its own continuity estimate.
