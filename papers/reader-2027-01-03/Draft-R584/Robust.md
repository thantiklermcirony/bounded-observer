# How much error can the first-failure test tolerate?

**Bounded Observer R584 · Observation design and exact arithmetic**  
[Ideal test](Waiting.md) · [Lean proof of the sharp example](Record.lean) · [Axiom report](Record-log.txt) · [Code](robust.py) · [Transcript](robust.txt)

A finite observation need not settle what is inside a device to rule out an explanation. We derive the exact amount of uncertainty in the distribution of **whole recorded trials** that erases this particular distinction. We then give a finite rule allowing the apparatus to drift between trials within that bound. All probabilities below are analytic. No error allowance has been established on an instrument.

## 1. What a finite recording leaves open

Fix the bias odds $r\in(0,1)$ of [Waiting](Waiting.md). Record the first failure at indices $0,\ldots,D-1$ or one extra symbol meaning $D$ successes reached. The set of ideal independent stationary laws has closure

```math
 \mathcal P_D=\mathrm{conv}\{L_1,\ldots,L_D,e_{\rm tail}\},
\qquad
 L_d(j)=\frac{r^{-j}\mathbf1_{j<d}}{\sum_{i<d}r^{-i}} .
```

Here the finite ladders have no mass on the tail. A ladder longer than $D$ gives a mixture of $L_D$ and the tail point, and approaches the tail point as its length increases. Conversely, [the mixture inversion](Waiting.md) gives all the finite ladders. The pure tail point need not itself be attainable with a finite interior. For ruling out a class uniformly at finite precision the closure is what matters.

For a proposed alternative distribution $g$ define $\Delta=\min_{f\in\mathcal P_D}d_{\rm TV}(g,f)$ with total variation equal to half the sum of absolute differences. The strongest bounded score has a finite solution,

```math
 \Delta=\max_{0\le u_j\le1}
 \left[\sum_j u_j g_j-
 \max\left\{u_{\rm tail},\max_{1\le d\le D}
 \frac{\sum_{j<d}r^{-j}u_j}{\sum_{j<d}r^{-j}}\right\}\right].
```

Indeed the maximum difference of expected scores in $[0,1]$ for fixed $g,f$ equals their total variation by selecting positive differences. Finite-dimensional minimax on the two compact polytopes interchanges min and max of this bilinear game. Equivalently, take the linear program minimizing half the sum of absolute errors over mixture weights. The displayed maximum is its dual, since coefficients for the absolute errors are in $[-1/2,1/2]$ and shifting all by $1/2$ leaves differences unchanged.

If either observed law may be anywhere within $\delta$ of its respective ideal, the smallest separation between the closed classes is exactly $`(\Delta-2\delta)_+`$. The triangle inequality supplies one direction. Moving the nearest pair towards each other along their line segment gives the other. When positive, the same maximizing score retains this much separation of conditional means. This remains useful if each trial's conditional law, given all earlier data, obeys the corresponding bound. Choose the score and its threshold **before** looking at the test sample.

## 2. A sharp example with six recorded outcomes

Take $D=5$, $q=1/3$ and hence $r=1/2$. Count one complete history as one trial. On a failed attempt end that trial. After a success reload the same interior, stopping after at most five successes. Assign score $X$ as follows.

| Outcome | Score | Independent example, parts in 93 | Correlated example, parts in 93 |
|---|---:|---:|---:|
| Failure at 1 or 4 | +1 | 54 | 61 |
| Failure at 0 or 3 | −2 | 27 | 20 |
| Failure at 2 or reaching the cap | 0 | 12 | 12 |

All independent stationary laws satisfy $\mathbb E X\le0$ by adding $r f_1\le f_0$ and $r f_4\le f_3$. The alternative mean is $21/93$. The rescaled score $(X+2)/3$ lies in $[0,1]$ and gives a distance lower bound $7/93$. The independent example in [Waiting](Waiting.md) differs from the alternative by moving exactly $7/93$ from failure at 1 to failure at 3. This proves optimality **against the entire null class, including every allowed hidden dimension**. The exact symmetric error radius for overlap is therefore

```math
 \boxed{\delta_*=\frac7{186}=0.0376344\ldots .}
```

At this radius the midpoint is an identical possible observed law from either side. Even infinitely many independent repetitions of that law cannot distinguish the explanations using this record alone. Other controls or additional assumptions about noise could restore a distinction. The radius concerns the full six-outcome distribution. It is not a tolerance per pulse, gate, bit or detector.

## 3. Fixed tests that allow bounded drift

At each trial assume that conditional on all preceding outcomes, the law is within total variation $\delta$ of some ideal independent stationary model under the null, or within $\delta$ of the specified correlated example under the alternative. The null can change its hidden system. The bias and record protocol stay fixed. On the null $\mathbb E[X\mid\mathrm{past}]\le3\delta$. For $z>1$, convexity bounds $z^X$ by the chord at $-2,1$. On the alternative, the largest increase of the mean of $v^{-X}$ for $v>1$ is obtained by moving probability $\delta$ from score $+1$ to $-2$. Thus

```math
 \begin{aligned}
 M_0(z)&=(2/3+\delta)z+(1/3-\delta)z^{-2},\\
 M_1(v)&=(61/93-\delta)v^{-1}+(20/93+\delta)v^2+12/93
 \end{aligned}
```

bound the respective conditional exponential moments. After exactly $n$ trials reject the null if the total score is at least $a$. Iterating conditional expectation and applying Markov's inequality gives

$$
 \Pr_0(\mathrm{reject})\le M_0(z)^n z^{-a},
 \qquad
 \Pr_1(\mathrm{miss})\le M_1(v)^n v^{a-1}.
$$

The integer correction uses the fact that a miss has score at most $a-1$. These bounds apply to a fixed final look. They give no license for optional stopping.

| Whole-trial allowance | Trials | Reject at | $z$ | $v$ | False rejection below | Miss below |
|---|---:|---:|---:|---:|---:|---:|
| 0 | 1,300 | 156 | 1.064 | 1.072 | 0.838% | 0.760% |
| 1% | 2,400 | 282 | 1.047 | 1.052 | 0.871% | 0.805% |
| 2% | 6,000 | 694 | 1.030 | 1.032 | 0.780% | 0.795% |

The Lean file checks the six-symbol score, lower bound, attaining pair, common midpoint and strict separation below threshold. The finite trial inequalities are written arguments and rational calculations. All reported bounds were rounded upward and checked as rational inequalities. These are sufficient counts. The cheaper [900-specimen rule](Waiting.md) assumes independent identical trials with exact controls. The rules answer different experimental questions.

The next calibration needs a justified bound on the whole conditional error, including preparation, drift over the experiment, intervention between waits and recording. For example if a coupling to the ideal trial has probability at most $\eta_0$ of a preparation mismatch and at most $\eta_i$ of a new mismatch at stage $i$ given no earlier mismatch, then $\eta_0+\sum_{i=1}^5\eta_i$ suffices by a union bound. Marginal detector error rates alone need not justify these conditional bounds. A violation would reject the stated model and calibration together. It would not by itself show a quantum origin for the correlations.
