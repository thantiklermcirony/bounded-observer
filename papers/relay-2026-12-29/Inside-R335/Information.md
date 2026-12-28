# How many different readings must a device retain?

**R335 supplement · Proposed proof for independent scrutiny**

[Scales and the experiment](Scales.md) · [Guide](README.md)

A different quantum device may be built for each finite list of possible dial settings. Its dimension may grow arbitrarily fast. Two restrictions still give a limit on its ability to reproduce the rankings.

* Each site has a bounded number of possible readings **at any one setting**. The numbers themselves may change freely with the setting and with a shared seed.
* Alternatively, the real readings can take arbitrarily many values, but the mutual information between each pair of readings, conditional on the shared seed, is uniformly bounded.

Either restriction suffices separately. The proposed conclusion for $I>1/2$ is that a uniformly accurate family of devices would have to escape both bounds. The argument below is on paper. The Lean checks for other parts of R335 do not certify it.

## 1. Settings and statement

Use the angular target, isolated sites and independent shared randomness of [Scales](Scales.md). For each finite experiment one state and all local response rules are fixed before sampling settings. A local measurement depends on the seed and its own numerical setting only. It does not learn the range from which its setting was drawn. Conditioned on the seed, allow arbitrary local quantum measurements. The proof uses a state vector and commuting effects across distinct sites. A density operator can be purified. All random choices and conditional probabilities are assumed measurable.

Choose $T>1$ and use the $2^h$ numerical settings $T^s$ for integers $0\le s<2^h$. The root is the entire list. Recursively split each block into its lower and upper halves. At a split denote those halves by S and L. Each site samples an index uniformly and **independently** within its assigned half. Average over the three positions of a lone S to obtain its strict-middle probability $Z$, and similarly obtain $V$ for a lone L. A tie is never a strict middle. We seek one split, common to the entire population of seeds, with small $Z-V$.

Suppose at most $R$ output values are possible at each site for each index and seed. For arbitrary integers $K\ge2$, $n,H\ge1$ and $h\ge nH$, some split satisfies

```math
Z-V\le\frac23+\underbrace{\frac{24R}{K}
 +12KR\sqrt{\frac3n}+\sqrt{\frac{2^n}{H}}}_{\mathcal E(R,K,n,H)}. \tag{1}
```

There is no dimension term. The list size required by the estimate can be very large.

For permitted uniform absolute error $e$ in each target middle probability, [Scales](Scales.md) gives $Z-V\ge A_T-B_T-2e$ at every split, with $A_T-B_T\to\alpha=\arccos(-I)/\pi$ as $T\to\infty$. This uses triples with independently varying settings even inside one half. Hence at any fixed $R$, if devices achieving error $e$ exist for every such finite list, then

$$
2e\ge\alpha-\frac23.
$$

Indeed choose $K$ large, then $n$ large, then $H$ large, and request a list with $h\ge nH$. Finally send $T$ to infinity. The order matters. Section 5 gives the corresponding bound for a pair information budget.

## 2. A partition of settings with a useful averaging property

Fix the seed temporarily. At site $i$ and index $s$, number the possible outputs by $k=1,\dots,R$. Pad missing slots by zero effects and arbitrary real values. Write $E_{isk}$ for the positive operator for slot $k$, $r_{isk}$ for its score, and $\psi$ for the unit state vector. Define a vector with $3R$ components in a direct sum of realified Hilbert spaces,

```math
f_s=(E_{isk}\psi)_{i,k},\qquad
\|f_s\|^2\le \sum_{i,k}\langle\psi,E_{isk}\psi\rangle=3.
```

Here $0\le E\le1$ implies $E^2\le E$. We use no common coordinate system for different seeds. For a block $B$, write $\mathbb E_B$ for the uniform average of its indices. Partition $B$ into at most $m$ cells, which need not be intervals. Replace each vector by its own cell's mean. Let $F_m(B)$ be the maximum average squared norm of these means over the finite set of partitions. It is between 0 and 3. A fixed ordering breaks ties measurably.

Let $F(d,m)$ average $F_m(B)$ over seeds and uniformly over blocks at depth $d$. It is nondecreasing in $m$ and in $d$. Restricting the same partition to each child and recomputing its cell means cannot decrease the averaged squared norm, by convexity. Along the $n+1$ points $(d,m)=(jH,2^j)$ there is consequently a stretch beginning at $(d,m)$ with

$$
F(d+H,2m)-F(d,m)\le3/n. \tag{2}
$$

For each depth-$`d`$ block and seed, fix a maximizing partition into at most $m$ cells. Call that block the parent region. Keep its partition fixed for the whole stretch. For each $s$ write $g_s$ for the mean of $f$ on its cell **in that parent region**. It is produced by actual POVMs, obtained by averaging the original effects slot by slot inside the cell. The score $r_{isk}$ is still taken from the actual index $s$.

At a descendant block $B$ in this stretch define

```math
\Delta_B=F_{2m}(B)-2\mathbb E_B\langle f_s,g_s\rangle
                     +\mathbb E_B\|g_s\|^2.
```

For **every** subset $D\subseteq B$,

```math
\left\|\mathbb E_B\,\mathbf1_D(s)(f_s-g_s)\right\|^2\le\Delta_B. \tag{3}
```

To see this, split the inherited cells by membership in $D$. This gives at most $2m$ cells. Denote their new means of $f$ by $b_s$. The left side is unchanged on replacing $f_s$ by $b_s$. It is bounded by $`\mathbb E_B\|b_s-g_s\|^2`$ by Cauchy–Schwarz. Expand this square. The cross term is unchanged because $g_s$ is constant on each new cell, and the first term is at most $F_{2m}(B)$. This also proves $\Delta_B\ge0$.

At any depth $a$ from $d$ through $d+H$ the mean of $\Delta_B$ over its blocks and the seed is $F(a,2m)-F(d,m)\le3/n$. Indeed, averaging the last two terms over a whole parent region gives minus the original cell energy. A single number $\Delta_B$ controls all choices of subset, including choices depending on the seed.

## 3. Replacing measurements without requiring nearby scores

Consider one site sampling from block $B$. Hold the seed fixed. Replace its measurement by the parent-cell average described above. For any one strict-middle event the change in probability is at most

$$
\frac{4R}{K}+2KR\sqrt{\Delta_B}. \tag{4}
$$

First, for each slot $k$ separately, form the empirical distribution of $r_{isk}$ over uniform indices $s\in B$, **without weighting by the probability of slot $k$**. Keep the distinct quantiles at $j/K$, $`1\le j<K`$, as singleton cut points. Each intervening open interval, including either tail, has mass at most $1/K$. Replace each score in an interval by one representative in the same interval. The total number of bins per slot is at most $2K-1$.

Given the two remote scores, comparison can change only if one of them belongs to the same nonsingleton interval as the local score. For each slot at most $2/K$ of the indices can have this property. The numerical index is independent of the remote scores because the settings were sampled independently and the remote marginal is unchanged by the local measurement. The conditional probability of receiving a particular slot is at most one. A union bound over slots thus costs $2R/K$ for each of the original and replacement laws. A comparison that becomes or ceases to be a tie is covered.

For rounded scores fix a slot and bin. Its index subset is some $D\subseteq B$. The remote event for that score has an effect $G$ with $0\le G\le1$, averaged over remote indices. It is independent of the local numerical index within $D$. Writing $\bar E_{isk}$ for the parent-cell averaged effect, the change in the slot-bin contribution has absolute value

```math
\left|\left\langle
 \mathbb E_B\,\mathbf1_D(s)(E_{isk}-\bar E_{isk})\psi,\ G\psi
\right\rangle\right|\le\sqrt{\Delta_B}
```

by (3) on one component. Sum over fewer than $2KR$ slot-bin pairs and undo the rounding. This proves (4). The procedure may be repeated for the three sites in succession since the intermediate laws still use local measurements and independent choices of numerical index. The rounding in this section is only a comparison of averages for the proof. A device is never given the identity of its block.

## 4. One split with inexpensive replacements and matching cells

Choose a depth uniformly among $d,\ldots,d+H-1$, then a node uniformly at that depth. We will average over these choices to prove existence of a fixed split. The two children are S and L. Across $Z$ and $V$ there are three site replacements from each child. The mean replacement cost in $Z-V$ is at most

$$
24R/K+12KR\sqrt{3/n},
$$

using (4), the bound on the mean of $\Delta_B$ at each child depth and concavity of the square root.

For a block $B$ in the stretch let $p_B$ be its histogram of parent-region cells, normalized to total one and padded to length $m$. At each node

```math
\frac{\|p_S\|^2+\|p_L\|^2}{2}-\|p_{\rm node}\|^2
=\frac{\|p_S-p_L\|^2}{4}.
```

Averaging over nodes at each depth and summing over the stretch telescopes. The histograms have squared norm at most one, so the mean squared difference is at most $4/H$. Hence the mean total variation distance, including seed averaging, is at most $\sqrt{m/H}$.

For each site, conditionally on the seed, maximally couple the two histograms, then sample a uniform index from the chosen cell within each respective half. Use independent couplings at the three sites. The selected indices in any one context are still independent and uniform in their designated halves. The probability of any cell mismatch is at most three times the histogram distance.

On a match the replacement measurement at each site is identical for its two possible indices. Draw the three slots jointly once. There are now six possible real scores fixed before choosing the context. For such an assignment $Z-V\le2/3$. Indeed if every lone S is middle, the L scores must be distinct and the S replacements for the two extreme L scores straddle the central L score. At least one lone L then hits. If any lone S misses, at most two net hits are possible.

On a mismatch $Z-V\le1$ suffices. The match event is independent of the six context choices, so the extra allowance is at most one third of the mismatch probability. Its mean is at most $\sqrt{m/H}\le\sqrt{2^n/H}$. Adding the replacement expense gives (1) on average, hence for some fixed split.

## 5. Real readings with bounded pair information

Drop the bound on output count. Let $U_i$ be the original real score at site $i$ and $\Lambda$ the common seed. For every pair of sites and each **fixed pair of numerical settings**, suppose

$$
\mathsf I(U_i;U_j\mid\Lambda)\le J
$$

in natural logarithm units. This averages over the seed. It measures dependence remaining after the common seed is known. It does not bound the precision of either reading alone.

Choose an integer $Q\ge2$. At each site, index and seed, quantize the original score using the $Q-1$ marginal quantiles, retaining singleton cut points and one representative per open interval as in Section 3. This gives $R=2Q-1$ slots. For each fixed triple of settings change one site's score at a time. When changing $U_i$, the other score being compared is $h_j(U_j)$, where $h_j$ is either the identity **or its already applied rounding map**, with seed and settings understood. A comparison can change only on the event that $U_i$ and $h_j(U_j)$ belong to the same open interval of site $i$'s quantizer.

Let $P$ be the true joint law of the seed and the two original scores. Let $P_0$ retain the seed and draw the original scores independently from their conditional marginals. Under $P_0$, condition on the seed and $U_j$. The threshold $h_j(U_j)$ is fixed, so the event probability is at most $1/Q$. Under $P$ denote the probability by $p$ and under $P_0$ by $q$. The definition of conditional mutual information and the two-event relative entropy inequality give

$$
J\ge D(P\Vert P_0)
\ge p\log(p/q)+(1-p)\log((1-p)/(1-q))
\ge p\log Q-\log 2 .
$$

The middle inequality follows by Jensen's inequality for $x\log x$ separately on the event and its complement. The last uses binary entropy at most $\log 2$. If $q=0$, finite information forces $p=0$.

Six directed comparisons cover the three successive replacements, including any creation or destruction of ties. Thus the cost per strict-middle event is at most $6(J+\log 2)/\log Q$. Apply (1) to the rounded apparatus. For some split the original apparatus obeys

$$
Z-V\le\frac23+\frac{12(J+\log 2)}{\log Q}
       +\mathcal E(2Q-1,K,n,H). \tag{5}
$$

At fixed $J$ choose $Q$ first, then the remaining parameters as before. This gives the same uniform error obstruction, even if the readings are continuous and the dimension grows with every list.

## 6. Limits

The estimates are sufficient bounds, with no claim of useful experimental sizes. They apply to a fixed public list and apparatus while the site settings are chosen independently inside the test ranges. They leave open devices whose output count and conditional pair information can both grow without bound along with quantum resources. They do not assert that such growth would suffice. They impose no lower bound on a single experimental observation. This is a mathematical restriction on families of distributions under stated information constraints.
