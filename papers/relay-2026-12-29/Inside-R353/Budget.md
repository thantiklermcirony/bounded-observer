# How many launches may we allow for 23 hits?

**R353 · Exact adaptive bound with a fixed deadline**

[The paired test](Reach.md) · [One graph implementation](Book.md) · [Integer replay](budget.py) · [Certified intervals](budget.txt)

Sometimes a launch supplies no setting. May we simply keep trying until we have enough readings? At a fixed nonzero error per launch, too many retries can destroy the test. For one error level below, allowing 23 launches gives a worst-case false pass rate below 1%. Allowing 46 takes it above 1%.

## 1. Decide what counts before starting

Fix the launch deadline. Each launch either supplies a usable setting (a **herald**) or supplies none. On every herald, keep the resulting hit or miss. Pass if the first 23 heralds are all hits and occur by the deadline. One heralded miss rules out passage, and reaching the deadline without 23 heralds gives no pass. Report timeouts separately. The probability we bound includes every run from its first launch.

In the paired test with exact frames and transfer at most 36%, an ideal independent choice gives conditional hit ceiling $q=4/5$. Here take $`0<q<1`$ and a fixed error budget $\epsilon\ge0$. The mathematical input from the selector analysis is the following constraint **after every past history**. If $s$ is the conditional probability of a herald and $h$ that of both a herald and a hit on this launch, require $h=0$ for $s=0$ and otherwise

```math
0\le h\le g(s)=s f(\epsilon/s),\qquad
f(z)=
\begin{cases}
(\sqrt{q(1-z)}+\sqrt{(1-q)z})^2,&0\le z<1-q,\\
1,&z\ge1-q.
\end{cases}
```

Set $g(0)=0$. The budget refers to the launch before selection. An unheralded launch still uses one opportunity. The result allows the source and the herald rate to change in response to every previous outcome. It presumes that this same inequality continues to hold. Additional transport errors or calibration uncertainty must be accounted for in establishing that premise.

## 2. The worst adaptive strategy

Let $V(a,n)$ be the largest pass probability with $a$ launches remaining and $n$ more heralded hits needed, before any miss. Put $V(a,0)=1$ and $V(a,n)=0$ for $`a<n`$. Write $A=V(a-1,n)$ and $B=V(a-1,n-1)$. Needing fewer hits cannot hurt, so $0\le A\le B\le1$. For $a\ge n>0$,

$$
V(a,n)=\max_{0\le s\le1}\big((1-s)A+g(s)B\big).
$$

A heralded miss contributes zero. Unheralded and hit branches have continuation values at most $A$ and $B$, even if they retain other records. This proves the upper bound by induction. Conversely, a process with three outcomes of probabilities $1-s,g(s),s-g(s)$ at the maximizing $s$, followed by the optimal continuation, attains it. Thus the answer is exact for the scalar constraints. A specified physical device may have fewer options.

**Closed form for each step.** If $A=B$, take $s=0$. For $`A<B`$ and $\epsilon=0$ the answer is $\max(A,qB)$ by taking $s=0$ or 1. For $\epsilon\ge1-q$ take $s=1$ and get $B$. Otherwise set $r=\sqrt{q(1-q)}$ and $D=A-qB$. The optimizer is

```math
s_*=
\begin{cases}
1,&D\le rB\sqrt{\epsilon/(1-\epsilon)},\\
\epsilon(1+r^2B^2/D^2),&D>rB\sqrt{\epsilon/(1-\epsilon)}.
\end{cases}
```

The corresponding values are $B f(\epsilon)$ in the first case and

```math
A+\epsilon\,\frac{A(B-A)}{A-qB}
```

in the second. To see this, up to $s_0=\epsilon/(1-q)$ the objective is $A+(B-A)s$. Above $s_0$ it is

$$
A-Ds+(1-2q)B\epsilon+2rB\sqrt{\epsilon(s-\epsilon)}.
$$

Its derivative decreases from $B-A$ to $-D+rB\sqrt{\epsilon/(1-\epsilon)}$. Solving for a zero when the last derivative is negative gives the second branch. Substitution yields the stated value.

## 3. Numerical decision at a 1% level

The following are rounded unconditional maxima for $q=4/5$. These are calculations, with no measured outcomes.

| Per-launch $\epsilon$ | 23 launches | 46 launches |
|---:|---:|---:|
| 0 | 0.00590296 | 0.00590296 |
| 0.000001 | 0.00604013 | 0.00609546 |
| 0.000100 | 0.00740823 | 0.00809695 |
| 0.000300 | 0.00871694 | 0.01013507 |

The budget at which the maximum reaches 0.01 is bracketed by strict comparisons.

| Deadline | Below 1% at this budget | Above 1% at this budget |
|---:|---:|---:|
| 23 | 0.000557337485783 | 0.000557337485784 |
| 46 | 0.000284857654093 | 0.000284857654094 |

The value is continuous and nondecreasing in the budget. Indeed $g$ is jointly continuous, including at $s=0$ since $0\le g(s)\le s$, and increasing the budget enlarges the feasible set. Maximizing over the same compact interval preserves continuity at each step. At equal deadline and target count all launches must supply hits, giving the independent check $V(n,n)=f(\epsilon)^n$. For $\epsilon=0$ one has $V(a,n)=q^n$ whenever $a\ge n$.

**Certification.** [The replay](budget.py) rounds each Bellman update down to a multiple of $10^{-30}$. The map is monotone and changes by at most the larger absolute input error, because $1-s$ and $g(s)$ are nonnegative with sum at most one. The total rounding error after $a$ steps is at most $`a\,10^{-30}`$. With $q=4/5$ the interior formula is rational, the branch comparison uses squared nonnegative quantities after checking the sign, and an integer square root gives the exact floor for the endpoint formula. [The output](budget.txt) gives both ends of each interval.

## 4. Why the deadline and denominator matter

For any $\epsilon>0$ one may take $s=\min(1,\epsilon/(1-q))$ and $h=s$ independently on every launch. In this example every herald hits. With any deadline of at least 23, completion has positive probability and **conditional on completion the pass rate is 100%**. With unlimited retries the probability of eventually passing is also one. For example, disjoint blocks of 23 launches each succeed outright with probability $s^{23}>0$.

At the other extreme $s=h=0$ on every launch satisfies the premise and yields no readings at all. The bound controls false passage. A guarantee of useful data or of detecting genuine transfer also needs a lower bound on the herald rate and assumptions about the signal supplied.
