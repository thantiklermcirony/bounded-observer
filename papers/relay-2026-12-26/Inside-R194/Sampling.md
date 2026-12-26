# Can a finite controller pay for success and look unchanged?

**R194 · Daniel John Murray · Prospective measurement design**

[Calculation](sampling.py) · [Earlier frame comparisons](README.md#the-frame-comparison)

An experiment may work only some of the time. If a successful run must take positive energy from a finite controller, compare the controller after success with its **unconditional starting state**. One bounded score suffices. No lower bound on the energy withdrawn is needed if every allowed drop is resolved by the score. The numbers here are synthetic.

## 1 · A single score instead of a search over cuts

Arrange all possible controller energies in increasing order and number them $0,\ldots,L-1$. Count distinct energies, including reachable end levels. For a gain reverse the order. More generally use any ordered classes such that every successful transition lowers the class index by at least one. Let $p>0$ be the unconditional success probability, $T_j$ the initial probability of index at least $j$, and $S_j$ the corresponding final probability conditional on success. Then

```math
 T_j\ge p S_{j-1}\qquad(1\le j<L),\qquad S_0=1,\quad S_{L-1}=0 .
```

An output at or above $j-1$ requires input at or above $j$. This argument also holds for coherent inputs if the successful operation is trace nonincreasing and every successful Kraus operator has that block support. Project its output onto the selected classes. The projected operator kills the entire low input subspace, and the sum of its squared norms is bounded by the weight on the remaining input subspace. Failure branches can do anything consistent with the channel.

Fix $`0<p_0\le1`$ **before** looking at the counts. For $L\ge2$ use

$$
 Z=\sum_{j=1}^{L-1}p_0^{L-1-j},\quad
 f(k)=Z^{-1}\sum_{j=1}^{k}p_0^{L-1-j},\quad
 c=p_0^{L-1}/Z .
$$

If $p\ge p_0$, multiply $T_j\ge p_0 S_{j-1}$ by the displayed weights and sum. All interior terms cancel against the successful score. Thus

$$
 D=\mathbb E_{\rm start}f-\mathbb E_{\rm success}f\ge c .
$$

This convex combination proves that at least one tail drops by at least $c$. With $p_0=p$ the bound is sharp. Choose the initial tails backwards from $T_{L-1}=c$ by $T_j=c+T_{j+1}/p$ for $`1\le j<L-1`$. Then $T_1=p$. Succeed precisely on nonzero levels and lower by one. Every tail drops by $c$. If $L=1$, a successful strict drop is impossible.

**Which tails?** A bound of $L$ distinct energies always permits ordinary energy cuts. For a shorter chain bound use the longest remaining path from each level in the allowed transition graph as its class index, counting edges. These cuts need not be energy cuts. For example, with energies $0,1,3,4$, equal starting probabilities on 1 and 4 and deterministic drops to 0 and 3, each drop costs exactly one. The longest chain has two levels. The class score drops by one but the largest ordinary energy tail drop is only one half. A monotone class assignment must be justified before quoting the stronger energy-cut result.

## 2 · A finite count rule

For each of $K$ comparisons, randomly assign independent, identically prepared runs to two arms with fixed sizes. In $n$ reference runs measure the initial score instead of running the process. In $N$ process runs retain the success flag on **every** trial and measure the final score on the $m$ flagged runs. This avoids an invasive initial energy measurement on the working controller. The reference must reproduce the unconditional input ensemble. Reusing a correlated controller without an independently justified reset invalidates this calculation.

Let $\widehat D$ be the difference of the two sample means. Set $b=\log(2K/\alpha)$, where $\alpha$ is the total allowed sampling error probability. For $m>0$ use

$$
 q_-=\max(0,m/N-\sqrt{b/(2N)}),\qquad
 r=\sqrt{\tfrac b2(1/n+1/m)} .
$$

One-sided bounded-variable concentration gives a lower bound $q_-$ on the flag probability and an upper bound $\widehat D+r$ on the mean recorded difference. For completeness, the second derivative of the centered log moment generating function for a variable in an interval of width $w$ is a tilted variance at most $w^2/4$. Integrate twice, add independent log bounds and optimize the exponential tail. For the difference of means the sum of squared widths is $1/n+1/m$. Conditional on $m$, the flagged outcomes form an independent sample of the conditional law, so the bound survives averaging over $m$. A union bound covers both errors and all $K$ settings. Zero flags give no exclusion.

Let at most a fraction $\rho$ of the population of flags be false positives. Let $e$ bound the sum of the absolute mean score biases from preparation mismatch and measurement errors. Genuine flagged successes must themselves be a trace-nonincreasing branch with the strict drop property. Its probability is at least $(1-\rho)q_-$ on the confidence event. Contamination changes a bounded mean by at most $\rho$. Reject the specified controller model on a setting only when both hold,

```math
 (1-\rho)q_-\ge p_0,\qquad \widehat D+r+e+\rho<c .
```

These are simultaneous confidence statements. Bounds on contamination and calibration are supplied separately. If they are statistical too, allocate them an additional error budget. Missed successes lower the attainable rate. An energy-selective flag that injects energy or changes the controller must be included in the operation being tested. Do not discard missing score readings. Impute 1 at the reference and 0 after a flag for a conservative upper bound.

## 3 · Illustrative counts and cost

Use four ordered classes, $p_0=0.55$, $K=13$, $\alpha=0.05$, $\rho=0.005$, $e=0.010$. The thirteen settings illustrate the size of [the earlier energy protocol](README.md#the-frame-comparison). It must be independently established which signed drop is under test in each setting.

| Lowest to highest class | 0 | 1 | 2 | 3 | Total |
|---|---:|---:|---:|---:|---:|
| Reference | 1000 | 700 | 500 | 300 | 2500 |
| Flagged out of 5000 attempts | 1200 | 840 | 600 | 360 | 3000 |

Here $\widehat D=0$, the genuine flag probability lower bound is about 0.57212 and the score upper bound is 0.06289. The required score drop is at least 0.08981. These invented counts **would exclude the specified four-class model**. The very same no-change comparison would be inconclusive with five classes at the chosen rate, where the required drop falls to 0.04533. Thirteen such settings would cost 97,500 initializations plus calibration, with no promise of obtaining that many flags.

The assay must resolve every class boundary used. For a calibrated scalar energy error at most $h$, levels separated by more than $2h$ can be distinguished by midpoint cuts. With a known misclassification probability $\eta$ on an arm, its contribution to mean score error is at most $\eta$ since $0\le f\le1$. The error limit must hold on the accepted population for the success arm. Unresolved within-bin transitions, more hidden levels, a second store or a mixture of opposite signs can all defeat the premise. An exclusion constrains the proposed energy source under the calibration. It does not identify a unique alternative law.
