[All studies](../../ORDER.md) · [Original source](../../collection/Live-Relay/Precision.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# What an error of one billionth does

[Guide](README.md) · [Four channels](Four.md) · [One faster response](Fast.md) · [Test](../../collection/Live-Relay/precision.py) · [Output](../../collection/Live-Relay/precision.txt)

## 1. Finite measurement error and pulse imbalance

For a box of possible readings let $D=2AB-RC$. Both $D$ and $AB$ are affine in each variable separately. If the 16 corners have positive $D$, so does the box by successive interval interpolation. The ratio $m^2AB/D$ then has its extrema at corners because it is fractional linear in each variable with a denominator of fixed sign. This is a direct finite test for measurement error. If $D$ crosses zero, this detector rejects the reading.

In the scaled fixed-amplitude family the four outputs have orders $L^2,L^3,L^3,L^4$ at equal widths. A nonvanishing leading $D$ of order $L^6$ therefore requires control of the fourth reading to error $o(L^4)$ for a generic vanishing error estimate, alongside errors $o(L^2),o(L^3),o(L^3)$ in the others. Exceptional numerators can reduce the requirement. Errors in the balances $\int c,\int d$ matter separately. For example, replacing $c$ by $c+\epsilon f$ adds $\epsilon$ to the leading $A/R$ and can obscure a signal of order $L$. The general requirement for this bias to disappear in the inferred rate is leakage $o(L)$ in the relative areas. In [one run](../../collection/Live-Relay/four.txt) at $L=0.008$ an imbalance of 0.001 on each closed profile changed the inferred spatial rate from 0.4983 to 0.2472.

## 2. An honest failure

Take $m=1$ and a hypothetical absolute readout error of $10^{-9}$ on each record in the simulation units. No evidence is assumed that this precision is realizable.

| Width | Noiseless inferred curvature | Range from readout errors |
|---:|---:|---:|
| 0.120 | 0.5791 | 0.5770 to 0.5812 |
| 0.060 | 0.6959 | 0.6612 to 0.7345 |
| 0.040 | 0.7392 | 0.5883 to 0.9964 |
| 0.030 | 0.7617 | 0.4238 to 3.9188 |
| 0.020 | 0.7849 | Denominator unresolved |
| 0.00625 | 0.8179 | Denominator unresolved |

The true corner value in this model is $5/6$. Among the eleven widths tested the best worst relative discrepancy was about 20.7%, at 0.06. These boxes quantify possible **estimator outputs**, not confidence intervals for the true curvature. The finite-duration bias is real and the solver has no rigorous truncation enclosure. At 0.12, a nearly precise estimate misses the target badly.

A [different design](Fast.md) pays for a second calibrated mass and a known profile. This reduces the role of the smallest record. The tradeoff with accuracy does not disappear.
