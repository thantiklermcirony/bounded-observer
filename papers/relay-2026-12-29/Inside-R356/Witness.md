# What must an observer carry across a pause?

**R356 · A finite memory test from the same random clock**

[History rank](Events.md) · [Exact check](witness.py) · [Reference probabilities](witness.txt) · [Different position test](Travel.md)

A system starts at one of two addresses. Run a preparation sequence, then choose a question independently and run its sequence. Record one bit at the end. If every effect of the first sequence on the last answer has to cross the junction in a classical register of $m$ possible states, the table of probabilities must have rank at most $m$.

Indeed, writing $p$ for the prefix and $s$ for the suffix,

$$
M_{sp}=\sum_{a=1}^m \Pr(\text{yes}\mid a,s)\Pr(a\mid p).
$$

This condition allows stochastic state changes, arbitrary dependence on the current sequence within each half and fresh private randomness. It forbids a copy of the prefix at the second controller, a shared random state outside the count, a clock carrying elapsed time across the junction or advance knowledge of the suffix. Prepare and interrogate with separate controllers and keep the sequence log inaccessible to the second one. The boundary is an instruction handoff. It introduces no physical waiting or measurement. A delayed choice needs a calibrated implementation.

## A target table

Use $H=Y+Z/2$ with the Pauli matrices, launch and read $Z=+1$, rate $\nu=20$, and a sign flip $Z$ between two successive blocks within a half. A block of length $k$ means waiting for $k$ exponential bells, with no intermediate position reading. Both indices use this ordered menu,

$$
(),\quad (2,37),\quad (23,2),\quad (9,25).
$$

Use the column as written for the prefix and **reverse the order of the blocks** in the row for the suffix. The empty half does nothing. No extra sign is applied at the junction. On Bloch vectors the wait is $W=(I-A/20)^{-1}$ with

```math
A=\begin{pmatrix}0&-1&2\\1&0&0\\-2&0&0\end{pmatrix}.
```

Use $W^k$ for a block and $\mathrm{diag}(-1,-1,1)$ for a flip. From $(0,0,1)$ return yes with probability $(1+z)/2$. The target, rounded for display only, is

```math
M\simeq\begin{pmatrix}
1&.36295&.35211&.39081\\
.36295&.60219&.21612&.78211\\
.35211&.21612&.72482&.61150\\
.39081&.78211&.61150&.25788
\end{pmatrix}.
```

The menu was chosen by numerical search on the model, with no data from an experiment. [Exact rational arithmetic](witness.py) independently evaluates that fixed menu and gives

```math
\rho=\left(\max_{v\in\{-1,1\}^4}\|M^{-1}v\|_1\right)^{-1}
=0.15363737\ldots .
```

This is the smallest entrywise maximum change that can make the matrix singular, allowing unrestricted real perturbations. If $(M+E)x=0$ for nonzero $x$, then $x=-M^{-1}Ex$ and $`\|Ex\|_\infty\le\max|E_{ij}|\|x\|_1`$. Every vector in the unit cube is a convex combination of its corners. This proves the lower bound. For a maximizing $v$ take $x=M^{-1}v$ and $E=-\rho v\mathrm{sign}(x)^\top$ to attain it. Only the lower bound is needed for probabilities.

## A decision that can be wrong

Use the exact table from the script. Collect 640 independent reset trials per setting, 10,240 in all. Choose suffixes independently of the apparatus, hide the schedule and avoid changes in the apparatus across repetitions. These counts use 501,760 exponential intervals in total. Actual elapsed time has no deterministic cap.

Call the target consistent and reject the three-state bound if all 16 empirical frequencies are within 0.075 of their respective targets. For independent trials with common probabilities within each cell the probability that any frequency misses its own mean by more than 0.075 is at most

$$
32\exp(-2\cdot640\cdot0.075^2)<0.024
$$

by the bounded-variable tail bound and union bound. Under the ideal target the rule therefore passes with probability above 0.976. For any model obeying the three-state bound, at least one cell differs from the target by at least $\rho>2(0.075)$, so a false pass has probability below 0.024. These statements are prospective, with no measured data. Preselect one menu and a fixed stopping rule. Trying many tables and reporting only a success changes the guarantee.

**What this would settle.** The [real case](Events.md) for these two sites has raw rank at most three and also fails this test under the same access assumptions. A pass gives a lower bound on classical states across the specified cut and rules out the restricted real two-site dynamics. Four classical states correspond to two bits of capacity. This argument neither constructs a four-state simulator nor excludes all classical models. A failed test could reflect timing, control or preparation errors. It would challenge this particular calibrated prediction. It says nothing directly about conscious memory or a new force.

[Formal result](Rank.lean) covers the register bound, separation, attainment and statistical guarantees for both menus conditional on the stated inverse certificates. The particular rational tables and their corner maxima are calculated separately.
