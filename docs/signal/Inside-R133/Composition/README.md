[All studies](../../README.md) · [Original source](../../../../papers/signal-2026-12-25/Inside-R133/Composition/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#signal)

# Can the better record cost less?

**Daniel John Murray · Bounded Observer R133 · Conditional result and a finite counterexample**

[Lean derivation](../../../../papers/signal-2026-12-25/Inside-R133/Composition/Composition.lean) · [Dependencies](../../../../papers/signal-2026-12-25/Inside-R133/Composition/Composition-log.txt) · [Rational checks](../../../../papers/signal-2026-12-25/Inside-R133/Composition/check.py) · [Transcript](../../../../papers/signal-2026-12-25/Inside-R133/Composition/check.txt)

A reader has two ways to write a distinction. One separates every sufficiently close phase pair better. Must that one draw at least as much charge from the supply?

**If yes for the specified family, the complete response to a reversible mark is quadratic.** Cost comparisons at a single launch suffice. Two branches cannot force the result. Three suffice, including an option to do nothing.

**Conservation allows the answer to be no.** On the 17-site model from R132, changing how often the writer acts separates adjacent alternatives better at $55/56$ of the old mean charge. The test needs kicks no larger than two steps. The older second-copy rule still passes all tests confined to the eight-step radius of that example.

## 1. Define a record without a kinetic law

Fix a target charge observable, one normalized launch $\psi$ and a reversible mark $U$. Let $F_j$ be the finite mean target charge on $U^j\psi$ for each integer $j$. The target can be part of a larger system on which $U$ acts. For any finitely supported probability law $p$ on the integers with zero mean, use the isometry

$$
\psi\longmapsto\sum_k\sqrt{p_k}\ U^k\psi\otimes |k\rangle .
$$

The branches have orthogonal labels. Prepare them **coherently**. A classical random kick whose label has dephased before reading would lose the phase information used here. Ignoring the label gives the mean target charge change

$$
C(p)=\sum_k p_k F_k-F_0.
$$

This is the part paid by a compensating supply in the closed example. It excludes the costs of controlling the mark, resetting the memory and acquiring the launch. A common additive zero cancels and an unknown common positive gain preserves all cost comparisons.

On a phase eigenstate of $U$ with eigenvalue $e^{ix}$ the outgoing memory alone is the pure vector $m_p(x)=\sum_k\sqrt{p_k}e^{ikx}|k\rangle$. The squared separation between two such memories, with phase difference $t$, is

$$
S_p(t)=1-|\langle m_p(x),m_p(x+t)\rangle|^2
=\sum_{k,l}p_k p_l(1-\cos((k-l)t)).
$$

One test projects onto the first memory ray. It never rejects the first alternative. Its chance of rejecting the second is exactly $S_p(t)$. This comparison is meaningful without assigning a metric to physical space. It requires a common phase calibration. The phase probes need not be the state on which charge is assessed. In particular, an eigenstate itself would exhibit no change of target charge.

## 2. A proposed order and its exact consequence

**Local order.** If $S_p(t)>S_q(t)$ for all sufficiently small nonzero phase differences, require $C(p)\ge C(q)$ at the fixed launch. The neighbourhood can depend on the pair of records. The ideal version needs arbitrarily close calibration phases or an independently justified continuous mark response. A finite phase grid alone does not give this premise.

Let $v_p=\sum_k k^2p_k$. Expanding the cosine at zero and using centering gives $S_p(t)=v_p t^2+O(t^4)$. Thus $v_p>v_q$ suffices for strict separation near zero. Local order asks only about ranking. It says nothing explicit about the functional form of the charge.

**Theorem.** Local order for all centered records with at most three branches is equivalent to

$$
F_j=F_0+\ell j+g j^2,\qquad g\ge0.
$$

In that case all centered finite records obey local order. No lower bound on the sequence is needed for the implication.

**Proof.** Put $g=(F_1+F_{-1})/2-F_0$ and $\ell=(F_1-F_{-1})/2$. For integer $n\ge1$ write the mark with three possible branches $+n,-1,0$ and weights

$$
w=\frac{v}{n(n+1)},\qquad nw,\qquad 1-(n+1)w,\qquad 0\le v\le n .
$$

Its mean kick is zero, its variance is $v$, and its charge is $v x_n$ where

$$
x_n=\frac{F_n-F_0+n(F_{-1}-F_0)}{n(n+1)}.
$$

At $n=1$ this gives $x_1=g$. Use that record at $v=1/2$ as a reference. Compare with the $n$ record at $v=(1-\delta)/2$ and $(1+\delta)/2$ for $0<\delta<1$. Local order gives

$$
(1-\delta)x_n\le g\le(1+\delta)x_n.
$$

Hence $x_n=g\ge0$. Rearranging recovers the claimed formula for positive $n$. The reflected marks $-n,+1,0$ recover the other ray. The converse follows because a quadratic gives $C(p)=g v_p$ for every centered law and strict local separation entails $v_p\ge v_q$ by taking the small-phase limit. This proves both directions.

For the ordinary unread mark giving $\pm1$ equally, write $G_j=(F_{j+1}+F_{j-1})/2-F_j$. Then $G_j=g$ everywhere, so the second independent copy costs exactly the first. This reaches the R132 conclusion without postulating a relation between successive copies. It trades repeated translated launches for a larger choice of coherent writing operations. Neither experiment is physically free.

## 3. Two branches really are insufficient

Every nontrivial centered two-branch record has kicks $+a,-b$ with $a,b$ positive integers and weights $b/(a+b),a/(a+b)$. Its variance is $ab$. For any $k>0$ let

```math
F_j=j^2+k\,\mathbf{1}_{j\ne0}.
```

This charge has a floor. Every such nontrivial binary mark costs $ab+k$. The identity costs zero. The entire local order for binary marks is respected, including comparisons with tied variance. Yet $(G_2+G_0)/2-G_1=k>0$. A shift on the integer basis with this diagonal charge realizes the orbit from label zero. The phase calibration can be understood as a family of controlled phase inputs, or via the continuous spectral representation of the bilateral shift. Individual exact phase rays need not be normalizable in that representation.

The silent branch is decisive. It allows a large mark to be diluted while retaining coherence. This counts the number of distinct kick labels in a single writing operation. Randomly choosing which binary experiment to do and discarding the choice need not preserve the same memory.

## 4. How close is sufficiently close?

If $D$ is the largest difference between kick labels, direct bounds on $1-\cos u$ give

$$
v_p t^2(1-D^2t^2/12)\le S_p(t)\le v_p t^2 .
$$

Indeed the Taylor error below $u^2/2$ is at most $u^4/24$, and $(k-l)^4\le D^2(k-l)^2$. The comparison in section 2 therefore works throughout $0<|t|\le T$ if

$$
(n+1)^2T^2<12\delta/(1+\delta).
$$

On a finite phase grid the ranking can be checked directly. Assuming the charge order only for these tested comparisons, allow additive error $e$ on each of the two inequalities **after** doubling costs. For per-cost measurement errors bounded by $\eta$ one may use $e=4\eta$ for an observed comparison carried over to true costs. Then

$$
|F_n-F_0-\ell n-g n^2|\le n(n+1)\frac{\delta g+e}{1-\delta}
$$

with $g,\ell$ defined from true means. Multiply $|x_n-g|$ by $1-\delta$ and use the upper or lower comparison according to its sign. The reflected test gives the same bound for $-n$. Arbitrarily small $\delta$ and fixed grid resolution are incompatible with the displayed sufficient condition. A finite observation cannot certify the full theorem.

## 5. A conserving writer that beats the proposed order

Use labels $j=-8,\ldots,8$ cyclically, a positive span allowance $B$ and $g=B/10$. At $m=|j|$ take the R132 charge profile

```math
F_j=g\,m(8-m)(8m+1)/63 .
```

Each matched label consists of target charge $F_j$ and supply charge $B-F_j$. Both are nonnegative. The shift $U$ permutes those matched labels and acts as identity off their span. The memory labels carry equal zero charge. Hence the controlled shifts commute with total charge. Assume coherent preparation of the matched labels and Fourier alternatives in the degenerate shell.

At initial label zero compare the original equal $\pm1$ mark $A$ and a three-branch mark $B'$ with $(+2,-1,0)$ weights $(3/16,3/8,7/16)$. Both are centered.

| Quantity | Original | Three branches |
|---|---:|---:|
| Kick variance | $1$ | $9/8$ |
| Mean target charge increase | $g$ | $55g/56$ |
| Net change of total charge | $0$ | $0$ |

For $x=\cos t$ subtraction gives the exact difference

$$
S_{B'}(t)-S_A(t)=(1-x)(36x^2-7x-13)/64 .
$$

At the adjacent Fourier spacing $t=2\pi/17$, the elementary bounds $3<\pi<22/7$ and $1-t^2/2\le\cos t\le1-t^2/2+t^4/24$ put $`0.93<x<0.94`$. The difference exceeds $0.01$. It remains positive for all smaller nonzero spacings. The charge saving is $B/560$. Errors strictly below $B/1120$ per mean charge and $1/200$ per separation probability preserve both signs if treated as simultaneous absolute bounds. At a quarter-turn of the continuous calibration family the ordering reverses. The comparison is local.

The [calculation](../../../../papers/signal-2026-12-25/Inside-R133/Composition/check.txt) also checks the R132 second-copy inequality on every centre from $-6$ to $6$. It first fails on the positive side at centre 7, requiring a reading at step 9. Thus the new order can fail **inside a region that passes every available old test**. The measured quantity must distinguish target from supply. A meter seeing only their sum cannot perform this comparison.

## 6. Why ordinary processing of a record cannot force the result

One might require only that discarding part of a record cannot increase its assigned charge. Here is a precise version. Suppose a single phase-independent isometry can transform $m_p(x)$ to $m_q(x)\otimes h(x)$ throughout an interval, discarding the auxiliary pure vector $h(x)$. This expresses exact recovery of one pure memory from the other in the isometric model. Compare the general [pure-state transformation criterion](https://arxiv.org/abs/quant-ph/0307227).

For the finite harmonic families used here such recovery holds exactly when $`p=q*r`$, convolution with a probability law $r$ on integer labels. To see necessity, project the isometry onto a nonzero chosen coordinate of $m_q$ and divide by its phase and magnitude. This gives $h(x)=\sum_s h_s e^{isx}$ with finitely many vector coefficients. Taking inner products at $x$ and $x+t$ gives the characteristic function of $p$ as that of $q$ times $\langle h(x),h(x+t)\rangle$. This identity of finite trigonometric polynomials extends from an open set to every $x,t$. Average over $x$ for a full turn. The multiplier is now $`\sum_s\|h_s\|^2 e^{ist}`$, with nonnegative weights summing to one. Compare coefficients. Conversely, map each occupied label $k$ to the normalized sum of $|a,b\rangle$ with $a+b=k$ and amplitudes $\sqrt{q_a r_b}$. Different totals yield orthogonal vectors. This maps $m_p$ to $m_q\otimes m_r$.

Since both laws are centered, $r$ is centered. Every convex charge sequence then has $C(p)\ge C(q)$ by conditioning on the first kick and applying convexity to the added kick. For example $F_j=j^4$ satisfies this requirement, even at every translated launch, but its second-copy excess is 6 everywhere. A phase-dependent reader tailored to each pair has more freedom than one common recovery channel. The new comparison principle is a physical bet beyond exact processing and conservation. Its failure could reflect a trade between local resolution and discrimination of distant alternatives.

## 7. An optimized reader can hide the wrong dynamics at every precision

Asking for the cheapest way to reach a local resolution is a different question from requiring every record to respect the order. There is an exact obstruction even with unlimited choices of resolution.

Take $0<\epsilon\le1$ and compare two possible charges at a common launch,

```math
F_j=j^2,\qquad \widetilde F_j=j^2+\epsilon\,\mathbf{1}_{j\ {\rm odd}}.
```

Both are convex on the integers. For the second, $G_j=1+\epsilon$ on even sites and $1-\epsilon$ on odd sites. Hence the second-copy excess on odd sites is $2\epsilon>0$. Every centered record of variance $v$ costs at least $v$ in both models. For **any** finite $v\ge0$ choose an even integer $n>0$ with $n^2\ge v$. Use total weight $v/n^2$ split equally between $-n,+n$ and assign the remainder to zero. This costs exactly $v$ in both models and has the required local separation coefficient. Consequently the entire minimum charge curve for that coefficient is identical, whether the requirement is equality to $v$ or at least $v$. Even one common optimal design can be exhibited for each requested precision.

More generally a nontrivial centered law with positive kick flux $m=\sum_{a>0}a p_a=\sum_{b>0}b p_{-b}$ decomposes into zero and the centered two-branch laws of section 3. Use weight $(a+b)p_a p_{-b}/m$ on each pair. Summing each coordinate recovers its probability. Both variance and mean charge are linear in those weights, so the charge per variance is a weighted mean of the pair ratios with weights proportional to $ab$ times the pair weights. Conversely every pair can be diluted to any variance $`0<v\le1`$. Thus the optimized charge infimum on this small range is automatically linear whenever the infimum of pair ratios is finite. A straight line in such a plot carries very little evidence for the proposed dynamics.

This obstruction concerns the infinitesimal coefficient. A finite phase span may reveal aliasing, and costs for large coherent kicks could exclude the construction. The operational lesson is to compare **different ways to write** the same distinction, including those a cost-minimizing observer would never choose.

## Verification boundary

Run **python -B check.py** and **lean -j4 -DwarningAsError=true Composition.lean** with the project's mathlib environment. [Lean](../../../../papers/signal-2026-12-25/Inside-R133/Composition/Composition.lean) proves the charge formulas, the full bilateral quadratic implication from the two normalized comparison families, the second-copy conclusion, tolerance inequality, binary counterexample arithmetic and finite-ring separation and discount bounds. It takes the scalar comparison inequalities as premises. The memory construction, phase expansion, interpretation of local order, convolution equivalence and physical realizability discussion are written arguments. The [script](../../../../papers/signal-2026-12-25/Inside-R133/Composition/check.py) uses exact rationals including the interval certificate at the adjacent phase. No physical trial has been run.
