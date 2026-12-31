# The clock must keep its own place

**R523 · Independent conditional calculation · 31 December 2026**  
[Four-level replay](Draft-R523/Optimal.md) · [Commuting replay](Draft-R523/Word.md) · [Code](R523-storage.py) · [Output](R523-storage.txt)

A calculation can count elementary operations while supposing that the memory survives for free. Here is one way to charge for that memory in the same dynamics that advances the controller. The motivating example is the parallel project's local draft *Opening a stone*. It compares a move assisted by a vacancy with an unassisted change requiring both vacancy formation and a move. No measurements or fitted parameters from that draft enter the result below.

## A single adjustable rate

Suppose $B\ge1$ steps must finish before the first memory failure. While work is pending, let the instantaneous rates of the two possible events be

$$
\text{next correct step}=\nu u^a,\qquad
\text{first destructive change}=H\mu u^{a+1},
\qquad 0\le u\le1 .
$$

Here $\nu,\mu,a>0$ and $H\ge1$ is the number of exposed memory sites in the simple additive model. A possible interpretation with temperature in energy units is $u=\exp(-G/T)$ with movement barrier $E$ and additional formation barrier $G$, so $a=E/G$. Only the rate law is used. This is a new conditional model. A vacancy that helps with every intended step and never opens a path into the records would need its own physical implementation.

Allow any choice of $u$ based on the past, including varying it while waiting. Events are competing hazards with the displayed conditional intensities, no simultaneous jumps and no other failure or reset mechanism. The attempt stops at success or the first failure. Require almost sure termination and probability of success at least $p$, with $`0<p<1`$ and $p\ge 1/(1+C)$ for $C=H\mu/\nu$. The cost is expected elapsed time per attempt, counting failed attempts as well. The rate model uses elapsed time as an input, so it cannot derive time itself.

## Sharp cost

Let

$$
L_B=\frac{C^a}{\nu}\frac{B^{a+1}}{[a(p^{-1/a}-1)]^a}.
$$

**Every policy and the best policy obey the following bound** on the optimum expected time $`\tau_*`$.

```math
p^{(a+1)/B} L_B \ \le\ \tau_* \ \le\ L_B.
```

The two bounds have the same leading constant for fixed $p,a$ as $B$ grows. The exact optimum is given below. It uses only stage-dependent settings. A controller does not need to measure the elapsed waiting time to attain it.

### Proof, including adaptive control

Let $s_0=1$ and $s_i$ be the probability that the first $i$ steps complete without a failure. During stage $i$ define the occupation measure by integrating over time and all histories still at that stage. Its mass $T_i$ is the unconditional contribution to mean time. By the conditional rate assumptions,

$$
s_i=\int \nu u^a,\qquad s_{i-1}-s_i=\int H\mu u^{a+1}
$$

over this same measure. Infinite mean time is harmless for a lower bound. For finite time, convexity of $y^{1+1/a}$ applied to $y=u^a$ gives

$$
T_i\ge\frac{C^a}{\nu}
\frac{s_i^{a+1}}{(s_{i-1}-s_i)^a}
=\frac{C^a}{\nu}s_i x_i^{-a},
\qquad x_i=s_{i-1}/s_i-1 .
$$

We have $`0<x_i\le C`$ since $s_i>0$. Conversely any such sequence can be attained with equality by choosing $u_i=x_i/C$ throughout stage $i$. Its conditional success probability is $1/(1+x_i)$. Thus this reduction loses nothing to time variation, feedback or randomization. If final success exceeds $p$, increasing $x_B$ to make it equal to $p$ lowers the cost and still has $x_B\le1/p-1\le C$.

Set $z_i=s_i^{-1/a}$, $\Delta_i=z_i-z_{i-1}$. Integrating the derivative of $s^{-1/a}$ between the two successive probabilities gives

$$
\frac{(1+x_i)^{-(a+1)}}{(a\Delta_i)^a}
\le \frac{s_i^{a+1}}{(s_{i-1}-s_i)^a}
\le \frac1{(a\Delta_i)^a}.
$$

Apply the arithmetic-geometric mean inequality to the sum of the lower bounds, with $\prod_i(1+x_i)=1/p$ and $\prod_i\Delta_i\le((p^{-1/a}-1)/B)^B$. This proves the claimed lower bound. For the upper bound choose equal positive increments of $z$. Every $x_i$ is then at most $1/p-1$, and summing the upper bounds gives $L_B$.

### Exact optimum

The reduced sum is convex in $s_1,\ldots,s_{B-1}$. Each term is the perspective $v(u/v)^{a+1}$ of a convex function, with $u=s_i$ and $v=s_{i-1}-s_i>0$. Strictness of that power gives equality in convex mixing only if $u/v$ agrees at every stage. Starting from $s_0=1$ this forces the same sequence. Differentiating the two contributions containing $s_i$ gives the stationary equations

$$
x_{i+1}=x_i[1+(1+1/a)x_i]^{-1/(a+1)},
\qquad \prod_{i=1}^B(1+x_i)=1/p .
$$

The recursion is continuous, increasing in its input and strictly less than the input at positive arguments. At $x_1=0$ the product is one. At $x_1=1/p-1$ it is at least $1/p$. Thus a unique feasible solution exists, readily found by bisection. For $B=1$ use $x_1=1/p-1$. Convexity proves global optimality. The optimum becomes more protective near the end, when a failure would waste more completed progress.

One fixed knob setting already gives the same order. Take $x=p^{-1/B}-1$ throughout. Summing the geometric sequence gives mean time $(C^a/\nu)(1-p)x^{-(a+1)}$. This comparison avoids claiming that an exact continuously tunable schedule is free. Even a fixed setting must be physically available and stable.

## Consequence for finite clock simulations

If each primitive in a literal serial replay requires one such protected advance, $p,a,\nu,\mu$ are fixed and $H$ exposed sites remain at risk throughout, the optimal mean time is of order $H^a B^{a+1}$. Substituting $B$ of order $n\log n$ for the algebraic construction or $n^2$ for the commuting example gives different physical costs. The first model approximates the target with an algebraic gate library. The second uses a different pulse library and a fixed trajectory tolerance. These scalings refer to the specified implementations. They do not compare all possible observers.

If step and failure rates instead have the **same** dependence on $u$, every step has conditional success $1/(1+C)$ regardless of cooling. Whole-run success falls to $(1+C)^{-B}$. Thus a positive difference in barriers is doing identifiable work in this model. An independent, temperature-insensitive failure channel could remove the benefit. Parallel motion, error correction, restoration after a fault, time-varying numbers of exposed sites, or separate baths change the premises.

A discriminating check would first measure both hazards independently as the setting changes. Eliminating $u$ predicts a straight line of slope $1+1/a$ for log failure rate against log step rate. Then freeze those parameters and test completion probabilities and waiting times at unseen lengths. Correlated failures or nonconstant rates during an attempted step would call the model into question. No such observations are reported here. The argument is on paper, outside the Lean inventory.
