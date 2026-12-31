# What survives errors in both comparisons?

**Bounded Observer R529 · Paper proof for review**  
[Model](Three.md) · [Perfect additive check](Menu.md) · [Eigenvalue estimate](Purity.md) · [Checks](joint.py) · [Lean components](Joint.lean)

A shared label and a Bell response each need storage. Their individual lower bounds cannot just be added. Here the same local devices must pass both comparisons. We can bound the storage for both even if neither score is perfect. The bound is conservative.

## Statement

Use the independent questions, isolation and common preparation of [Three](Three.md), including the same reference measurement for a mask in either context. Count the original local systems with all usable shared randomness. Set $N=2^n$. From [Offset](Offset.md) take $h_x$ to be the normalized Walsh coefficients of $F$, $Q=\sum h_x^2$, and choose either $s=\sum |h_x|$ or the weaker $s=|\beta|$. Set

$$
\eta=1-s^4,\quad \rho=\sqrt{NQ-2s+1},\quad
V_0=(\eta+1-s+\rho)/2.
$$

For a distribution of active masks let $b$ be the average frequency of a negative reference sign and $\Delta$ the mean score deficit. Write $Z=\sqrt{2b\Delta/\sqrt3}$.

**Uniform active masks.** For each of the two readers,

$$
\boxed{d\ \ge\ 2N-1-N\left(9\eta+1-s+\rho+\sqrt\eta+4Z\right).}
$$

**One active mask or any fixed distribution.** Put $r=\sqrt{\Delta/\gamma}$ with $\gamma=6+3\sqrt3-6\sqrt2$. For each reader,

$$
\boxed{d\ \ge\ N\left(1+b-2(\eta+r+Z)-2(V_0+r)\right).}
$$

Also retain the direct offset bounds, which apply at all three sites. Round lower bounds upward only after rigorous evaluation. For perfect uniform words and active maxima the first formula recovers $2N-1$. For one perfect fair response test the second gives $3N/2$. [Menu](Menu.md) provides matching examples and a sharper separate answer when the additive score is perfect. An ideal response to just four affinely spanning masks at three bits suffices there. The first noisy formula uses all eight uniformly.

## Proof

**1. A distribution close to flat.** Use the common dilations from Offset. Write $A_u$ for reference reflections, $a_x$ for their normalized Fourier coefficients, $E_x=a_x^2$, and $G_x$ for the corresponding squared coefficients at one reader. Compress reader effects to the original space when taking their traces. Write $p_A,p_B$ for the two local word laws. The probability of disagreement is at most $\eta$ by the three-way agreement theorem. Therefore their total variation distance is at most $\eta$. Their average dominates $|h_x|$ entrywise. This follows from $2|abc|\le a^2+b^2$ at each character. Use $k_x=|h_x|$ for the stronger choice of $s$, or $k_x=\mathrm{sgn}(\beta)h_x$ for the other choice (use positive sign at zero). Then $\sum k_x=s$, the average dominates $k$, and Cauchy–Schwarz gives

$$
\sum_x|k_x-1/N|\le\sqrt{NQ-2s+1}=\rho.
$$

The average has absolute distance $1-s$ from $k$. Taking half the sum of distances and adding the distance from $p_A$ to the average shows that $p_A$ is within $V_0$ of uniform in total variation.

**2. Let the reference answer first.** On the reference use $P_{u,\pm}=(I\pm A_u)/2$, then perform the word measurement $E_x$. This mathematical refinement preserves the original conditional states of the readers on averaging out $x$. It uses no assumption about how a laboratory actually updates after an answer. In the undisturbed run on the other side, read $G_x$ instead of playing the active edges. Denote the reference probabilities for word $x$ and sign plus or minus by $p_x,q_x$, averaged over the chosen masks. Put $m_x=p_x+q_x$. Let $c_x$ be the probability of both reference and reader outputting word $x$ in this alternative measurement, and $L=\sum_x(m_x-c_x)$.

For uniform masks the nonselective sign measurement has Heisenberg action

$$
H\ \mapsto\ \tfrac12(H+\mathbb E_u A_u H A_u)
=\tfrac12(H+\sum_y a_y H a_y).
$$

In the second half, summing over $y$ has the same statistics as measuring a word with Kraus operators $a_y$ and ignoring it. The probability of getting the same word twice in that half is $\sum_x\langle E_x^2\rangle\ge1-2\eta$, since $2 E_x G_x\le E_x^2+G_x^2$ and $\sum G_x^2\le I$. This couples $m$ to $p_A$ within $\eta$ in total variation. In particular $m$ is within $V_0+\eta$ of uniform. Also

$$
c_x\ge\tfrac12\langle(E_x+E_x^2)G_x\rangle
\ge\langle E_x G_x\rangle-\tfrac12\langle(I-E_x)G_x\rangle,
\qquad L\le3\eta/2.
$$

The first inequality retains only the term $y=x$ in the second half. The second uses $E_x-E_x^2\le I-E_x$.

The signed difference has a useful cancellation. Since the average reflection is $a_0$, expanding the signed projection difference gives

```math
p_x-q_x=\mathrm{Re}\,\langle E_x a_0\rangle,\qquad
\sum_{x\ne0}|p_x-q_x|\le
\sqrt{\langle E_0-E_0^2\rangle}\le\sqrt\eta.
```

For the middle inequality use Cauchy–Schwarz on $a_x\psi,a_xa_0\psi$ and sum over $x\ne0$. For the last, $E_0-E_0^2\le E_0+G_0-2E_0G_0$ by positivity of $(E_0-G_0)^2$ and $G_0-G_0^2$. The expectation on the right counts disagreement about whether the word is zero.

For **arbitrary** active weights use the unused reader instead. At mask $u$ that reader has a predicting reflection $T_u$ with error at most $\Delta_u/\gamma$ by [Two](Two.md). Thus $`\|(A_u-T_u)\psi\|\le2\sqrt{\Delta_u/\gamma}`$. The joint law on the reference and first reader after applying $T_u$ is unchanged. Probabilities of any event for two pure states differ by at most their vector distance. Nonselective projection averages the original state and the reflected state with equal weights. Averaging over $u$ and using concavity gives $L\le\eta+r$ and total variation of $m$ from uniform at most $V_0+r$. This argument uses a third site.

**3. Why a negative answer costs additional space.** Write $`t_x=\min(2,\mathrm{Tr}\,G_x)`$ using the original compressed effect. Then $\sum t_x\le d$. On a positive reference branch the conditional probability of reader output $x$ is at most $\min(1,t_x)$. On a negative branch conditioned further on mask and reference word, write $\delta$ for the shortfall from the chained score $3\sqrt3$. The [largest-eigenvalue bound](Purity.md) gives a reader success probability of at most $t_x/2+\sqrt{2\delta/\sqrt3}$. Indeed in a marginal state only one eigenvalue can exceed $1/2$, and the effect is at most identity. If the trace was capped at two the estimate is automatic. The conditional deficits weighted over negative branches sum to at most $\Delta$, since positive branches have nonnegative deficits and the refinement preserves the score. By Cauchy–Schwarz we have

$$
c_x\le p_x\min(1,t_x)+q_x t_x/2+z_x,\quad
z_x\ge0,\quad\sum_x z_x\le Z .
$$

Here $z_x$ is the weighted sum of the square-root error on the corresponding negative branches. The same reader measurement is used in every term. Its trace is counted only once.

**4. Count the missing dimensions.** For a nonzero label the last inequality gives

$$
m_x(2-t_x)\le4(m_x-c_x+z_x)+|p_x-q_x|.
$$

For $t_x\le1$ expand and use $p_x-q_x\le|p_x-q_x|$. For $1\le t_x\le2$ use $(2-t_x)(p_x-q_x)\le|p_x-q_x|$. For the sum in [Joint.budget](Joint.lean), cap the zero-label trace again at one. At zero use $`m_0(1-t_0)_+\le m_0-c_0`$ from the ordinary trace bound. The left sides weight numbers in $[0,2]$ by $m$. Replacing $m$ by the uniform distribution adds at most twice its total variation distance to uniform. Hence

$$
(2N-1-d)/N\le 4(L+Z)+\sqrt\eta+2(V_0+\eta).
$$

This proves the first formula. For arbitrary weights use $p_x+2q_x\le m_x t_x+2(m_x-c_x+z_x)$ instead. Sum, use $\sum q_x=b$ and replace $m$ by uniform in the average of $t_x$. This proves the second formula. Both proofs exchange the two readers freely.

## Reading the size of the bound

For three bits, start from the uniform realization with positive intercept. Reverse one helper's offset answer independently with probability $0.00005$. This gives $\beta=0.9999$ and $F(v)=0$ for $v\ne0$. In the active comparison reverse a reader sign on the negative branch independently with probability $0.0001/(3\sqrt3)$, using its own word to identify the branch. With all masks uniform this gives $b=1/2$ and $\Delta=0.0001$. The first formula still forces at least 15 dimensions at each reader after rounding, and the offset bound forces at least eight at the reference. The same experiment with just mask 1 in the response comparison forces at least 12 at each reader by the second formula.

These are known population inputs in a constructed example. The [5,600-attempt study](Trial.md) is **not** sensitive enough to claim these precisions. The common preparation, isolation and accessible memory accounting are essential. We have not identified a production mechanism, derived the finite quantum model or established any particular history of the records.
