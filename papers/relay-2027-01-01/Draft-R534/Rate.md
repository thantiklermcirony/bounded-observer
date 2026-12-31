# The shared past and the strength of a test

**Daniel John Murray · Bounded Observer R534 · Mathematical draft for external review**  
[Reversible comparison](Return.md) · [Exact example](Joint.md) · [Path tests](Arms.md) · [Finite counting](Cover.md) · [Checks](evidence.txt)

A simpler mechanism might reproduce an observer's table if it knew something about which questions would be asked. How much prior knowledge does that require? How many distinguishable shared states would it cost over many trials? How strongly can a reversible comparison exclude the mechanism even with an arbitrary common past?

Within a finite model **the same number answers all three questions**. The third answer requires a different physical experiment.

## 1. Statement

Use finitely many questions $z$ with positive reference weights $\mu_z$ summing to one. Let $P_z(y)$ be a target conditional table on finite answers. A finite nonempty family of deterministic rules $t$ gives answers $y=t(z)$. Write $\mathcal C$ for their convex hull. Assume every answer with positive target probability occurs in at least one rule at that question. Define

```math
C=\min_{Q\in\mathcal C}\sum_z\mu_z D_2(P_z\|Q_z).
```

Here $D_2$ is ordinary relative entropy in bits. Zeros in the target contribute zero. In the example $z$ is an input and a probe. The writer sees the input and sends one bit before the reader sees the probe. An allowed deterministic table has at most two distinct rows. We use all 16 cells equally. This is a communication comparison.

**Theorem.** Each of these numbers equals $C$.

1. The least $I(Z;S)$ for reproducing the table once with question marginal $\mu$. The shared seed $S$ may depend on the whole question. Given the seed the mechanism uses an allowed rule or a mixture, with no other advance channel.
2. The infimum of $\limsup n^{-1}\log_2 D_n$ for $D_n$ possible initial shared labels making the empirical joint frequencies converge in probability to $\mu_zP_z(y)$. The bank has marginal law $\mu^n$ and may be arbitrarily correlated with the label. A rule can adapt after every past question and answer. Each current rule is selected before seeing the current question, except for knowledge in the label and past. The rule itself implements the permitted current inputs. This task requires empirical coordination. It does not prescribe the entire law of the ordered output sequence.
3. The best exponent $\liminf -n^{-1}\log_2 B_n$ for the worst false return $B_n$ of the reversible comparisons in section 4 with honest return tending to one. These allow **arbitrary incoming amplitudes correlated with the strategy memory**. The exit uses the reference weights and the comparison is undone.

The first two tasks concern ordinary records. In the third, the raw questions and answers can remain coherent until a final yes or no. No independent random question source is supplied to the third experiment. Its cost is in the reversible operations and the final comparison.

## 2. One trial and a supporting inequality

Absorb independent extra coins into the seed. Mapping the seed to a table cannot increase information. For conditional laws $\nu_z$ of tables and reference law $\pi$, the mean divergence to $\pi$ is $`I(Z;T)+D_2(\bar\nu\|\pi)`$ where $\bar\nu$ is the table marginal. At fixed $\pi$ the cheapest way to reproduce each answer frequency preserves the prior proportions within each class giving that answer. Only the class masses change. The resulting cost is the mean divergence to $Q_z(y)=\sum_{t:t(z)=y}\pi_t$. Minimizing also over $\pi$ proves the first equality. See [Joint](Joint.md).

Let $`Q_*`$ minimize the expression. Put $`L(z,y)=P_z(y)/Q_{*z}(y)`$ on target support and zero elsewhere. Compactness and the support assumption give a finite minimum. Differentiating the mean divergence toward any deterministic rule at $`Q_*`$ gives

$$
\sum_z\mu_z L(z,t(z))\le1.
$$

The derivative only uses cells of positive target mass. Under the target the mean of $\log_2 L$ is $C$. Under any fixed adaptive rule tree with fresh reference questions the product of these factors has mean at most one. This is simply a weighted sum over the entire tree, applying the same inequality at each node.

## 3. Counting what must cross the initial boundary

For fixed $\delta>0$ replace $L$ by $L_\epsilon=(1-\epsilon)L+\epsilon$ with $0<\epsilon<1$. Its reference mean remains at most one under each rule. Its logarithm is bounded on the finite alphabet. Choose $\epsilon$ so its target log mean exceeds $C-\delta/2$. On a sufficiently close empirical table the product of factors is at least $2^{n(C-\delta)}$. Smoothing matters because empirical convergence allows a vanishing fraction of out-of-support answers.

A fixed tree covers at most $2^{-n(C-\delta)}$ of reference banks in that neighbourhood. Selecting among $D_n$ trees can cover at most $D_n$ times that mass, even with complete foreknowledge when making the selection. Fix and average any independent extra tapes. This proves the strong converse for rates below $C$.

For achievability take an optimal joint law of $Z,T$ with table marginal $\pi$. Generate a codebook by drawing $D_n$ candidate table strings independently from $\pi^n$. For a typical input string approximate each conditional type of $T$ given $z$ by integer counts on its observed positions, respecting zeros. The probability one candidate has those counts is a product of multinomial probabilities. Its log divided by $n$ tends to $-I(Z;T)=-C$ as the input type tends to $\mu$. Stirling's formula gives conditional entropy plus the mean log prior with remainder $O(\log n/n)$ for fixed alphabets. Thus $2^{n(C+\delta)}$ candidates, rounded up, suffice with failure probability tending to zero. Average over question strings to fix a deterministic codebook. Use a matching index as the correlated label and a default on failures. The empirical table converges to target. The cost counts the shared index and allows a fixed public rulebook and trial counter. It does not bound total laboratory storage.

## 4. From a reference count to unrestricted incoming states

Choose any amplitude $0\le g(z^n,y^n)\le1$. Compute the replies reversibly with auxiliary records intact. Apply the filter. Undo the computation. Check the work registers and compare the question paths against the vector with entries $\sqrt{\mu^n(z^n)}$. Every failure counts. No renormalization on filter success is allowed. [Return](Return.md) specifies the interface.

In the classical comparison the strategy label $t$ specifies an entire causal tree. The restored filter is diagonal in this label with entry $g(z^n,t(z^n))$. Abbreviate a bank by $z$. For arbitrary incoming vectors $x_{zt}$ of total squared norm one the pass probability satisfies

```math
\sum_t\left\|\sum_z\sqrt{\mu^n(z)}\,g(z,t(z)) x_{zt}\right\|^2
\ \le\ B_n=\max_t\sum_z\mu^n(z)\,g(z,t(z))^2 .
```

Cauchy–Schwarz proves the inequality. Choose the maximizing tree and amplitudes proportional to $\sqrt{\mu^n(z)}g(z,t(z))$ for equality. If the maximum is zero every launch attains it. This model allows superpositions of classical strategies. Their records must be restored. A final operation merging different records depending on the question could defeat the bound. The maximizing launch generally changes the question marginal. The reference weights describe the exit.

For the honest design prepare the reference superposition and realize $P$ reversibly on clean work registers independently at each round. Apply $g$, undo, and check the original state. The overlap of the forward and filtered states is the mean amplitude. The return probability is

$$
A_n=\left(\mathbb E_{(\mu P)^n}g\right)^2.
$$

The honest realization must be possible in the proposed apparatus. An abstract target table alone does not supply it.

Set $g$ to the indicator that the product of $L$ factors reaches $2^{n(C-\delta)}$. Section 2 gives $B_n\le2^{-n(C-\delta)}$. On the ideal target, log factors have finite variance. Taking $\delta=n^{-1/4}$ gives $A_n\to1$.

Conversely mix the trees by drawing an independent rule with the optimizing prior at each step. Then $`B_n\ge\mathbb E_{(\mu Q_*)^n}g^2`$. Under the target, $A_n\to1$ implies the mean of $g^2$ tends to one. Except on vanishing target mass the product likelihood ratio is at most $2^{n(C+\delta)}$. Restrict to that set and change measure. Then $B_n\ge 2^{-n(C+\delta)}(1-o(1))$. This proves optimality for the stated filters and honest returns.

## 5. One finite instance

For the 16-cell table in [Joint](Joint.md),

```math
C=\tfrac12 D_2(2/3\|3/5)+\tfrac18 D_2(1/9\|1/5)
=0.0119401279678\ldots\quad\text{bits per round}.
```

The optimizing prior uses three tables. Dependence restricted to just the input or just the probe needs 0.073678976349 bits. Separate marginal independence tests can both pass when a joint correlation reproduces everything.

Put $r=(10/9)^{1/26}$. Replace the four positive factors $1,10/9,5/6,5/9$ by $r^d$ with $d=0,26,-45,-146$ respectively. Each replacement is no larger than its original. Fail on any zero factor. In 2,048 rounds require a sum of at least 1,137. The worst classical return is at most 0.01. The ideal return is at least 0.96939519. These numbers concern **one coherent block**, a demanding physical requirement.

The target step masses are $(27,32,12,1)/72$. The [integer check](evidence.py) verifies all 1,696 tables. It propagates target masses in units of $10^{-17}$, drops terms leaving a fixed band and rounds down at every step. Intermediate integers are bounded by $72\cdot10^{17}<2^{63}$. Squaring the retained mass gives a lower bound. [Transcript](evidence.txt)

## 6. Context and limits

[Hall and Branciard](https://arxiv.org/abs/2007.11903) study the cost of setting dependence in Bell models. [Cuff, Permuter and Cover](https://arxiv.org/abs/0909.2408) give the theory of empirical coordination. [Van Dam, Gill and Grünwald](https://arxiv.org/abs/quant-ph/0307125) develop relative entropy as statistical strength. [Zhang, Glancy and Knill](https://arxiv.org/abs/1108.2468) give prediction-based ratios against adaptive alternatives. This calculation combines those ideas with a particular reversible test. No priority claim is made.

The rule family, control model, division into paths, positivity, stable coupling and ability to reverse and inspect remain physical inputs. The equality prices their consequences. It does not prove these inputs inevitable. A measured archive cannot retroactively run a coherent comparison. The general argument is on paper. [Lean](Factor.lean) checks supporting inequalities and the 16-cell partition maximum.
