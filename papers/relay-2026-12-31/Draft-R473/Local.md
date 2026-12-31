# How soon can a reader see a changing clock?

**Daniel John Murray · The Bounded Observer · R473 · 31 December 2026 · Local research draft**

[Guide](README.md) · [Lean budgets](Reach.lean) · [Path checks](local.py) · [Transcript](local.txt) · [The global test](Turns.md)

Consider a reader who must travel to a clock before asking what it reads. Travelling and consulting the clock draw on the same finite allowance. We can calculate exactly how well the reader could distinguish two worlds, giving it arbitrary coherent control and memory within that allowance.

## The experiment

Start at position $z=0$ on a long cyclic line. A query is a coherent choice of staying put, advancing or retreating one place, or applying a clock or its inverse at the current site. A clock call changes phase without displacement. One query spends one unit of budget, including an idle branch. Interleaved operations may depend on position, use auxiliary memory, introduce superpositions and keep measurement results. They cannot translate the position, create another travelling copy, reach a second site or call the clock free of charge. The final reading may resolve position but cannot mix different sites. Any countable classical randomness can be averaged at the end. We use finite circuits. No recorded outcome may be silently discarded when scoring.

There are two equally likely hypotheses. A passive clock multiplies by $e^{i\mu}$. An active clock has the same phase until a point $d$ steps ahead, then advances by $\lambda=2\pi/w$ per site over $w$ edges. The phases agree after the strip. Take $w$ a positive multiple of four, $w\ge 8$. Through the first perfect discrimination time require no access to the far end from either direction and no wraparound of paths. For example $N>2(d+w+2)$ sites suffice. The local phase of the active clock in the reachable region is
$$
 \mu+\lambda h(z),\qquad h(z)=\max(0,z-d).
$$
The far end is never needed. The same proof works with a known additional phase profile common to both hypotheses, compensated by local control.

In the **calibrated** experiment $\mu$ is known. In the **uncalibrated** experiment one unknown $\mu$ is held constant across the entire run, with no correlated calibration resource. We give both the performance averaged over a uniform common phase and the best guarantee at the worst fixed common phase. These coincide here. Each test must give a decision after at most $q$ queries.

## Optimal performance

Let $\Delta$ be twice the optimal success probability minus one. This is the largest difference in the probabilities of declaring the active device, using equal priors. Put $`k=(q-d)_+`$, $B(k)=\lfloor k^2/4\rfloor$. Then

```math
 \boxed{\Delta_{\rm known}=\sin\!\left(\min\{\pi/2,2\pi B(k)/w\}\right),\qquad
 \Delta_{\rm unknown}=\sin\!\left(\min\{\pi/2,\pi B(k)/w\}\right).}
```

| Event | Calibrated | Uncalibrated |
|---|---:|---:|
| First nonzero advantage | $d+2$ | $d+2$ |
| First perfect test | $d+\lceil\sqrt w\rceil$ | $d+\lceil\sqrt{2w}\rceil$ |
| Example with $d=40$, $w=128$ | 42, then 52 | 42, then 56 |

The square root appears because there are two ways to spend the remaining calls. Travelling deeper increases the phase per reading. Every extra move costs one opportunity to read. The best rectangle is as close to a square as integer steps allow. No spatial norm is used in this calculation. The line, allowed moves and phase ramp are part of the model.

## A probability bound

For a real trigonometric polynomial $p$ of degree at most $D$ with $0\le p(t)\le1$ for every real $t$,

```math
 |p(t)-p(0)|\le \sin\!\left(\min\{\pi/2,D|t|/2\}\right).
```

For completeness, put $f=(1-\epsilon)(2p-1)$ with $0<\epsilon<1$. The Bernstein–Szegő inequality gives $|f'|\le D\sqrt{1-f^2}$. Here is a short proof for $D>0$. If violated, choose a cosine of frequency $D$ agreeing in value and derivative sign at that point. The difference has alternating strict signs at the $2D$ cosine extrema on a period. In the arc containing the point it crosses in the wrong direction because its derivative there has the sign of the cosine derivative. This forces at least two extra zeros. Multiplication by $e^{iDt}$ gives an ordinary polynomial of degree at most $2D$ in $e^{it}$, a contradiction. Integrate the bound on the derivative of $\arccos f$ and let $\epsilon$ decrease to zero. Two cosines separated by an angle at most $a\le\pi$ differ by at most $2\sin(a/2)$. Constants give the case $D=0$.

This is the real trigonometric inequality. See [Erdélyi on Bernstein inequalities](https://people.tamu.edu/~terdelyi/papers-online/LAJUNE24.pdf#page=2). For the broader method of bounding the degree of a quantum algorithm's acceptance probability see [Beals and collaborators](https://arxiv.org/abs/quant-ph/9802049). Here the frequency tracks the sum of heights visited by each history.

## Why arbitrary adaptive readers cannot do better

Replace $\lambda$ by a real parameter $t$ on the accessible sites. The intermediate models need only be unitary for all $t$. There is no physical assumption of continuous controllability. Defer measurements by copying their outcomes into memory and conditioning later operations on that memory. Expand every final amplitude over query choices. Each history contributes a coefficient independent of $t,\mu$ times
$$
   e^{i(s\mu+ft)},\qquad s=\sum_r \epsilon_r,\qquad f=\sum_r \epsilon_r h(z_r),
$$
where $\epsilon_r=\pm1$ on clock calls. For known $\mu$ interleaved operations may depend on its known value, absorbed in the coefficients. Every event probability has frequencies given by **differences** of the two histories' $f$ values.

If a path reaches positive height $a$, at least $d+a$ calls are spent moving and at most $k-a$ remain. Thus $|f|\le a(k-a)\le B(k)$. The calibrated probability has degree at most $2B(k)$. A path never entering the strip contributes zero frequency.

For the uncalibrated upper bound average over $\mu$. Only pairs with equal $s$ remain. Only equal final positions can interfere. Follow one history and then the reverse of the other. This closed path of length at most $2q$ has an equal number $b$ of forward and inverse clock calls. If the maximum height $a$ is positive the path uses at least $2(d+a)$ translations. Hence $a+b\le k$. Each of the two unsigned sums of heights belongs to $[0,ab]$, so their difference has absolute value at most $ab\le B(k)$. The averaged degree is at most $B(k)$. A worst-case guarantee cannot exceed the uniform average. The probability bound proves both upper bounds up to their saturation times.

The [Lean statements](Reach.lean) formalize the integer frequency inequalities from these travel and sign constraints, optimal rectangular counts and the example thresholds. The history expansion, frequency interpretation and analytic inequality are written proofs.

## Attaining the bounds

For $q>d$ use $d$ forward moves, then $a=\lfloor k/2\rfloor$ advances and $b=k-a$ clock calls. The accumulated height of the clock calls can be any integer from zero through $ab$. For $b>0$ write the desired integer as $rb+s$, $`0\le s<b`$. Make $b-s$ calls at height $r$, the other $s$ one level deeper, then finish the advances. The construction stays within height $a$. The zero-budget case is immediate.

Use a coherent two-way control with equal weights. All branches end at the same location.

* With calibration choose accumulated height $\min(B(k),w/4)$ in each branch. Use forward clock calls on one branch, inverse calls on the other. Remove the known common-clock contribution. The relative phase difference between the hypotheses is twice the selected height times $\lambda$.
* Without calibration use only forward calls. One branch spends all $b$ calls at height zero. The other achieves $\min(B(k),w/2)$. The common phase cancels, including for every fixed unknown $\mu$.

For two equally weighted branches whose relative phase changes by $\varphi$, the difference of the two reader density matrices has eigenvalues $\pm|\sin(\varphi/2)|$. Project onto its positive eigenspace. This realizes the stated differences and gives a perfect test at $\varphi=\pi$. After that budget one may stop early. [Numerical checks](local.txt) include a failure of the calibrated witness under unknown phase.

## What the times count

The results concern ideal use of a specified finite menu. In [the twenty-component motion](Field.md) each tick contributes at most one exchange to a history, so the same polynomial upper bounds apply. Two controlled ticks suffice to implement a query. An uncontrolled time series need not provide the menu. The distinction matters when translating the result into an experiment.
