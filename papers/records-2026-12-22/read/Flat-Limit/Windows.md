[All studies](../../ORDER.md) · [Original source](../../collection/Flat-Limit/Windows.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Two observation windows answer a question that one cannot

[Guide](README.md) · [Numerical tests](../../collection/Flat-Limit/two_windows.py) · [Output](../../collection/Flat-Limit/two_windows.txt) · [Earlier time-domain result](https://github.com/thantiklermcirony/bounded-observer/blob/c6bf12fe34bd38f21261844b8117775915718c28/papers/clock-control-2026-12-20/HiddenMode.md)

**Question.** Suppose we pool observations into categories and read how a signal spreads over the resulting map. Does the category itself supply a complete state for these dynamics? There is an exact answer using two measurements, even if each channel is normalized against its own return. This result concerns positive self-adjoint linear dynamics. It cannot be assumed for arbitrary learned dynamics.

Let $L$ be a finite symmetric positive semidefinite graph Laplacian. Let $U$ have orthonormal columns, one normalized indicator per group. The reported matrix at smoothing time $t>0$ is
$$R_t=U^T(I+tL)^{-1}U,\qquad K_t=(R_t^{-1}-I)/t.$$
Equivalently, $R_t$ averages the heat evolution over an exponential distribution of observation times of mean $t$. The columns of $U$ set a known calibration. In the full orthogonal decomposition write

```math
L=\begin{pmatrix} A&B\\B^T&C\end{pmatrix}.
```

Block elimination gives $K_t=A-tB(I+t C)^{-1}B^T$. For $`s<t`$,
$$\boxed{K_s-K_t=(t-s)B(I+sC)^{-1}(I+tC)^{-1}B^T.}$$

The two middle factors share eigenvectors and their product is strictly positive definite. The rank of the difference is **exactly the rank of the coupling to the forgotten coordinates**. Equality at just two windows forces $B=0$, which makes the reported subspace invariant and gives closure for every window and the entire heat evolution. Equality of the traces already suffices in exact arithmetic. This rank counts independent visible directions coupled to omitted states. It does not count all hidden states.

If the spectral norm of $C$ is bounded by $M$, the trace gap lies between

```math
(t-s)\|B\|_F^2/[(1+sM)(1+tM)]\quad\text{and}\quad (t-s)\|B\|_F^2.
```

Without an upper frequency bound, arbitrarily fast modes can be difficult to see. Memory after coarse observation is a longstanding subject, including [Mori–Zwanzig approaches](https://arxiv.org/abs/2305.20083).

## What if the gains are missing?

Suppose only $D_{ij}=R_{ij}/\sqrt{R_{ii}R_{jj}}$ is available and the constant mode is conserved. With $h_i$ the square root of group size, $R h=h$. Solve $`a_i(Da)_i=h_i^2`$. Then $R=\mathrm{diag}(a/h)D\mathrm{diag}(a/h)$. This is the same convex scaling proof as in [the map correction](Correction.md), with linear term $-\sum h_i^2 b_i$ and $a_i=e^{b_i}$. It requires positive comparisons and known relative group sizes. Loss of the constant mode or missing gain calibration removes this argument.

## A sharp control and three applications

Take four nodes, group the first two together and the last two together. Give each internal pair weight one. Connect node 1 to 3 with weight one and 2 to 4 with weight two. At window one the two reported nodes look **exactly** like an autonomous pair with edge weight $17/12$. At window two they disagree. The trace gap is $1/66$. Changing the weight two to one restores exact closure. A single window cannot distinguish these two types of explanation.

Using the repository's supplied category labels and reconstructed graphs, both windows were **calculated from the same graph**. No biological time series is involved. The last column is the Frobenius error in predicting $R_2$ by $(I+2K_1)^{-1}$ divided by $`\|R_2\|_F`$.

| Graph | Categories | Coupling rank at tolerance $10^{-7}$ | Predicted second-window relative error |
|---|---:|---:|---:|
| Olsson | 9 | 8 | 3.65% |
| Moignard2015 | 5 | 4 | 5.65% |
| Paul | 20 | 19 | 3.45% |

In every case the one protected direction is the known constant mode. Every independent category contrast couples to information inside the categories in this model. This is consistent with the earlier [particle forecasting result](../Rescue-Window/Exchange/Particles.md) in the limited sense that present labels can omit predictive information. The two physical mechanisms have not been equated.
