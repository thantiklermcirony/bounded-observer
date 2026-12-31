# When agreement can hide erasure

**R520 · Conditional sign tests for changing links · Written appendix**

If a link erases everything, averaging before or after transmission can give exactly the same answer. There is a subtler trap. A different direction can disappear on each trial while the pooled table looks well conditioned. We give a cheap test for strong retention, then a more demanding test for the presence of three independent directions. For the second question **six uses of the same hidden link are sometimes necessary**. This remains true for ordinary quantum channels.

[Numerical and rational checks](blind.py) · [Output](blind.txt)

## 1. What is fixed within a trial?

Use R519's four-level records and the comparison whose mean on independent density matrices is $\mathrm{Tr}(XY)$. Include the calibrated scale correction if the comparison uses another trace unit. The sign bounds below assume ordinary trace units. Let $E,F$ be the departure and arrival averages over the four local Pauli conjugations. Each projects onto the identity and three retained contrasts. The link $T$ is positive, linear and trace preserving.

The context, including the link, both laboratories and any hidden calibration, may depend on the entire past. It must be fixed **before** the private random choices of this trial. The prescribed maps must then act on fresh, conditionally independent copies in the same context. Each use of an average has its own random word. The observer can share a preparation label between arms. Sharing a hidden random outcome or letting the link change in response to the chosen setting can invalidate the test.

For clarity choose coordinates within the departure lab only. Its retained contrasts $B_i$ have ordinary Frobenius norm one, for example $B_i=\sigma_i\otimes I_2/2$. The six input states $\rho_{i,\pm}=I_4/4\pm B_i/2$ have differences $B_i$. Write

```math
A_i=FTB_i,\qquad K_{ij}=\mathrm{Tr}(A_i A_j),\qquad
D=3-\mathrm{tr}\,K,\qquad Q=\det K .
```

No matching of the two laboratories' Pauli axes is needed. Every unit combination $B=\sum_i x_iB_i$ has trace norm two. Positive trace-preserving maps contract the trace norm of Hermitian differences by their positive and negative parts. On the arrival retained traceless space, trace norm equals twice Frobenius norm. Consequently $0\preceq K\preceq I_3$. The smallest stretch $m=\sqrt{\lambda_{\min}(K)}$ concerns information reaching the **retained output**. A positive $m$ certifies injectivity there on all three contrasts. For $m=0$ a contrast can have disappeared or moved outside the retained space.

For the route mismatch let $L=TE-FT$ and use R519's weighted 68 pure preparations. Give each basis ray weight $1/20$ and each flat vector $(1,z_1,z_2,z_3)/2$, with phases among the fourth roots of unity, weight $1/80$. The second moment is $(I+\mathrm{Swap})/20$. Thus

```math
J=\mathbb E_P\|LP\|_F^2
=\frac{\|L(I_4)\|_F^2+\|L\|_{\rm HS}^2}{20},
```

where the second norm is that of the superoperator on the real Hilbert space of Hermitian matrices. For a retained contrast $B$, $`\|(1-F)TB\|_F\le\sqrt{20J}\|B\|_F`$. If $m>0$, the leakage relative to $`\|TB\|_F`$ is at most $\sqrt{20J}/m$.

## 2. Randomize which question is asked

Choose one of the following arms with fixed probabilities $p_U,p_V,p_Z$. A skipped arm contributes zero to its counter. Each active score is a single sign.

**Route mismatch, two uses.** Draw one design label $P$. For each of two fresh copies draw an independent fair sign $a,b$. Plus chooses $TE$, minus chooses $FT$. Multiply the comparison sign by $ab$ to give $U$. Conditional on choosing this arm,
$$
\mathbb E U=J/4 .
$$
The four choices expand the squared difference. This works for any implemented positive trace-preserving averages, including imperfect ones.

**Total retention, two uses.** Draw $i$ uniformly, then two independent fair signs $a,b$. Send $\rho_{i,a},\rho_{i,b}$ separately through $FT$. Multiply the comparison sign by $ab$ to give $V$. Conditional on choosing this arm,

```math
\mathbb E V=\mathrm{tr}\,K/12=(3-D)/12 .
```

The random signs subtract a common output offset. In every context $D\ge1-m^2$. The bound is sharp for a positive qubit contraction with singular values $1,1,m$, followed by restoring a maximally mixed unused qubit. This example need only be positive. Rotating the missing axis uniformly among three choices at $m=0$ gives pooled $K=2I_3/3$ while every trial loses a direction.

**Volume, six uses.** Draw a uniform permutation $\pi$ of the three indices. For each $i$ independently repeat the two-use comparison above with labels $i,\pi(i)$ and independent signs for both preparations. Multiply all three signed answers and the permutation sign to give $Z$. Conditional on this arm,
$$
\mathbb E Z=\frac1{6\cdot4^3}\sum_\pi\mathrm{sgn}(\pi)\prod_i K_{i,\pi(i)}
=Q/384.
$$
Each pair supplies $K_{i,\pi(i)}/4$ in expectation. The product uses three independent comparisons in the **same** context. Since $0\le Q\le m^2$, positive average $Q$ rules out a missing direction on every trial. It does not prove that all trials carried three directions.

**If the axes cannot be tracked.** With ideal averages one can instead use a random design label and the input difference $E(P)-E(I_4/4)$. Realize the difference by a fair signed choice of these preparations. The three coefficients of this difference in any retained orthonormal frame have second moment $I_3/20$. Reuse one label in both arms for $V$, or draw three independent labels and pair them by $\pi$ for $Z$. The conditional means become $`\mathrm{tr}\,K/80`$ and $Q/80^3$. Indeed if $C$ has the three independent coefficient vectors as columns, then $\det(C^\mathsf{T}KC)=Q(\det C)^2$ and expansion in permutations gives $\mathbb E(\det C)^2=6/20^3$. This flexibility costs sensitivity. The counts below use the six calibrated inputs.

## 3. Finite records under correlated drift

For a fixed total of $n$ trials store the three signed sums. Write $\widehat U,\widehat V,\widehat Z$ for these sums divided by **all** $n$ trials. Let bars denote the averages of the actual context-dependent targets over those same trials. With probability at least $1-\alpha$ the following bounds hold together, with $c=\sqrt{2\log(3/\alpha)/n}$,

```math
\bar J\le J_*=\frac{4(\widehat U+c)}{p_U},\quad
\bar D\le D_*=3-\frac{12(\widehat V-c)}{p_V},\quad
\bar Q\ge Q_*=\frac{384(\widehat Z-c)}{p_Z}.
```

Condition first on the entire past and the new context. The scores including skipped zeros belong to $[-1,1]$ and have the calculated means times their selection probabilities. Each centered score therefore has conditional exponential moment at most $\exp(\lambda^2/2)$ by the bounded-variable inequality. Iterating, optimizing the exponential tail and using a union bound proves the claim. The hidden contexts need not be observed. The result concerns this run, with no guarantee about the next link. For a two-arm screen omit $Z$ and replace three by two in the logarithm.

Clip vacuous bounds to the physical range. A bound excluding that range signals a model or statistical conflict. For $j>0$ and $0\le g<1$, the fraction of trials with $J\ge j$ **or** $m\le g$ is bounded above by

```math
\min\left(1,\frac{J_*}{j}+
\frac{\min(D_*,1-Q_*)}{1-g^2}\right).
```

This follows by counting failures using $D\ge1-m^2$ and $1-Q\ge1-m^2$. For the two-arm version take $`Q_*=0`$. The bound applies even if the lost direction is selected adversarially before each trial. Estimating a smallest eigenvalue after pooling the Gram matrices would answer a different question.

**Imperfect averages.** For actual averages $\widetilde E,\widetilde F$, the scores target the actual maps. To transfer the conclusion suppose errors are bounded by $a,b$ in induced Hermitian trace norm uniformly across trials and the six input states remain calibrated. Replace $`J_*`$ by $`(\sqrt{J_*}+(a+b)/\sqrt2)^2`$. Each state-output error of the difference is traceless with trace norm at most $a+b$, so this follows by the triangle inequality in root mean square. The three-column map of transported contrasts changes in operator norm by at most $\sqrt2 b$ by the same argument on a unit contrast. Hence its Gram matrix changes by at most $e=2\sqrt2 b+2b^2$. Add $3e$ to the measured upper bound on $D$ and subtract $(1+e)^3-1$ from the lower bound on $Q$ by eigenvalue perturbation. Make these corrections before imposing ideal physical ranges. Without a calibration or equivalent contraction guarantee, the retention thresholds need not apply to arbitrary implemented averages.

## 4. Five uses cannot always expose erasure of one direction

Take the same ideal factor at both ends. Discard the unused qubit, use a diagonal Bloch channel with gains $(a_1,a_2,a_3)$ on the retained qubit, and restore the unused qubit in the maximally mixed state. Then $TE=FT=T$, and $K=\mathrm{diag}(a_1^2,a_2^2,a_3^2)$. Consider two hidden ensembles. Permute each displayed list uniformly and attach independent fair signs to its entries, once per trial.

| Ensemble | Gain magnitudes | Least stretch | $Q$ |
|---|---|---:|---:|
| Singular | $(\sqrt3,\sqrt3,0)/4$ | 0 | 0 |
| Full | $(2,1,1)/4$ | $1/4$ | $1/1024$ |

Both are channels even with an external quantum reference. Since $\sum_i|a_i|\le1$, choose axis $i$ with probability $|a_i|$, measure it, and prepare its eigenstate with the recorded sign reversed when $a_i<0$. Use the maximally mixed output with the leftover probability. They can therefore carry three linear distinctions while destroying entanglement.

Every monomial in the gains of total degree at most five has the same ensemble average. An odd exponent gives zero. For the others random permutation leaves only the sums of squared and fourth powers and the pairwise products of squares. The two unscaled lists of squares $(3,3,0)$ and $(4,1,1)$ have the same sum six and sum of squares eighteen.

In an ordinary black-box experiment with $k$ fresh uses of the same channel, an unnormalized transcript probability is a polynomial of degree at most $k$ in the gains. Each use acts linearly with coefficients affine in the gains. Fixed intermediate operations, ancillas and branch selection preserve the degree bound. Adaptive choices are fixed along each transcript. The argument assumes access through the channel alone, excluding access to its hidden draw or implementation. Thus up to five uses per context give identical laws. Independent redraws on successive trials keep this true across arbitrarily long adaptive histories. The degree-six product $a_1^2a_2^2a_3^2$ distinguishes the ensembles. This proves a worst-case six-use threshold for this separation, without claiming that every problem needs six uses.

## 5. Resources and power

The observer needs at most six uses of a stable link, three comparisons, private choices and three counters of $\lceil\log_2(2n+1)\rceil$ bits each plus the trial count and fixed control information. Only one pair of outputs need be stored at a time if the context persists. The six-use test needs six independent channel calls in that context. A sign rescaled by a calibration factor requires the corresponding increase in statistical error bounds.

The numerical check verifies the design, all three conditional sign formulas and 56 moment equalities through degree five. Its seeded simulation aggregates two million synthetic trials in blocks whose next setting depends on previous scores. At nominal 95% coverage the upper bound on the fraction with $J\ge0.15$ or $m\le0.5$ was about 0.306. The determinant lower bound remained zero. For the two matched ensembles the raw determinant sign means differ by only $1/(384\cdot1024)$. A simple midpoint test using this sign alone has a sufficient Hoeffding count of about $3.71$ trillion trials for 5% error per side. That number is an upper bound for one inefficient estimator. It illustrates why the two-use screen is the practical first choice and why six-use identifiability alone says little about achievable precision. No hardware data are used.
