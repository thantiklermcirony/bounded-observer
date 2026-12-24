[All studies](../../README.md) · [Original source](../../../../papers/records-2026-12-25/Inside-R124/Shape/Cap.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#holding)

# How close can a bounded observer get to the information law?

**Daniel John Murray · Bounded Observer R124 · Research draft · 25 December 2026**

[Overview](../README.md) · [Why this law](Split.md) · [Lean steps](../../../../papers/records-2026-12-25/Inside-R124/Shape/Cap.lean) · [Replay](../../../../papers/records-2026-12-25/Inside-R124/Shape/cap.py)

A lossless information score assigns a fair distinguishable bit one unit. It can charge an arbitrarily large price for declaring an event impossible when it happens. Suppose no mistake can ever cost more than $B$. Exactly how much of the ideal law must fail?

## 1. Exact minimax error

Fix $d\ge 1$ and $0\le B<\infty$. Consider all finite ensembles $E=(p_i,\rho_i)$ on a $d$-level quantum system, or on a classical alphabet of size $d$. Fix a single table of costs $0\le c(\rho,z)\le B$ for all preparations and reports. Require a zero-cost action for each known state. Define
$$
 V_c(E)=\inf_z\sum_i p_i c(\rho_i,z),\qquad
 \chi(E)= S(\bar\rho)-\sum_i p_i S(\rho_i),\quad \bar\rho=\sum_i p_i\rho_i .
$$
Here $S$ is entropy in bits. The table may have arbitrarily many reports. It must be fixed before seeing the ensemble. No continuity, grouping or convexity of competitors is required.

**Theorem.** With $t=2^{-B}$ and $Z=1+(d-1)t$,
$$
 \boxed{\displaystyle \min_c\ \sup_E |V_c(E)-\chi(E)|=\log_2 Z=:\delta.} \tag{1}
$$
The same formula holds if tables must have affine differences between actions, exact grouping, and an optimal action indexed by the mean. The optimum below always errs downwards. We impose no exact normalization of $V_c$ on binary inputs. The target $\chi$ fixes the units.

### Necessity

Take $d$ orthogonal pure states with probabilities $(1,t,\ldots,t)/Z$. Always use an action free for the first state. It costs at most $B(d-1)t/Z$. Their entropy is exactly $\log_2 Z+B(d-1)t/Z$. The gap is at least $\delta$ for **any** table. This one ensemble already supplies the lower bound in both theories.

### Attainment

Use actions given by positive matrices $Q$ with $Q\ge tI$ and $`\mathrm{tr}\,Q=Z`$. Their eigenvalues are at most 1. In the classical problem use diagonal matrices. Write
$$
 L_Q=-\log_2 Q,\quad h(\rho)=\min_Q {\rm tr}(\rho L_Q),\quad
 c(\rho,Q)={\rm tr}(\rho L_Q)-h(\rho).
$$
All minima exist by compactness. The observable $L_Q$ takes values in $[0,B]$. Its expected loss above the optimum on a known preparation also lies in this range. A report named by a state can be any one minimizing matrix for that state. Naming reports this way retains all required optima. Minimizing the average gives
$$
 V_c(E)=h(\bar\rho)-\sum_i p_i h(\rho_i).
$$
Grouping follows by cancellation. The observable implements the raw loss in expectation under the usual projective measurement rule. The subtracted optimum is a regret baseline depending on the input state. It need not be observable from a single specimen.

First, $Q=tI+(1-t)\rho$ is allowed and has each eigenvalue at least the corresponding eigenvalue of $\rho$ in their common basis. Thus $h(\rho)\le S(\rho)$. Second, writing $\sigma=Q/Z$ gives
$$
 {\rm tr}(\rho L_Q)= S(\rho)+D_2(\rho\Vert\sigma)-\delta
$$
where $D_2$ denotes ordinary relative entropy with logarithms to base two. Its nonnegativity gives $h(\rho)\ge S(\rho)-\delta$. Therefore $0\le e=S-h\le\delta$ and
$$
 \chi(E)-V_c(E)=e(\bar\rho)-\sum_i p_i e(\rho_i).
$$
This proves the absolute upper bound. For the sign, $e(\rho)=\delta-\min_{\sigma\ge tI/Z}D_2(\rho\Vert\sigma)$ where $\sigma$ has trace one. The minimum is convex in $\rho$ by mixing minimizers and using [joint convexity of relative entropy](https://arxiv.org/abs/quant-ph/0604206). Hence $e$ is concave. This completes (1).

For computing $h$, diagonalize $\rho$ with eigenvalues $r_i$. Pinching $Q/Z$ in this basis cannot increase relative entropy, by [data processing](https://arxiv.org/abs/1512.06117). In the diagonal optimization the minimizing entries are $q_i=\max(t,\alpha r_i)$ with $\alpha$ chosen so their sum is $Z$. On free entries the derivatives of the log objective are constant and on clipped entries the marginal gain is no greater. For $B=0$ take $Q=I$.

**Example.** For $d=2$ and $B=8$, the test weights are $256/257,1/257$. The ideal score exceeds any bounded optimum by at least $\log_2(257/256)\simeq0.005625$ bits on that pair. Formula (1) guarantees a table that does this well on every quantum ensemble, including incompatible preparations. For an error tolerance $\eta>0$ and $d>1$, the exact minimum cap in this class is
$$
 \max(0,\log_2[(d-1)/(2^\eta-1)]) .
$$

## 2. Another limit appears when reports are finite

Take the quantum problem with $B>0,d\ge2$ and only $M$ reports. **No such table attains (1).** More precisely set
$$
 u=\sqrt{1-M^{-1/(d-1)}},\qquad
 a_M=\frac{1-u}{1+u}.
$$
Then
$$
 \boxed{\sup_E |V_c(E)-\chi(E)|\ \ge\
 \delta+\frac BZ \min(t,a_M).} \tag{2}
$$
This is a lower bound. Optimality at fixed $M$ remains open.

**The cost of a shared free report.** Suppose distinct pure rays $x,y$ are both free under one report. Put $v=|\langle x,y\rangle|$ for unit vectors, and $a=\min(t,(1-v)/(1+v))$. Some mixture $\omega$ of these two rays has nonzero eigenvalues $1/(1+a),a/(1+a)$. Indeed as the weight goes from zero to one half the smaller eigenvalue varies continuously from zero to $(1-v)/2$. In an eigenbasis of $\omega$, use the same target mean as before, with spectrum $(1,t,\ldots,t)/Z$ and largest eigenvalue on the first eigenvector of $\omega$.

Prepare the original two pure states in this mixture with total weight $(1+a)/Z$. This fills the first target eigenvalue exactly and uses $a/Z\le t/Z$ of the second. Fill the remaining diagonal weights with pure basis states. **All preparations are pure**, so the entropy price depends only on the target mean. The shared report costs at most $B[1-(1+a)/Z]$. The gap is at least $\delta+Ba/Z$.

**Covering.** The free sets of the $M$ reports cover all rays. If every two rays within each set had absolute overlap strictly above some $w>u$, choosing one representative per nonempty set would cover the rays by $M$ caps of overlap at least $w$. A cap has normalized volume $(1-w^2)^{d-1}$. To see this, normalize a vector of independent circular complex Gaussians. Its first squared coordinate is one exponential variable divided by the sum of $d$ independent unit exponential variables. Conditioning on the remaining sum gives the displayed tail probability. The total volume of those caps would be less than one. Thus for every $`u<w<1`$ some report is free on a pair with overlap at most $w$. Let $w$ decrease to $u$ in the preceding bound. No measurability of the cost table was required. This proves (2).

**Approaching (1).** Use a finite operator-norm $\epsilon$-net of the compact set of $L_Q$ from section 1. Subtract the minimum over that same finite list for each known state. The new $h$ is between the old $h$ and $h+\epsilon$ pointwise, so the two ensemble prices differ by at most $\epsilon$. The cap is unchanged. Finite devices can approach the optimum arbitrarily closely as $M$ grows.

## 3. What is being bounded?

$B$ is a bound on a regret, in the units set by a fair bit. It is neither a number of register bits nor an energy measured in joules. $M$ counts available reports. A finite Hilbert dimension still allows infinitely many preparation directions. The finite-report penalty uses that fact. A restricted physical source need not offer the required preparations.

Equations (1) and (2) compare decision costs to the Holevo quantity. A single measurement need not extract that quantity as readable classical information. Neither bound is a universal lower limit on scientific error. The [formal file](../../../../papers/records-2026-12-25/Inside-R124/Shape/Cap.lean) verifies scalar and finite-sum steps including the necessary Gibbs error, spectral bounds and regret comparisons. Matrix optimization, joint convexity and the covering argument are written proofs. The [numerical replay](../../../../papers/records-2026-12-25/Inside-R124/Shape/cap.txt) tests both constructions. Priority and independent peer review remain open.
