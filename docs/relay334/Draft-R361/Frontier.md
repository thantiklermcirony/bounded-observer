[R361 review draft](README.md) · [Reading guide](../README.md) · [Archived source](../../../papers/relay-2026-12-29/Draft-R361/Frontier.md) · [Lean index](../../../proofs/relay334.md) · [Rebuild](../build.py)

# The entire boundary for two local selectors

**R361 · Written extension of [the operational inequality](Path.md)**

How large can the raw signed score $q$ be if we allow a combined path defect of **at most** $D$? The two biases need not be equal. Under the product-mixture and instrument assumptions of Path, the following is the exact answer. Set $R=\max(0,1-D)$, $\tau=(\sqrt5-1)/2$.

| Range | Maximum score |
|---|---|
| $\sqrt{\tau}\le R\le1$ | $1-(1-\sqrt{1-R^2})^2/2$ |
| $`1/2<R<\sqrt{\tau}`$ | $1-(1-2v^2)^2/(2v^2)$, with $(1-v^2)^{3/2}/v=R$ and $`\tau<v<1/\sqrt2`$ |
| $0\le R\le1/2$ | $1$ |

Thus even the strategy for imitating quantum records changes with the tolerated error. The best strategy first biases both sides equally. It then pays to make one more predictable than the other. At $D=1/2$ knowing one question exactly suffices for perfect answers.

## Product components

Write the two conditional biases as $\sin\alpha,\sin\beta$ with angles in $[0,\pi/2]$. The least defect for them, by the disk inequality and the two-step construction, is $1-(\cos\alpha+\cos\beta)/2$. The least loss is $(1-\sin\alpha)(1-\sin\beta)/4$.

Set $v=\sin((\alpha+\beta)/2)$ and $u=\cos((\alpha-\beta)/2)$. Then

$$
u\sqrt{1-v^2}=(\cos\alpha+\cos\beta)/2,\qquad
\sqrt{(1-\sin\alpha)(1-\sin\beta)}=u-v .
$$

The allowed angles give $\max(v,\sqrt{1-v^2})\le u\le1$, and conversely those inequalities recover admissible angles by taking the sum and difference of $\arcsin v$ and $\arccos u$.

First fix the actual mean cosine $R>1/2$. Eliminate $u$ to minimize $R/\sqrt{1-v^2}-v$. Its derivative $Rv/(1-v^2)^{3/2}-1$ increases. At the upper endpoint $v=\sqrt{1-R^2}$ the derivative is nonpositive exactly when $v\le\tau$. The endpoint then minimizes, with $u=1$. Otherwise the unique stationary point has $u=(1-v^2)/v$ with $`\tau<v<1/\sqrt2`$. This obeys both lower bounds on $u$. These give the first two rows since $1-q=(u-v)^2/2$. At $R=1/2$ use $\alpha=\pi/2,\beta=0$. Less stringent budgets permit that same strategy.

## Mixtures cannot improve the result

The function $1-q$ in the table is convex and nondecreasing in $R$. On the symmetric part its derivative is $R(1-v)/v$ with $v=\sqrt{1-R^2}$. It increases with $R$. On the asymmetric part the derivative is $(1-2v^2)/(v\sqrt{1-v^2})$, since the stationary derivative in $v$ vanishes. Its derivative with respect to $v$ is $-1/(v^2(1-v^2)^{3/2})$ and $v$ decreases with $R$. The slopes agree at $\sqrt{\tau}$ and the latter slope vanishes at $1/2$. Continue the function by zero below $1/2$.

For each component its mean cosine is at least one minus its actual defect. Apply monotonicity and Jensen to the component bounds. This proves the same upper bound for the pooled raw score. Conversely use the attaining angles and the uniform relabelling of [Path](Path.md). This gives full uniform question tables with the stated visibility. Arbitrary lower nonnegative scores follow by locally flipping answers at random.

The [calculation](../../../papers/relay-2026-12-29/Draft-R361/path_check.py) checks the formula against direct angular minimization, the side mechanism and the complete answer probabilities. The derivative and optimization arguments are on paper.
