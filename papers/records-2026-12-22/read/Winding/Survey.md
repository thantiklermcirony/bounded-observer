[All studies](../../ORDER.md) · [Original source](../../collection/Winding/Survey.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Does the later interval equal the stored estimate?

[Guide](README.md) · [Calculation](../../collection/Winding/survey.py) · [Results](../../collection/Winding/survey.txt) · [Earlier use of the archive](../Return-Field/Sky.md)

**In a window covered by the survey, the stored estimate is too long under both slope and error limits tested below.** The calculation allows the expansion history to vary freely between measurements within those limits. The observation concerns cosmic expansion. No experiment here detected an internal rotor or tested a microscopic mechanism.

## 1. Compare the ends of a window directly

Use the six radial distance summaries in [DESI DR2 Results II](https://arxiv.org/abs/2503.14738). The [distributed values](https://raw.githubusercontent.com/CobayaSampler/bao_data/master/desi_bao_dr2/desi_gaussian_bao_ALL_GCcomb_mean.txt) and [covariance](https://raw.githubusercontent.com/CobayaSampler/bao_data/master/desi_bao_dr2/desi_gaussian_bao_ALL_GCcomb_cov.txt) are archived [here](../../collection/Return-Field/desi_gaussian_bao_ALL_GCcomb_mean.txt) and [here](../../collection/Return-Field/desi_gaussian_bao_ALL_GCcomb_cov.txt). Interpret each $D_H/r_d=c/(H r_d)$ as a sample of a single function $D(y)$ at $y=1+z$. This takes the survey's compressed distances, effective redshifts and common comoving ruler as inputs. The common conversion cancels.

Let $x=\log(a/a_{\rm today})=-\log y$ and $F(x)=1/H(x)$. For log-scale half-width $d$, write the later duration and the estimate from the earlier record as

```math
 T(x,d)=\int_0^d F(x+u)\,du,\qquad M(x,d)=\int_0^d e^{3u}F(x-u)\,du .
```

At fixed centre $y_0$, put $y_\pm=y_0 e^{\pm d}$ and $h(y)=\log[y^{3/2}D(y)]$. Then
$$
 \frac{\partial_d T}{\partial_d M}
 = \exp[h(y_-)-h(y_+)] .
$$
Use the two outermost rows, $y_-=1.51$ and $y_+=3.33$, hence $y_0=2.24239$ and $d=0.39543$. The central ratio is **0.77343**. This compares the additional contributions as the window widens. The ratio of integrals requires information between measurements.

**Pure pressureless scaling.** If $H\propto y^{3/2}$ throughout, all $G_i=y_i^{3/2}D_i$ must equal one number. The two outer values are $40.5671\pm0.7958$ and $52.4511\pm0.6141$. To make all six intervals $G_i\pm t E_i$ overlap requires $t\ge8.4289986$ to the displayed precision, where $E_i=y_i^{3/2}\sigma_i$ and $\sigma_i$ is the reported marginal error. The exact threshold is the largest $|G_i-G_j|/(E_i+E_j)$, attained by these two rows. The radial covariance submatrix is diagonal. Inverse-variance fitting a single constant to all six gives 47.4402 and a quadratic residual of 184.64. This checks the pure scaling assumption. The numbers do not measure the abundance of pressureless matter in a mixed universe.

## 2. Bound the actual ratio with a slope limit

At $y_0=1.934$ choose $d=\log(1.934/1.51)=0.24748$. This puts the two ends at 1.510 and 2.47706. A doubling on both sides would require an endpoint ratio of four, larger than the survey span. Without a condition between points, a smooth positive increase of $D$ confined to either half away from the sampled nodes can raise either integral arbitrarily.

Suppose $\log H$ is absolutely continuous in $\log y$ across the six rows with $0\le d\log H/d\log y\le B$ almost everywhere. Assume each true radial distance lies in $[L_i,U_i]=[D_i-t\sigma_i,D_i+t\sigma_i]$. For every $y$ between the extreme rows,

```math
 D_-(y)=\max_i L_i\min\{1,(y_i/y)^B\}
 \ \le D(y)\le\
 D_+(y)=\min_i U_i\max\{1,(y_i/y)^B\}.
```

This follows by integrating the slope limits from each observation. Both envelopes are nonincreasing. The central data admit a piecewise linear interpolation in log coordinates under both slope limits, so these assumptions leave a nonempty class.

| Slope limit $B$ | Error allowance $t$ | Enclosed $T/M$ |
|---:|---:|---:|
| 2 | 2 | 0.7812 to 0.9938 |
| 3 | 1 | 0.7844 to 0.9990 |

The bounds are rounded outwards. The second upper margin is small. These are sensitivity boxes with additional shape assumptions. They have no assigned confidence level. The window, limits and method were chosen after looking at the data. Other histories, wider errors or a different interpretation of the compressed survey distances can change the conclusion.

**Replay.** From this directory run `python -B survey.py` with python-flint 0.9.0 and assertions enabled. The script verifies both files by hash. Split the central error interval into eight pieces, using the same piece on both sides. For each piece take 2,048 equal panels $[u_j,u_{j+1}]$. Bound the later integrand between $D_-(y_0 e^{-u_j})$ and $D_+(y_0 e^{-u_{j+1}})$. Bound the earlier integrand between $e^{3u_j}D_-(y_0 e^{u_{j+1}})$ and $e^{3u_{j+1}}D_+(y_0 e^{u_j})$. Divide lower sum by upper sum and conversely, then take the outer bounds across pieces. This includes every admissible history without fitting a curve or restricting the answer to a grid of possible measurements.

