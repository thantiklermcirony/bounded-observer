[All studies](../../README.md) · [Original source](../../../../papers/signal-2026-12-25/Inside-R130/Probe/Errors.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#signal)

# Cancelling the unknown phase

[Theorem](README.md) · [Numerical example](Example.md)

Write $m_0=1+(t f-E)/(2P)$ in the active segment and use $0\le t\le8,\ |E|\le1024$. Then $m_0\ge0.99$. The load increment in $g$ and its first two derivatives in $\log a$ have operator norms bounded respectively by
$$
 \frac{35}{2P},\quad \frac{35}{2P}\frac{12L}{b},\quad
 \frac{35}{2P}\left(\frac{12L}{b}+\frac{120L^2}{b^2}\right).
$$
Indeed differentiate $140[x(1-x)]^3$ on $[0,1]$ and bound $x(1-x)\le1/4$ and $|1-2x|\le1$. The localization is at the unloaded wall and the load depends on the given scale coordinate. This proves smoothness and smallness in this model, without specifying a material implementation.

## Uniform probe bound

Use the two amplitudes as in [Visser's transfer analysis](https://arxiv.org/abs/quant-ph/9901030),

```math
 F_\pm=\tfrac12\left(\sqrt{k/k_*}\,y\ \pm i y'/\sqrt{k k_*}\right).
```

Direct differentiation gives diagonal terms $\mp ik$ and off-diagonal $k'/(2k)$. The off-diagonal norm integral through any prefix is at most $t\max f/(4\cdot0.99P)\le9/P$ since the bump rises once and falls once. Removing the unitary diagonal phases, ordered integration bounds the transfer defect by $(9/P)/(1-9/P)<10/P$.

In real coordinates $`(y,y'/k_*)`$ the change to these amplitudes is a fixed unitary times $1/\sqrt2$ following scaling by $m_0^{1/4},m_0^{-1/4}$. Each diagonal scaling and inverse differs from one by at most $600/P$ by the mean value bound. Thus on every prefix the real pair differs from $(\sin\int k,\cos\int k)$ by less than $2000/P$ in Euclidean norm, by multiplying the three transfer bounds. The real pair stays in the same open semicircle as that reference. The angle error on the continuous lift from zero is below $5000/P$ by the tangent bound $e/(1-e)$ at displacement $e$.

Taylor expansion around $m_0=1$ gives

```math
 |k-k_*-(t f-E)/\sqrt2|\le(t f-E)^2/(2P).
```

Over the half interval the integrated remainder is below $300000/P$. Use the generous single bound

```math
 \left|\theta_L(E,t)-k_*b-(t-bE)/\sqrt2\right|\le D,\qquad D=10^6/P.
```

At fixed $E_0$ the phase gain at 8 exceeds $\pi$. At the first return $`|t_*/\sqrt2-\pi|\le2D`$.

## What the observer needs

Put $`\rho=s/s_*`$ and $\Delta=E-E_0$. Subtraction and the bound on $`t_*`$ give
$$
 |\delta-(\pi\rho-b\Delta/\sqrt2)|\le 2D(1+\rho)\le4D.
$$
No absolute phase of order $P$ has to be subtracted on the instrument. For absolute errors $\epsilon_\rho,\epsilon_\Delta$ in the two inputs add $\pi\epsilon_\rho+b\epsilon_\Delta/\sqrt2$ to the radius. If the energies are read separately use the sum of both error bounds. A positive bracket $[l,u]$ on the return and $[s_-,s_+]$ on the setting give $\rho\in[s_-/u,s_+/l]$. Bracketing the return by energy alone needs evidence on tracking and separation. A crowded unresolved spectrum does not supply this for free.

Only use a closed phase enclosure contained strictly in $(0,\pi)$. On it $m$ decreases, so evaluating the endpoints in reverse order gives a rigorous interval. The error multiplier is at most $\beta/\min\sin^2\delta$ on the enclosure. Close to either endpoint a tiny angle error can erase the useful information.

## Scope of the formal proof

The [Lean file](../../../../papers/signal-2026-12-25/Inside-R130/Probe/Turn.lean) verifies arithmetic implications including the phase estimate from the separate errors, gap inequalities from the sign conditions, flux rotation, subtraction and folding of a single spectral term. Differential equations, compactness, the transfer estimate and summation are written proofs.
