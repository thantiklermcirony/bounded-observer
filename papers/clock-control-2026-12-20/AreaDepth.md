# How long does it take to hide one more bit at an edge?

[Area correction](AreaNotice.md) · [Parallel review](AreaReview.md) · [Schedules and endpoint test](AreaDepth.py) · [Results](AreaDepth.txt)

The parallel review asks whether a local preparation of limited duration could explain an area **bound** while still allowing signs. There are two answers. One measures which records a phase can see. The other measures how far the preparation could have travelled. Both can matter even when every link probability stays unchanged.

## 1. Replace alphabet size by the entropy actually used

Assume the [connected flat case](../inside-2026-12-20/CORRECTION.md), including complete compatible interiors and conditional product probabilities. Within each occupied label $e$, assume all dependence of the phase on both sides factors through a local record $X_e(r)$ on the first side. The amplitude there can be written as a product of one factor per side times a unit complex number $u_e(X_e(r),c)$.

**[P]** For entropy in bits,

$$
 0\le S(R)-H(e)\le H(X\mid e).
$$

Indeed grouping the first side into disjoint normalized vectors $|x\rangle$ gives the conditional state $\sum_x\sqrt{p_x}|x\rangle|v_x\rangle$ with normalized opposite vectors. The reduced state on the first side has diagonal $p_x$. Its eigenvalues give the conditional entropy. In an eigenbasis expansion the diagonal entries are mixtures of the eigenvalues with coefficients the squared magnitudes of a unitary. Concavity of $-t\log_2 t$ in each row and unit column sums imply the bound. Equality on the right holds exactly when the occupied $v_x$ are mutually orthogonal within each label. Strict concavity requires that each original basis vector with positive weight mix only equal eigenvalues, hence the reduced state is diagonal. Average over labels.

A sign conditioned on a rare bit costs at most the binary entropy of that bit. A phase using several records costs at most their joint conditional entropy, which can be much lower than the sum of the logs of their alphabet sizes. For a uniform opposite bit and a controlled minus sign, the two opposite vectors are orthogonal, so the binary bound is sharp for every bias. If magnitudes also change, apply the more general rank calculation in [AreaRuns](AreaRuns.md) with the actual support.

## 2. Preparation time as an independent restriction

Use a fixed partition of a finite tensor product. Start with a pure state and include all registers and local controls. Apply $D$ layers of disjoint unitary gates. A gate inside one side leaves the entanglement unchanged. A crossing gate acts on parts of dimensions $a,b$ on the two sides. It changes the entanglement by at most $2\log_2\min(a,b)$. Indeed the remainder on the first side is untouched by this gate. By subadditivity and the entropy triangle inequality its entropy differs from that of the entire side by at most $\log_2 a$ before and after. Repeat on the other side using purity. Compare the general subject of [entangling capacities](https://arxiv.org/abs/1507.05260).

**[P]** If at most $m$ gates cross per layer and each has smaller side dimension at most $q$, then

$$
 S_{\rm final}(R)\le S_{\rm initial}(R)+2Dm\log_2 q.
$$

When the initial state has one product per orthogonal boundary label its initial entropy is the initial label entropy. For a vertex boundary with bounded gate capacity per vertex, bounded depth independent of region size and an initial label count growing at most exponentially in boundary size, this proves an area bound in units of that boundary. No Euclidean embedding is involved. This bound does not fix entropy per physical area, compare the final label entropy with the initial one or control preparation for unbounded time.

## 3. A sharp finite obstruction on the signed chains

Use the two chains in [the correction](../inside-2026-12-20/CORRECTION.md) with logical bits for the two echo classes. A logical basis vector is the normalized positive conditional superposition within a class. Each is invariant under the private turns. The initial state on all $2n$ links is a product of equal superpositions of these two vectors. Put the sites in path order $-n,\ldots,-1,1,\ldots,n$ and match $-i$ with $i$. Allow disjoint adjacent two-link gates in each layer, with product ancillas, no shared control randomness and no postselection. The target adds a minus sign for each matched pair with two ones. This factors into $n$ maximally entangled logical pairs.

**[P]** Any exact preparation has depth at least $n$. Depth $2n-1$ suffices while preserving every original configuration weight at every layer.

The two outer sites are $2n-1$ steps apart. With depth below $n$, the two backwards regions of influence are disjoint. Products of endpoint observables pulled back through the circuit therefore factor in expectation in the product input. In the target a computational measurement at the left end and a plus/minus measurement at the right end give identical fair bits. Indeed for logical zero on the left the other state is plus, and for one it is minus. Take the same fixed binary readouts on both models, assigning any unused subspace locally. No independent pair of outputs can reproduce that joint distribution.

To attain the upper bound, on tick $2j-1$ apply the controlled sign to the two middle sites for $j=1,\ldots,n$. In the following ticks exchange the two new halves with their outward neighbours until they reach distance index $n-j+1$. Earlier pairs are two sites ahead while moving and stop one place farther out. Each new pair has two empty middle sites, meaning sites still in their initial plus states. All simultaneous gates are disjoint. Each operation can act on the logical subspaces and as the identity on their orthogonal complement, respecting private turns. Every logical basis string retains the same absolute amplitude. The class supports are disjoint, so the physical configuration weights are unchanged too.

**[P] Robustness.** The minimum total variation distance between the target endpoint distribution and any product distribution is exactly $\sqrt2-1$. Write $a=\sqrt{pq}$ and $b=\sqrt{(1-p)(1-q)}$ for endpoint zero probabilities $p,q$. Then $a+b\le1$ by Cauchy–Schwarz. Overlap with the target is

$$
 \min(1/2,a^2)+\min(1/2,b^2).
$$

Increase $b$ to $1-a$ for an upper bound. On the interval where neither term is capped, convexity puts the maximum at an endpoint. On either outer interval one term is constant and the other grows toward that inner interval. The maximum is $1/2+(1-1/\sqrt2)^2$, attained at $p=q=1/\sqrt2$. Subtract from one. This is a sharp bound for that endpoint test alone. A preparation at smaller depth cannot get closer, even with arbitrary local detector bias obeying the same independence assumptions.

**Scope.** Correlated inputs, longer-range gates, coordinated random controls or conditioning on joint outcomes can invalidate the light-cone argument. The lower bound certifies a cost of preparing these correlations from independent links. It is not by itself an entanglement witness. The [checks](AreaDepth.py) test the schedule through 128 pairs, every logical amplitude through six pairs, and the endpoint distribution.

## 3. How much can a nearly pure block hide?

The [review](AreaReview.md) found a factor of two in the small-deficit estimate in [section 3](../inside-2026-12-20/CORRECTION.md). We can account for it directly. Let $\rho$ be one normalized block of rank at most $d\ge 2$ and let $\varepsilon=1-\mathrm{tr}(\rho^2)$. For $0\le\varepsilon\le1/2$, put

$$
 q=\frac{\varepsilon}{1+\sqrt{1-2\varepsilon}}.
$$

**[P]** The entropy in bits obeys $S(\rho)\le h_2(q)+q\log_2(d-1)$, with equality for rank at most two when $d=2$. Here $h_2$ is binary entropy.

Let $w$ be the total probability outside the largest eigenvalue. The sum of squares of the eigenvalues is at most the largest eigenvalue, so $w\le\varepsilon\le1/2$. The squares of the remaining eigenvalues sum to at most $w^2$. Hence $\varepsilon\ge 2w(1-w)$, which gives $w\le q$ on this branch. The entropy at fixed $w$ is greatest for an even tail. Its upper bound $h_2(w)+w\log_2(d-1)$ increases up to $1-1/d$, which is at least $1/2$. Substitution gives the result. For two eigenvalues the tail has a single entry and both inequalities are equalities.

For fixed $d$, $q/\varepsilon$ tends to $1/2$ as $\varepsilon$ decreases to zero. Since $h_2(x)$ is asymptotic to $x\log_2(1/x)$, the previous upper estimate divided by this one tends to two. Binary spectra attain the leading term even for larger allowed $d$. This improves a bound on hidden entropy. It does not halve the entropy of a measured state. For a collection of blocks, apply the tighter estimate only in its stated range, use the earlier bound elsewhere, and average with the actual label probabilities.
