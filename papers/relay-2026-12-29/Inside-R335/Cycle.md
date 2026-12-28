# What six comparisons can tell us about a source

**R335 · Two-setting theorem** · [Guide](README.md) · [Vector proof](Cycle.lean) · [Scalar proof](Bounds.lean) · [Finite witnesses](witness.py) · [Numbers](witness.txt)

Three sites receive L or S. Each outputs one number using its own setting and a previously distributed resource. A recorder compares the three numbers. When one site is S, win if that site is strictly middle. When one site is L, win if that site is **not** strictly middle. Use the six mixed settings equally often in probability. Write $Z,V$ for the corresponding mean middle probabilities and $W=(1+Z-V)/2$ for the success rate. No trials are dropped.

R334's [order argument](Scales.md) gives the exact classical maximum $5/6$. A [Bell pair](BellPair.md) achieves $(4+\sqrt2)/6$. An [explicit seven-label table](Seven.md) attains one with unchanged remote pair distributions, but even its pair marginals are impossible for quantum instruments. What about other quantum implementations?

## 1. How the comparisons fit together

Use a shared quantum state independent of settings and two local measurements per site, with no messages after selection. Purify the state to $\psi$. For finite outcomes each site's measurements can be represented on a common larger local space by projectors. To see this in finite dimension, adjoin a blank register and extend the isometry $v\mapsto\sum_r\sqrt{E_r}v\otimes|r\rangle$ to a unitary from the enlarged space, separately for each setting. Pull the label projections back by that unitary. This keeps every joint probability. General spatial density operators follow by finite-subspace approximation as in [Scales](Scales.md).

For different sites $i,j$ write $B_{ij}=\mathrm{sgn}(S_i-L_j)\psi$. Explicitly sum $P^S_{i,r}P^L_{j,s}\psi$ weighted by $\mathrm{sgn}(r-s)$ over the two possible reports' alphabets. Take the real part of the inner product and put $\mathrm{sgn}(0)=0$. The squared norm is one minus the probability of a tie on that pair. If two comparisons share a site **with the same setting**, their dot product is the expectation of their sign product in the corresponding joint experiment. We need no joint distribution of the two settings at one site.

With indices modulo three put

$$
x_i=B_{i,i+1},\qquad y_i=B_{i+2,i+1}.
$$

The pair $x_i,y_i$ shares the L at $i+1$. The pair $x_i,y_{i+1}$ shares the S at $i$. Let $\tau$ be the mean tie probability over the six pairs. Let $L_0,S_0$ be the respective mean probabilities of at least one tie **involving the lone site**. Every pair appears once in each group of three, so both union rates lie between $\tau$ and $2\tau$. The sign product is negative exactly for a strict middle, zero on the union and positive otherwise. Thus

$$
\frac13\sum_i\langle x_i,y_i\rangle=1-2V-L_0,\qquad
\frac13\sum_i\langle x_i,y_{i+1}\rangle=1-2Z-S_0.
$$

The six squared norms sum to $6(1-\tau)$. For arbitrary real outputs first bin all sites by the same increasingly fine grid with expanding cutoffs. Each fixed triple eventually preserves all its strict comparisons and exact ties. Bounded convergence passes every scalar inequality below to real outputs.

## 2. The weighted inequality

For nonnegative $a,b$ put $q=\sqrt{a^2+ab+b^2}$. A direct expansion gives

```math
\sum_i\|ay_i-by_{i+1}\|^2
=q^2\sum_i\|y_i\|^2-ab\left\|\sum_i y_i\right\|^2.
```

Sum $`\|qx_i-(ay_i-by_{i+1})\|^2\ge0`$, use this identity and divide by $2q$ when positive. The case $q=0$ is immediate. Substituting the measured quantities yields

$$
a(1-2V-L_0)+b(2Z-1+S_0)\le q(1-\tau).
$$

The result survives arbitrary mixtures independent of the inputs. With equal weights it gives

$$
W\le\frac{2+\sqrt3-(\sqrt3-1)\tau}{4}.
$$

Using the order of the three L outputs gives the [stronger unconditional ceiling](Anchor.md) $1073/1152$. With weights $5,3$ it gives $6Z\le5+10V$ even with ties. For strict rankings, $a=1$ and $\sqrt{1+b+b^2}\le1+b/2+3b^2/8$ imply

$$
Z>3/4\quad\Longrightarrow\quad 4(Z-3/4)^2\le3V
$$

by choosing $b=8(Z-3/4)/3$. This last estimate suffices for the sharp limiting classification. The underlying six-cycle constant also occurs in chained Bell bounds. See [Wehner's result](https://arxiv.org/abs/quant-ph/0510076). Here the vectors compare outputs at two different sites and need only the compatible adjacencies. Attainability in a usual chain does not prove attainability by scalar rankings.

## 3. A public pair of scales

For $t>1$ the candidate angles of [Scales](Scales.md) give lone-site probabilities

$$
v=\frac2\pi\arcsin\sqrt{\frac{1+I}{2(t^2+1+2It)}},
\qquad z=\frac2\pi\arcsin\left(t\sqrt{\frac{1+I}{2(t^2+1+2It)}}\right).
$$

All three middle probabilities sum to one in each setting triple, so exact reproduction forces no ties. As $t$ tends to infinity, $v$ tends to zero and $z$ increases to $\alpha=\arccos(-I)/\pi$.

**Theorem.** For each publicly fixed pair, allowing the apparatus to depend on the pair, all eight rank distributions can be realized for every ratio if and only if $I\le1/\sqrt2$.

Necessity follows from the quadratic inequality above by passage to the limit. It forces $\alpha\le3/4$. For sufficiency use the [explicit construction](BellPair.md). A Bell pair reaches $(Z,V)=(3/4,0)$. Mixing with three ordinary tables and randomizing roles and signs realizes the entire rectangle $1/3\le Z\le3/4$, $0\le V\le1/3$ with the target polarities and equal-setting symmetries. This covers the required range. No extrapolation of a finite numerical scan is involved.

For example $I=3/5$ lies between $1/2$ and $1/\sqrt2$. Every public pair works. The [fixed-apparatus theorem](Scales.md) still forbids the entire three-scale law. The difference is what the instruments may know before the settings arrive.

## 4. Where a finite test first separates the models

For $`0<V\le1/4`$ minimize $\sqrt{a^2+a+1}-a(1-2V)$ over $a\ge0$. Completing the square or differentiating yields the necessary strict-rank condition

$$
2Z-1\le\frac{1-2V}{2}+\sqrt{3V(1-V)}.
$$

At $V=0$ take the limit. For $V\ge1/4$ the best such bound is the trivial $Z\le1$. At $I=1$ the left side increases strictly with $t$ and, for $v\le1/4$, the right side decreases. The [rational intervals](witness.txt) locate the crossover of this **particular inequality** between 36.732260 and 36.732261. An easily checked rejection at $t=37$ uses $a=11,b=4$ and $q=\sqrt{181}$. It requires a strict ranking law. With actual ties use the measured tie terms, or specify a shared independent random tie-breaking order before the experiment. Never omit tied trials.

The Bell construction covers the tangent case through $t=25.37$. The interval between that construction and this exclusion remains unresolved by these bounds. Failure of the displayed construction at $25.371$ is not a quantum impossibility proof.

## 5. A possible experiment and what it would mean

At $I=1,t=512$ the angular model predicts $W=0.9795013143\ldots$. Even the simpler equal-weight bound gives $W\le0.9330127020$ allowing ties. If a setting-independent flag selects a mixture of these isolated runs and arbitrary other runs, then at least 69% weight on the other runs is needed to reach the ideal score. This follows from giving those runs success one. It does not estimate an observed rate of communication.

For an illustrative fixed design, choose one of the six contexts uniformly on each of 1,000 trials, independently of the source and trial history. Record all three raw outputs, the settings, ties, losses, missing readings and timestamps. Require reports before any cross-site contact. Define missing reports as losses. Predeclare 961 wins as the cutoff. Under the equal-weight quantum bound the upper tail is below $0.000097$. Under the ideal target the chance of falling short is below $0.000074$. The [exact tail calculation](witness.py) uses conservative rational probabilities. The comparison remains valid under memory if each conditional success probability obeys the stated one-sided bound given the past. Couple each Bernoulli decision to a uniform draw and the corresponding constant-probability decision. Other sampling plans or early stopping need a new analysis.

**No trial has been run.** A discrepancy would first call for checking isolation, setting leakage, scoring, timing and the independent calibration of the model. The order law itself specifies no source or detector that should implement it. Fitting the dial scales to the observed rankings would defeat the purpose.
