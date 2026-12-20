# A finite crossing count need not give a finite entropy or response

**Bounded Observer · 20 December 2026 · Endpoint test for the many-kinds argument**

[Calculation](threshold.py) · [Values](threshold.json)

The local Kinds draft asks what happens if more and more types can cross a strip. An exponential count of types competes with exponential suppression across the strip. This sets a threshold. What happens **at** the threshold is a different question.

## 1. A tower of pure pairs

Use positive $T$, width $w>0$ and shells $j\ge1$. Set
$$
 m_j=jT\log 2,\quad d_j=\lfloor 2^j/j^p\rfloor,\quad
 y_j=e^{-2wm_j},\quad u_j=\frac{y_j}{1+y_j}.
$$
Take $p>0$. The floor still gives $d_j\sim 2^j/j^p$. At each of the $d_j$ places in shell $j$ put a pure pair across the gap,
$$
                 (|00\rangle+\sqrt{y_j}|11\rangle)/\sqrt{1+y_j}.
$$
Give the strip an independent pure register. This is a chosen state family. It takes exponential attenuation of amplitude as an input. It assumes neither a local evolution creating these pairs nor a physical particle spectrum. The cumulative count has exponential growth rate $1/T$ with a polynomial correction. It does not satisfy a constant-factor two-sided exponential bound.

For any finite truncation the sides together are pure. Any purifying system factors off, so the least room entropy equals the sum of the individual entropies. No general additivity assumption on mixed states is involved. Use natural logarithms and define the crossing count, entropy and magnitude of the width derivative by

```math
 C=\sum_j d_j y_j,\qquad
 S=\sum_j d_j[\log(1+y_j)+2wm_j u_j],\qquad
 D=\sum_j d_j\,4w m_j^2 u_j(1-u_j).
```

The last equality follows by differentiating each finite sum. These are limits of nonnegative partial sums. When $C$ converges the probability of any excitation beyond shell $J$ is at most $\sum_{j>J} d_j y_j$. Finite product vectors embedded by zero tails are Cauchy since their tail overlaps tend to one. The limiting state has the stated entropy by the product distribution and monotone convergence of its information content.

## 2. Three different endpoint tests

At $`w_*=1/(2T)`$ the three series have terms comparable to $j^{-p},j^{1-p},j^{2-p}$ respectively. Therefore

| Quantity finite at $`w_*`$ | Necessary and sufficient |
|---|---|
| Crossing count | $p>1$ |
| Least entropy | $p>2$ |
| Magnitude of the width derivative | $p>3$ |

For $`w>w_*`$ all three converge and for $`0<w<w_*`$ all three partial sums diverge. Where the endpoint entropy is finite its actual right derivative is $-D$, allowing $-\infty$. For $p>3$ the derivatives on a bounded interval to the right have a summable majorant. For $`2<p\le3`$ each term decreases, so the magnitude of every right difference quotient is at least that of the first $J$ terms. Take the lower limit and then $J\to\infty$.

At $p=2$ there is a finite count but infinite required entropy. At $p=3$ the entropy is finite and there is no finite first response to width. For the unweighted exponential tower all three quantities diverge at equality. These facts preserve the critical **infimum** of widths. They prevent identifying all three endpoint conditions from the exponential growth rate alone.

## 3. Scope

A width derivative differs from a variation of energy at fixed width. This is a counterexample to conflating finiteness conditions. The local Kinds statements using separate decay hypotheses strictly above or below threshold are compatible with it. There is no conclusion here about the split property of a continuum field algebra. That is a separate operator-algebraic condition, reviewed by [Fewster](https://arxiv.org/abs/1601.06936). The [calculation](threshold.py) uses integer degeneracies and stable summands for three towers. It checks finite block behaviour and a derivative away from the threshold.
