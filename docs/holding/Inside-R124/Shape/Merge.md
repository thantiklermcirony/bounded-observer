[All studies](../../README.md) · [Original source](../../../../papers/records-2026-12-25/Inside-R124/Shape/Merge.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#holding)

# Why a bounded observer might use squared distance

**Daniel John Murray · Bounded Observer R124 · Research draft · 25 December 2026**

[Overview](../README.md) · [Independent four-label test](README.md) · [Worked failures](Examples.md) · [Lean](../../../../papers/records-2026-12-25/Inside-R124/Shape/Merge.lean)

Suppose two past observations have to be replaced by one record. Later the observer will face a choice between two actions. It does not know which actions those will be when it makes the summary.

What must such a summary preserve? Here is one possible answer. Preserve the difference in expected cost between every two actions. Treat both original observations equally when assessing the loss from using their common summary. These are strong operational requirements. They can be tested separately. Neither condition mentions squaring, distance, a coordinate system, a dimension or a continuous state space.

**Result.** If these two requirements hold exactly for every pair and the operation can be repeated on its own outputs, then the *best common-action costs* for every finite mixture obey the squared Hilbert variance identity. Direct losses can still be asymmetric at a boundary. A genuinely finite nontrivial observer cannot perform all such exact summaries. We derive both the geometry of the idealization and a limitation on implementing it.

## 1. Assumptions

Let $X$ be any nonempty set of admissible records, also used as the labels for actions. Let $c(x,z)$ be the finite cost of choosing action $z$ when the original record is $x$. Assume $c\ge0$ and $c(x,x)=0$. These normalizations identify an optimal action for each record. Costs are cardinal quantities in common units. Equal weighting and ordinary expectation are inputs. A rule preserving only preference order is weaker.

For each $x,y$ there is a record $m$ in the same set with the following properties.

1. **Preserve comparisons.** For all possible later actions $z,w$,

```math
 c(m,z)-c(m,w)
 =\tfrac12\{c(x,z)-c(x,w)+c(y,z)-c(y,w)\}.
```

2. **Balance the losses.** $c(x,m)=c(y,m)$.

No unique representative, associative binary operation, differentiability or symmetry $c(x,y)=c(y,x)$ is assumed. These are requirements on one chosen summary per pair. A different summary may satisfy only the first.

Define $V(\mu)=\inf_z\sum_x\mu(x)c(x,z)$ for a finitely supported probability distribution. Define $D(x,y)=4V((\delta_x+\delta_y)/2)$. Then
$$
 \boxed{\displaystyle V(\mu)=\tfrac12\sum_{x,y}\mu(x)\mu(y)D(x,y)}
 \tag{1}
$$
for every such probability distribution. The meaning of $D$ as a squared distance will follow. No assumption that a many-record cost is determined by pairs is needed here.

## 2. A summary is a sufficient statistic for the future cost difference

Putting $w=m$ in the first condition gives
$$
 [c(x,z)+c(y,z)]/2=c(m,z)+[c(x,m)+c(y,m)]/2 .
$$
The constant on the right is the minimum over actions on the left. More generally if a list has length a power of two, repeatedly merge its equal halves. Induction gives, for its empirical distribution $\mu$ and resulting record $r_\mu$,
$$
 \sum_x\mu(x)c(x,z)=V(\mu)+c(r_\mu,z)\quad\text{for all }z . \tag{2}
$$
Indeed the additive remainder is independent of $z$, and taking $z=r_\mu$ attains it. Different orders of summarizing may yield different labels, but (2) makes their entire rows identical.

Fix two dyadic distributions $\mu,\nu$ and consider the scalar function $H(t)=V((1-t)\mu+t\nu)$ on $[0,1]$. It is finite and concave as an infimum of affine functions. It is continuous, including the endpoints by upper semicontinuity of that infimum and the lower chord bound. The next step is where equality of the losses becomes decisive.

## 3. Every chord gives a supporting slope at its midpoint

Let $`s<t`$ be dyadic, with representatives of the two mixtures furnished by (2). Merge those representatives and call the output $m$. The cost of using this particular action at mixture weight $u$ is an affine function of $u$ lying above $H(u)$ everywhere. At $s$ and $t$ it exceeds $H$ by the **same** amount by balance and (2). At their midpoint the action is optimal by preservation. The chord slope
$$
 [H(t)-H(s)]/(t-s)
$$
is therefore the slope of an upper supporting line at $(s+t)/2$. By continuity of $H$ the resulting inequality holds for arbitrary real endpoints, including when their actual representative need not exist.

At an interior midpoint the slopes of every such centered chord are equal. To see this without differentiating $H$, hold one chord fixed. Approximate another chord of the same midpoint by chords centered a little to the left. Their supporting slopes are at least that of the fixed chord by concavity. Taking a limit gives one inequality. Approaching from the right gives the reverse. A chord reaching a boundary can be shortened slightly as its center moves. This argument handles nonunique supporting lines.

Now take any equally spaced fine grid with values $H_i$. Comparing centered chords of radius one and two steps gives
$$
 H_{i+2}-H_{i-2}=2(H_{i+1}-H_{i-1}).
$$
It says that the second differences $\Delta_i=H_{i+1}-2H_i+H_{i-1}$ satisfy $\Delta_{i+1}=\Delta_{i-1}$. On the grid of even indices the second differences are $\Delta_{i+1}+2\Delta_i+\Delta_{i-1}$, hence constant. Apply this to successively finer dyadic grids. On each coarser grid $H$ agrees with the quadratic fixed by its values at $0,1/2,1$. Continuity proves the claim on the full interval.

## 4. From two summaries to every finite mixture

On the interior of any finite probability simplex $V$ is continuous by concavity. Approximate any two interior distributions by dyadic ones. Passing to the limit in the three-value quadratic interpolation formula shows that $V$ is quadratic or affine on every segment in the interior.

For completeness, on a small coordinate box inside the simplex use quadratic interpolation in each coordinate in succession. This represents $V$ there by a polynomial of degree at most two in each variable. A highest homogeneous term of total degree above two would be nonzero along some direction and contradict the line result. Thus the total degree is at most two. Overlapping boxes agree, and approaching a boundary point from the interior on a segment gives its true value by the same endpoint continuity argument. In dimension one the preceding chord argument already suffices.

A quadratic on a simplex is determined by its values at vertices and edge midpoints. Homogenize to degree two with $\sum\mu_i=1$. The vertex values vanish, eliminating the pure squares. The edge midpoint values set the coefficients of $\mu_i\mu_j$ to $D(i,j)$ for $`i<j`$. This proves (1).

The [four-label argument](README.md) now gives the common Hilbert representation. In this stronger setting a shorter argument suffices. Concavity of the quadratic on every finite simplex implies negative type on every zero-sum row. The induced inner product is $-\tfrac12\sum u_x v_y D(x,y)$ modulo its null space. Sending $x$ to the class of $\delta_x-\delta_o$ recovers $D(x,y)$ as squared distance. Every chosen merge lies exactly at the midpoint after embedding since $D(x,m)\le c(x,m)$, $D(y,m)\le c(y,m)$ and both costs equal $D(x,y)/4$.

Here $D(x,z)\le c(x,z)$ follows directly by testing action $z$ on the mixture with weights $t,1-t$ and letting $t$ decrease to zero. Even the difference between the two has structure. For fixed action $z$, the nonnegative overhead $g_z(x)=c(x,z)-D(x,z)$ obeys
$$
 g_z(m)=[g_z(x)+g_z(y)]/2 .
$$
Subtract the Hilbert midpoint identity from the first equality of section 2. If $z$ itself can be produced as the summary of $x$ with a suitable further observation, then $g_z(x)=0$ by nonnegativity. In particular full extendibility of this kind forces the original cost to be squared distance everywhere. Symmetry of the original costs also suffices, by averaging the midpoint identity with actions $x$ and $y$.

## 5. Three attempts to break the argument

**Unbalanced compression.** On $[0,1]$ use $c(x,z)=x^4-z^4-4z^3(x-z)$. Convexity gives nonnegativity, and the arithmetic mean preserves every comparison. Yet the two costs at the summary of 0 and 1 are $3/16$ and $11/16$. For mass $t$ at 1 the true optimum is $t-t^4$. At $t=1/4$ this is $63/256$ while the pair formula predicts $84/256$. This is an example of a [Bregman loss](https://arxiv.org/abs/0711.3242). Preserving all later comparisons alone leaves room for nonlinear alternatives.

**Direct cost at a boundary.** Use $`c(x,z)=(x-z)^2+x\mathbf 1_{\{z=0\}}`$ on the same interval. The extra cost is affine in the input for each action. The ordinary midpoint preserves comparisons and balances both inputs because a nontrivial midpoint is positive. Every aggregate optimum obeys (1), but $c(1,0)=2$ and $c(0,1)=1$. One cannot silently identify the direct cost table with the inferred geometry.

**Finite capacity.** For fixed actions $z,w$ the values of $c(x,z)-c(x,w)$ must be closed under averaging. A finite set with two distinct values cannot have this property. All rows must therefore differ by additive constants only, and the zero diagonal and nonnegativity force $c=0$ throughout. If the summary comparison is allowed absolute error $\epsilon$, two closest distinct values force $\epsilon$ at least half their separation. No balance assumption is needed for this obstruction.

The exact result concerns an ideal family of arbitrarily repeatable summaries. It shows why an observer trying to preserve all future cost comparisons fairly could construct Euclidean coordinates, and why any fixed finite observer has to lose something. **It leaves open whether a real observer's costs satisfy these requirements even approximately.** It does not derive physical space, quantum probabilities, or the demand for balanced loss from finite capacity.

[Finite summary limits](Capacity.md) · [An incompatible information rule](Split.md) · [Small-group error test](Error.md) · [Related coordinate-free criterion](README.md) · [Formal dependencies](../../../../papers/records-2026-12-25/Inside-R124/Shape/Merge-log.txt)
