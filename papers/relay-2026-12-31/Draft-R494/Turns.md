# How long can a single qubit keep helping?

**Daniel John Murray · R494 · Written proof · 31 December 2026**

[Guide](README.md) · [One turn](../Draft-R493/Qubit.md) · [Solving the recurrence](Rate.md) · [Numerical schedule](schedule.py)

## Guarantee

A reader receives $N$ independent fair sign messages from [the same four-site clock](../Draft-R493/Qubit.md). It must guess each sign before the next signal arrives. Its only persistent quantum system is a two-level reference of fixed gap. It can keep any finite classical history, adapt future actions and use fresh stationary ancillas. Each operation is covariant under time translations. All outcomes retained for feedback are invariant classical records. The true signs are hidden. There is no postselection, access to previous signals, other quantum memory, coherent drive or advance information about later signs. Count the expected number of correct guesses.

Define
$$
 a=5/4,\qquad L=\sqrt{3/5},\qquad
 F(\lambda)=\sqrt{x(1-ax)},\quad x=1-\max(\lambda,L)^2
 \quad (0\le\lambda\le1).
$$
Starting with $V_0=0$, iterate

```math
 V_{n+1}=\max_{L\le\lambda\le1}\{F(\lambda)+\lambda V_n\}.
```

Optimizing the initial qubit and the reader, the exact maximum expected number correct is
$$
 \boxed{\frac{N+V_N}{2}} .
$$
The same value is attained without using any earlier answers as feedback. The first score is [R493's optimum](../Draft-R493/Qubit.md). For many readings $V_N^2=N-\frac54\log N+O(1)$ by [the rate calculation](Rate.md). Thus the average advantage vanishes while the expected count of extra correct guesses grows. This concerns expected accuracy. It gives no claim about independence of the guesses or the probability of getting all of them right.

## 1. Count the coherence that remains available, including each branch

At a particular history let $c$ be the unnormalized reference state, with trace the probability of that history. Put $w=2|c_{01}|$. Positivity gives $`w\le\mathrm{Tr}\,c`$. For every next classical result $b$ write $c_b$ for the unnormalized returned state after averaging the fresh sign, and $`w_b=2|(c_b)_{01}|`$. Include the guess in the record. Let $d$ denote twice the expected correct contribution from this node minus $`\mathrm{Tr}\,c`$. It is bounded above by the absolute contrast with this normalization.

If the fixed qubit gap is not among $1,\sqrt5-1,\sqrt5+1$, no current sign is readable, even with a fully coherent reference. Such a reader is covered by the trivial guessing comparison. For a useful gap the exact one-step inequalities imply
$$
 \sum_b w_b\le w,\qquad
 d\le w F\left(\frac{\sum_b w_b}{w}\right)
 \tag{1}
$$
with zero gain and zero next weight when $w=0$.

Here is the detail needed for feedback. Use the matched signal levels of [the qubit proof](../Draft-R493/Qubit.md) with weights $P_i,Q_i$ and flip angles $\alpha_i,\beta_i$. Keep a zero-energy copy of every classical outcome in the conserving dilation. For any given signal energy, let $u_b,v_b$ be the parts of the two retained-label residual vectors in outcome $b$. Their squared norms sum separately to the squared norms of the full retained vectors. Frequency selection from R493 holds in each outcome. Thus instead of taking the absolute value after summing the returned coherence, bound

```math
 \sum_b|\langle u_b,v_b\rangle|
 \le\sqrt{\sum_b\|u_b\|^2}\sqrt{\sum_b\|v_b\|^2}.
```

This is exactly the product bound used in R493. It applies to the actual complete instrument, including outcome-dependent processing before return. Summing over the diagonal signal probabilities gives
$$
 w-\sum_b w_b\ \ge\
 \frac w2\sum_i[P_i(1-\cos\alpha_i)+Q_i(1-\cos\beta_i)] .
$$
The contrast bound of R493 is unchanged, since we may group outcomes by the guess. Divide both inequalities by $w>0$. They are precisely the balanced-reference scalar bounds of R493 with allowed argument $1-\sum_b w_b/w$ in place of $2e$. The resulting envelope is $F$. If $w=0$, selection gives both conclusions directly. This proves (1). Keeping track of the absolute values before branches are averaged is essential.

## 2. Removing the history from the optimization

Write $W_j$ for the sum of weights over histories after turn $j$. We have $W_0\le1$ and $W_{j+1}\le W_j$. The function $F$ is concave and nonincreasing by the [one-turn envelope](../Draft-R493/Qubit.md), with argument $t=1-\lambda$. Apply Jensen to (1) over histories with positive weight. The mean ratio weighted by $w/W_j$ is $W_{j+1}/W_j$. The total contrast contribution $d_{j+1}$ at this turn satisfies
$$
 d_{j+1}\le W_j F(W_{j+1}/W_j).
$$
When $W_j=0$ all later contributions are at most zero. Otherwise, by induction over the remaining turns, the best possible total starting at this level is at most $W_j V_{N-j}$. Indeed the current term plus the remaining bound is at most $W_j(F(\lambda)+\lambda V_{N-j-1})$. Ratios below $L$ never improve this maximum since $F$ is constant there and the continuation value is nonnegative.

## 3. A reader that attains it

Take gap one, initial state $|+\rangle$, and the [paired rotations](../Draft-R493/Qubit.md) with $h=(1-\lambda)/2$ at the first maximizing ratio for the remaining horizon. Continue with the ratios for successively shorter horizons. Record the guesses but ignore them when choosing the later rotations.

If the average qubit on entry is $(I+wX)/2$ with $X$ the label swap, the current contrast is $wF(\lambda)$ and the average qubit on exit is $(I+w\lambda X)/2$. The contrast is linear in the input coherence. The mean signal and the exchange of angles in the two pairs preserve equal populations. Only the incoming off-diagonal entry contributes to the outgoing one and is multiplied by $\lambda$. Independent fresh messages allow the next step to use this averaged state, even though conditional states can differ. This attains the induction bound. A balanced qubit with initial coherence $w$ likewise obtains $wV_N$ total contrast. The upper bound applies to every qubit with that coherence.

## 4. What if the qubit must still be useful at the end?

Fix the balanced pure initial qubit and require the **unconditional** final trace distance to it to be at most $e$. Then $W_N\ge R=\max(0,1-2e)$ by the off-diagonal bound and the triangle inequality. The exact optimal total contrast is

```math
 \max\left\{\sum_{j=1}^N F(\lambda_j)\prod_{i<j}\lambda_i:
 L\le\lambda_j\le1,\quad\prod_{j=1}^N\lambda_j\ge R\right\}.
```

Indeed the history upper bound gives this expression with ratios in $[0,1]$. Raising any ratio below $L$ to $L$ improves or leaves unchanged the current reward, subsequent weights and final product. The same predetermined rotations attain every resulting schedule with final distance $(1-\prod_j\lambda_j)/2$. Keeping extra classical records is allowed. No return bound conditional on the actual labels and guesses follows.


## 5. Two separate stronger promises

In the attaining schedule, averaging the answer at fixed sign gives the same new qubit for either sign. Indeed the two bands remain disjoint on signal and pointer as shown in [R493](../Draft-R493/Qubit.md). This holds for mixed incoming qubits by linearity. Induction gives exactly the same final marginal for every fixed sign string when answers are ignored.

Separately, at fixed pointer answer and with the sign hidden, the unnormalized qubit map is half the answer-averaged map. In the mean signal each input band contributes separately, and within each band the unchanged and flipped terms occupy disjoint signal bands. The two pointer signs therefore give equal maps upon tracing the signal. Induction gives the same final marginal on every answer history when true signs are averaged.

Either strengthening alone leaves the optimum unchanged because the upper bound allowed a weaker promise. Conditioning on **both** the signs and the answers is different, as [the single-turn counterexample](../Draft-R493/Outcomes.md) illustrates.

The balanced pure initial state also suffices when the initial qubit can be chosen freely and the final distance is measured against that choice. For initial weight $W_0$, the terminal weight is at least $W_0-2e$. Add the constant $1-W_0$ to every level of the weight sequence, giving initial weight one and final weight at least $1-2e$. The gain bound at a level cannot shrink. By concavity, adding idle weight with ratio one and $F(1)=0$ can only increase the weighted envelope. The resulting sequence is covered by the balanced optimization above. For a prescribed state with unequal diagonal populations, the change of those populations can cost extra distance. No equality for that additional constraint is asserted.

## Related work and limits

[Bartlett, Rudolph, Spekkens and Turner](https://arxiv.org/abs/quant-ph/0602069) studied how long a quantum reference remains useful under a fixed tolerance, including a phase reference. [Åberg](https://arxiv.org/abs/1304.1060) studied repeated use of coherence under energy-conserving operations. The objective here optimizes the entire sum of decision scores with a two-dimensional quantum memory and an explicit information pattern. Unlimited unobserved quantum storage, access to the true earlier signs or jointly processing the whole stream are different experiments. The result uses known quantum mechanics. No hardware test or claim of priority is made.
