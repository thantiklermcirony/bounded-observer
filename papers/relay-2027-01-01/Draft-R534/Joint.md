# How little advance information can imitate an extra memory?

**Bounded Observer R534 · Mathematical draft for review**  
[Exact checks](joint.py) · [Numerical transcript](joint.txt)

A writer sends a single bit. A reader then learns which question to answer. Both can use the same advance information. If that information may be correlated with **the combination of the input and the later question**, only **0.011940128 bits of mutual information per trial** are needed to reproduce the sixteen ideal probabilities of the R533 experiment exactly. Restricting the correlation to either input alone or question alone costs over six times as much.

A separate construction reproduces all sixteen probabilities while the advance information is statistically independent of each label taken separately. An audit that checks both marginal independences can therefore pass while the one-bit simulation still works.

## 1. What is counted

Use the order $3,7,8,13$ for the input row $X$ and the probe $J$. In the ideal geometric example the four directions are proportional to $(1,-1,0),(-1,1,1),(1,-1,1),(0,0,1)$. All are perpendicular to direction 6, $(1,1,0)$. The bright probabilities from their squared overlaps are

```math
P=\frac19\begin{pmatrix}
9&6&6&0\\6&9&1&3\\6&1&9&3\\0&3&3&9
\end{pmatrix}.
```

Take $X,J$ independent uniform labels. No trial may be discarded. The writer has access to $X$ and a seed $S$ and sends one classical bit. The reader sees only that bit, $J$ and $S$. Any additional common controller or timing information must be included in the seed. Private stochastic choices are allowed. The cost is $I((X,J);S)$ in bits. It excludes the transmitted bit and does not count the physical size of the seed. All results concern one trial.

| Allowed dependence of the seed | Information in bits for all sixteen cells |
|---|---:|
| Independent of the joint pair | Impossible |
| Row only, $S\perp J\mid X$ | Minimum 0.073678976349 |
| Probe only, $S\perp X\mid J$ | Minimum 0.073678976349 |
| Joint dependence allowed | Minimum 0.011940127968 |
| Joint dependence with $S\perp X$ and $S\perp J$ | Achievable 0.019552537094 |

The last entry is an upper bound. The unrestricted minimum is a lower bound there too. A probe selected after transmission can be statistically predictable from a common cause. Joint dependence requires no signal travelling backwards in time. One may sample $(X,S)$ first, then draw $J$ from its conditional distribution given $(X,S)$ via a mechanism with that information. This route is excluded by genuine independent choice of the probe after the write.

## 2. General identity for a delayed question

A deterministic strategy is a binary answer table $T$ with at most two different rows. The writer sends the row type and the reader reads its entry at the requested column. Conversely every such table is implementable. Sampling private choices for all possible inputs and messages conditional on the seed makes the strategy deterministic without increasing the information. Keeping only its table cannot increase information either. The same reductions preserve either one-sided independence assumption.

Let $\mathcal P$ be the convex hull of the deterministic tables, $z=(x,j)$ a cell, $\mu_z$ its frequency and $p_z$ its target bright probability. Write $`D_2(p\|q)`$ for binary relative entropy with logarithms to base two. For arbitrary advance dependence the exact cost is

```math
\boxed{\min_{Q\in\mathcal P}\sum_z\mu_z D_2(p_z\|Q_z).}
```

**Proof.** Write $\nu_z$ for the conditional law of a table at cell $z$, and $\bar\nu=\sum_z\mu_z\nu_z$. For any prior $\pi$,

```math
\sum_z\mu_z D_2(\nu_z\|\pi)=I(z;T)+D_2(\bar\nu\|\pi),
```

using the distributional form of relative entropy. Minimize jointly over $\pi$ and conditional laws with $\nu_z(T_z=1)=p_z$. For fixed $\pi$, put $Q_z=\pi(T_z=1)$. Grouping tables by the single reported bit shows that the minimum at that cell is $`D_2(p_z\|Q_z)`$. It is attained by retaining the prior conditional distribution inside each of the two groups, giving them total masses $p_z,1-p_z$. An empty group must have target mass zero for finite cost. This minimizes independently for each cell. Varying $\pi$ gives exactly $\mathcal P$. The finite optimum exists by compactness and lower semicontinuity. At any joint optimum the prior is the resulting marginal. $\square$

This argument is specific to joint dependence. It permits a different conditional law at each cell. Merely knowing that $S$ is uncorrelated with the row label in isolation does not forbid this.

## 3. A rational certificate for all sixteen cells

Use three deterministic tables with the following answer strings, where each digit answers the corresponding probe in the fixed order.

| Table | Input 3 | Input 7 | Input 8 | Input 13 | Prior |
|---|---|---|---|---|---:|
| A | 1110 | 1110 | 1110 | 0001 | 1/5 |
| B | 1100 | 1100 | 0011 | 0011 | 2/5 |
| C | 1010 | 0101 | 1010 | 0101 | 2/5 |

Their mean table $Q$ and an integer matrix $G$ are

```math
Q=\frac15\begin{pmatrix}
5&3&3&0\\3&5&1&2\\3&1&5&2\\0&2&2&5
\end{pmatrix},\qquad
G=\begin{pmatrix}
18&5&5&-18\\5&18&-10&-5\\5&-10&18&-5\\-18&-5&-5&18
\end{pmatrix}.
```

For any one-bit table $T$, $\sum_z G_z T_z\le72$, with equality at $Q$. This is an eight-case calculation. Fix the input 3 message to zero by renaming the bit. In lexicographic order of messages at rows $7,8,13$ the maxima are

$$
26,\ 72,\ 46,\ 72,\ 46,\ 72,\ 26,\ 42.
$$

For a chosen partition, sum each probe column of $G$ in each message class and keep the positive parts. The unique maximizing response in each of the three winning partitions gives exactly the tables above. The ideal table has score $688/9>72$, excluding joint independence.

At every interior cell $G_z/18=(P_z-Q_z)/(Q_z(1-Q_z))$. At a matching zero or one use $-1$ or $+1$, respectively. Thus $-G_z/(18\ln 2)$ is the derivative of $`D_2(P_z\|q)`$ at $q=Q_z$, taking the one-sided derivative at endpoints. Convexity and the score inequality prove optimality. Strict convexity on the finite domain fixes the mean table. The only possible optimal deterministic tables are the three above, and their mean fixes their weights.

The explicit strategy law in the actual experiment is

$$
\Pr(T\mid z)=\pi_T\left[1+\frac{G_z}{18}(T_z-Q_z)\right].
$$

Each bracket is nonnegative, the conditional masses sum to one, and the score equality fixes the marginal at $\pi$. This formula is the reweighting of Section 2. The exact information is

```math
I_*=\tfrac12 D_2(2/3\|3/5)+\tfrac18 D_2(1/9\|1/5)
=0.0119401279678\ldots .
```

**A prospective observable.** If $y$ is the reported digit, the bracket with $T_z$ replaced by $y$ has mean at most one under an independent-seed one-bit model with uniform cells. Under the ideal target its expected logarithm in bits is exactly $`I_*`$. Under conditional versions of the null assumptions, the product over trials is a nonnegative supermartingale. A factor can vanish on a nominally impossible answer. For a noisy experiment one can mix the factor with the constant one in a proportion fixed before each outcome. This is a proposed statistic, with no new trial data.

## 4. The two separate independence checks can both pass

Keep the same three tables. At each cell use the listed triple of weights in A, B, C order, divided by 90.

```math
\begin{array}{c|cccc}
 &3&7&8&13\\\hline
3&a&b&c&a\\
7&b&d&e&b\\
8&c&e&f&c\\
13&a&b&c&a
\end{array}
\qquad
\begin{array}{lll}
a=(16,37,37)& b=(20,40,30)& c=(20,30,40)\\
d=(22,24,44)& e=(10,40,40)& f=(22,44,24)
\end{array}
```

Each row and each column averages to $(1/5,2/5,2/5)$. Multiplying these weights by the corresponding answer digits gives $P$ in every cell. Thus $X,J,S$ are pairwise independent and the simulation still succeeds. Direct averaging of the divergences from the prior gives 0.019552537094 bits. This correlation can matter only in combination with another label.

## 5. Why restricting the advance dependence costs more

For row-only dependence use conditional weights over A, B, C given by

```math
\frac19\begin{pmatrix}3&3&3\\1&5&3\\1&3&5\\3&3&3\end{pmatrix}.
```

For probe-only dependence use the same weights indexed by the probe. The three tables and the target are symmetric, so both constructions work. The common prior is $(2/9,7/18,7/18)$.

The following finite dual certificate supplies both lower bounds. Given a binary string $y=(z,b,c,d)$ in the prescribed label order, define

```math
\begin{aligned}
f_3(y)&=z(1-d)\frac{24}{49}(7/4)^{b+c},\\
f_7(y)&=b\frac67(5/3)^z(7/20)^c,\\
f_8(y)&=c\frac67(5/3)^z(7/20)^b,\\
f_{13}(y)&=(1-z)d\frac32(4/7)^{b+c}.
\end{aligned}
```

For every deterministic one-bit table take $y_i$ to be its row $i$ in the row-only case or its column $i$ in the probe-only case. In either orientation $\sum_i f_i(y_i)\le4$. The [exact checker](joint.py) enumerates all 1,696 tables as eight binary partitions times two response strings with duplicates removed. Both orientations are checked separately since transposition need not preserve the one-bit property.

For a fixed table, let $\alpha_i$ be the posterior distribution of the potentially correlated label. The four weights $f_i(y_i)/4$ sum to at most one. Nonnegativity of relative entropy after normalizing these weights gives

```math
D_2(\alpha\|\mathrm{uniform})\ \ge\ \sum_i \alpha_i\log_2 f_i(y_i).
```

The unused label remains independent given the correlated label and table. Consequently, every perfect cell is respected on the supported strings, and the nonzero log factors are affine in their digits. Their average is fixed by $P$. In the displayed strategies $f_i(y_i)$ equals the conditional table weight divided by the prior table weight at every label. Both lower bounds are attained, giving

$$
\tfrac16\log_2(3/2)+\tfrac12\log_2(6/7)-\tfrac1{18}
+\tfrac5{18}\log_2(10/7)=0.0736789763491\ldots\text{ bits}.
$$

## 6. An eight-cell numerical target from R533

For a different calculation use only questions 7 and 8. Replace brightness with correctness against target answer pairs $11,10,01,00$. Use the following previously recorded R533 success fractions, in row-major order, and weight all eight cells equally.

$$
p=\left(\frac{1370}{2027},\frac{1314}{1996},\frac{1981}{1997},\frac{1737}{1993},
\frac{1823}{2078},\frac{2021}{2035},\frac{1395}{2104},\frac{1258}{1911}\right).
$$

These are conditional frequencies from a selected archive. This section treats them as exact targets of a hypothetical full-retention experiment. It estimates neither information leaked in the archive nor a lower bound on an actual apparatus. Even the number of probe choices differs from the full-table calculation.

Every deterministic one-bit strategy can answer correctly in at most six cells. At least two of the four target pairs must differ from both available response pairs. For $`0<t<1`$ let $q_i(t)$ be the unique solution in $[0,1]$ of

$$
q_i+tq_i(1-q_i)=p_i .
$$

Each root decreases with $t$. Choose $t$ so that $\sum_iq_i=6$. The script brackets it by the rational decimals $0.306876502672$ and $0.306876502673$. The derivative of each divergence at this point is $-t/\ln 2$, so the six-cell inequality proves optimality once feasibility is shown.

For the feasibility certificate number cells from zero. Write $d_i=1-q_i$ and $w=d_0+d_1+d_3+d_4-1$. Use deterministic response tables missing exactly the pairs below, with all other cells correct.

| Missed cells | Weight | Missed cells | Weight |
|---|---:|---|---:|
| 0,2 | $d_2$ | 0,7 | $d_0-d_2$ |
| 1,6 | $d_6-d_4+w$ | 1,7 | $d_1-d_6+d_4-w$ |
| 3,4 | $w$ | 3,5 | $d_5$ |
| 3,7 | $d_3-d_5-w$ | 4,6 | $d_4-w$ |

The weights sum to one and each incidence sum equals $d_i$ using $\sum_i d_i=2$. The checker verifies all eight tables and positivity at all corners of a rational box enclosing the roots. Applying the reweighting in Section 2 gives the exact minimum $`\sum_i D_2(p_i\|q_i)/8`$, approximately **0.01117333997 bits**. Feasibility and root bounds use rational arithmetic. Logarithmic totals are rounded.
