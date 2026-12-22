[All studies](../../ORDER.md) · [Original source](../../collection/Flow/Range.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# A cost bound on observable changes

[Guide](README.md) · [Exact finite interpolation](Interpolate.md) · [Calculations](../../collection/Flow/range_cost.py) · [Numbers](../../collection/Flow/range_cost.txt) · [Lean](../../collection/Flow/Flow.lean)

Suppose someone proposes to produce the starting pattern using only a small range of wave propagation distances. [Interpolation](Interpolate.md) shows why finitely many amplitudes alone cannot settle that question. Here we restrict the strength of the allowed operations and use a combination of actual sky readings. The result is conditional on the choice of operation and on a fixed primordial spectrum.

## 1. Observable instead of hidden coefficients

Use the previous [weighted sky combination](../Departure/Sky.md) on the original 1,957 sampled degrees and 90 bands. Call it $J_{\rm sky}$ to distinguish it from the density weight. Each degree gives a real symmetric matrix $M_n$ of signed products including projection, power and the previous normalized weights. Thus for correlated amplitude vectors $Z_n$,
$$
 J_{\rm sky}=\sum_n Z_n^T M_n Z_n .
$$
The baseline $Z_n=e_0$ at $Y=10600$ gives $J_0=-1.485489$. The measurement has value 2.137852. An agreement with all 90 measured central values to within one quoted error would require $J_{\rm sky}\ge1.137852$ up to the displayed rounding. This uses the sum of absolute weights equal to one. It does not make such an agreement a statistically required threshold.

Consider a finite list of changes indexed by $r$. Each has a signed coefficient $p_r$, field index $i_r$ and distance $0\le t_r\le R$. The field indices are the seven coordinates of [Preparation](Preparation.md). Let $K_i(b,t)=\sin(bt)$ for velocities and $\cos(bt)-1$ otherwise. Define
$$
 Z_n=e_0+\sum_r p_r K_{i_r}(b_n,t_r)e_{i_r},\qquad
 L=\sum_r |p_r|.
$$
Here $L$ is a gain budget in the chosen coordinates. The common input normalization must stay fixed for this bound. Neither $L$ nor $R$ has been equated to a universal energy or a preparation age.

Define two bounds over the allowed fields and distances

```math
 A\ge\max_{i,t}\left|\sum_n (M_n)_{0i}K_i(b_n,t)\right|,\quad
 D\ge\max_{i,j,t,u}\left|\sum_n (M_n)_{ij}K_i(b_n,t)K_j(b_n,u)\right|.
```

Expanding the quadratic response and applying the triangle inequality gives
$$
 J_{\rm sky}-J_0\le 2 A L+D L^2 .
$$
The finite sum inequality and inversion by monotonicity appear in filtered_score and necessary_cost in [Flow.lean](../../collection/Flow/Flow.lean). This uses a single shared filter across frequencies. It does not treat arbitrary independent random fields as coherent.

## 2. Bounding all distances

Use 96 subintervals on each distance axis. For velocity columns the kernel and its distance derivative are bounded by $\min(1,bR)$ and $b$. For other columns they are bounded by $\min(2,(bR)^2/2)$ and $b\min(1,bR)$. Multiply each derivative bound by half the grid spacing and sum with absolute matrix weights. For products use the sum of both partial bounds. Adding these to the maxima on the grid covers the continuous distance choices for fixed matrices by the mean value theorem. The matrices and derivative padding are floating-point evaluations, without interval certification of the evolution.

With $\chi=0.2725616183$ rulers as in [History](History.md), the following are necessary lower bounds on $L$ from this one observable, rounded down.

| Maximum distance | All three loadings, no motion | Mean loading and compensated motion | All seven fields |
|---|---:|---:|---:|
| $\chi/8$ | 1.19 | 0.591 | 0.586 |
| $\chi/16$ | 4.75 | 1.17 | 1.16 |
| $\chi/32$ | 18.97 | 2.33 | 2.31 |
| $\chi/64$ | 75.86 | 4.67 | 4.62 |

The difference in scaling has a simple origin. At small distance the allowed density response changes quadratically and the velocity response linearly. At fixed nonzero required change the gain must eventually grow at least as $R^{-2}$ for density-only changes or $R^{-1}$ when velocities are included. Near saturation is not claimed. The sharper two-frequency bounds in [Interpolate](Interpolate.md) use prescribed responses instead of a projected statistic.

A physical model bounding the available gain would turn the calculation into a limit on how short a successful preparation could be. The initial constraint equations alone give no such universal limit here.
