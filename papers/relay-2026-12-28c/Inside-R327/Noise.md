# Allowing for missed early errors

**R327 · Bound for a finite experiment · Paper derivation**

[Exact theorem](Delay.md) · [Calculations](delay.py) · [Results](delay.txt)

The exact theorem assumes perfect agreement before tick $n$. A finite experiment cannot certify zero error. Here is an entropy bound that uses only **upper** bounds on the early Bell failure probabilities and a **lower** bound on the last one. Use simultaneous bounds from the same preparation and apparatus model. The derivation assumes a unitary target, time-independent joint tick and independent launch as in [the exact theorem](Delay.md).

## A directly usable test

Write $`F=\sum_{j<n} f_j`$ or an upper bound, and $f$ for a lower bound on $f_n$. Set

$$
Q=(\max(0,\sqrt f-\sqrt F))^2,\qquad E=4F.
$$

If $(n-1)Q\le E$, report zero as the lower bound from this test. Otherwise, with natural logarithms, the initial entropy deficit in **nats** is at least

$$
Q\ln\frac{nQ}{Q+E}+E\ln\frac{nE}{(n-1)(Q+E)} .
$$

At $E=0$ take the zero term by continuity. Divide by $\ln 2$ for bits. The expression has no explicit hidden dimension, which makes it useful even when $D$ is unknown.

In the eight-level example, mixing 0.1% uniform state into the launch gives $F=0.001875$ and $f_6=0.75$. The bound is 1.17285 nats. Direct computation gives 1.33776 nats. These are synthetic tests. The last reading alone is inconclusive. With a completely uniform launch the same apparatus gives $f_6=0.75$ and the early tests reveal the change.

## A comparison experiment used only in the proof

Purify the hidden launch. Write $\chi_j$ for the unmeasured unit vector after $j$ ticks and $P_j$ for projection onto the predicted visible Bell pair, acting trivially elsewhere. In a second mathematical history set $v_0=\chi_0$ and $v_j=P_j W v_{j-1}$ without renormalizing. The hidden update on each success is $L$ of the exact proof, since tracing over the input pair cyclically removes $U^{j-1}$. The probability of first failure at $j$ is

```math
p_j=\|(I-P_j)Wv_{j-1}\|^2
=\mathrm{tr}[(I-L^\dagger L)L^{j-1}\rho(L^\dagger)^{j-1}].
```

These are virtual comparisons. The measured data still come from one read at the end of each separate run.

Orthogonality gives $`\|\chi_j-v_j\|^2\le f_j+\|\chi_{j-1}-v_{j-1}\|^2`$. So $\sqrt{f_n}\le\sqrt{p_n}+\sqrt F$ and $p_n\ge Q$. Set $`e=\sum_{j<n}p_j`$. The loss in the overlap between the two paths telescopes, with each loss bounded in modulus by $\sqrt{f_jp_j}$. Hence

```math
0\le\|\chi_{n-1}-v_{n-1}\|^2
\le 2\sqrt{Fe}-e.
```

Thus $e\le4F$. This is the projective union estimate associated with [Gao](https://arxiv.org/abs/1410.5688). [Delay.lean](Delay.lean) verifies the scalar implications.

## Why preparation matters

Repeat the virtual calculation on the maximally mixed launch. Write $b_j$ for its first-failure probabilities. They are nonincreasing, since $LL^\dagger\le I$ implies $L^j(L^\dagger)^j\le L^{j-1}(L^\dagger)^{j-1}$ and the remaining effect is positive. Conditioned on failing by $n$, this reference has probability at most $1/n$ to fail exactly at $n$.

In an eigenbasis of $\rho$, the actual and reference launch probabilities are respectively the eigenvalues and the uniform distribution. Sending either through the same stochastic map to three alternatives (early failure, failure on tick $n$, survival) cannot increase relative entropy. This follows by the log-sum inequality in each output bin. The input relative entropy is exactly the initial entropy deficit. Group the first two bins and discard the nonnegative divergence associated with their combined probability. If $p_n/(p_n+e)>1/n$, the remaining conditional term is at least

$$
p_n\ln\frac{np_n}{p_n+e}+e\ln\frac{ne}{(n-1)(p_n+e)}.
$$

Its derivatives in $p_n,e$ are the respective logarithms, positive and negative in that regime. Replacing them by $Q,E$ proves the test. If the reference never fails by the deadline, no launch in the same space can do so either. The exact case reduces to $q\ln n$.

## When the preparation is known to have full support

Let $\kappa$ be the ratio of its largest to smallest eigenvalue. There is also a bound using only the first test,

$$
 f_n\le [1+(n-1)\sqrt\kappa]^2 f_1.
$$

Telescope $W^n-(U\otimes L)^n$ on the purification and Bell launch. The second power expression always lies in the predicted final Bell subspace. The first term of the telescoping error has norm $\sqrt{f_1}$. Each later error has squared norm $\mathrm{tr}[(I-L^\dagger L)L^j\rho(L^\dagger)^j]\le\kappa f_1$ by contraction and the spectral bounds. The triangle inequality gives the result. At uniform launch the coefficient $n^2$ cannot be improved uniformly. A small visible rotation by angle $\theta$ in a real two-dimensional plane against the identity gives failure $\sin^2(j\theta)$ at time $j$.

The [script](delay.py) tests these bounds on 1,800 unitary and launch combinations for an identity target. It does not estimate measurement uncertainty from laboratory data. Any application to a physical experiment must include preparation, reference and measurement errors in the allowances.
