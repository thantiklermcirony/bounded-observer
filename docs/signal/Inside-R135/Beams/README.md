[All studies](../../README.md) · [Original source](../../../../papers/signal-2026-12-25/Inside-R135/Beams/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#signal)

# A finite exchange and the Compton shift

**R135 · An alternative test using two directed transfers**

[Lean](../../../../papers/signal-2026-12-25/Inside-R135/Beams/Beams.lean) · [Reports](../../../../papers/signal-2026-12-25/Inside-R135/Beams/Beams-log.txt) · [Checks](../../../../papers/signal-2026-12-25/Inside-R135/Beams/check.py) · [Output](../../../../papers/signal-2026-12-25/Inside-R135/Beams/check.txt) · [Weaker energy comparison](../Frame/README.md)

Suppose a target starts at rest. A right-moving pulse gives up energy $x>0$ and a left-moving pulse receives $`0<y<x`$. The target gains $K=x-y$ and directed imbalance $P=x+y$. A single reflected photon is one possible realization if the target remains free and its internal state stays fixed. Identifying $P$ with momentum times light speed uses the photon momentum rule. The ledger requires all other participants to be unchanged or separately counted.

## Only two transfer sizes at a time

For each nonzero setting $i$ take ratios $d_i,l_i$ mapping right and left energy increments from the reference lab to a lab at rest with the outgoing target. The following are the physical hypotheses.

* **Single comparison.** In the outgoing rest frame the two magnitudes are interchanged, $d_i x_i=y_i$ and $l_i y_i=x_i$. This is a strong form of reciprocity. It gives $d_i l_i=1$. Reversibility alone only says the inverse process exists.
* **Bridge comparison.** To compare $i$ and $j$, reverse one transfer and perform the other, or realize their difference directly. Require compatible additivity across the two settings. The right-directed net transfer in the final frame $j$ agrees with the corresponding left-directed net amount in the initial frame $i$,

$$
d_j(x_j-x_i)=l_i(y_j-y_i).
$$

These are signed differences. The comparison loses meaning if the reservoir has changed or a different response slope was used for the bridge. It does not assume that a single photon can always make the direct transition.

A way to test a gain without assuming the response of every frequency is to compare stacks. If $m$ copies of one input have the same effect on an additive meter as $n$ copies of another, and this exchange remains equal in the other frame, both transfer ratios are equal. With finite rational readings, clear their denominators. For an ordered meter, two strict comparisons bracket a ratio. Sufficient stock, meter linearity, transport and agreement across the relevant frequencies are operational premises. A stock of finite packets for one comparison supplies no universal continuum of calibrations.

## What follows

Put $\sigma_i=1/y_i-1/x_i$. A direct identity is

$$
x_i y_j(\sigma_j-\sigma_i)=d_j(x_j-x_i)-l_i(y_j-y_i).
$$

Each successful bridge is equivalent to equal reciprocal shifts. On a connected graph all shifts agree. A tree on $n$ settings suffices. Fewer edges leave independent scales on separate components because each can realize $y=x/(1+\sigma x)$ with its own positive $\sigma$. The verified statement **Beams.allFrames** propagates across finite paths and predicts every untested comparison.

Set $M=2/\sigma$, $T=(l+d)/2$ and $X=(l-d)/2$. The same relations give

$$
T^2-X^2=1,\qquad P=MX,\qquad K=M(T-1),\qquad (K+M)^2-P^2=M^2 .
$$

For photons with energy $hc/\lambda$ this is exactly the backscatter shift $\lambda_{\rm out}-\lambda_{\rm in}=2hc/M$. With $M=mc^2$ it is the 180-degree case of [Compton's 1923 equation](https://doi.org/10.1103/PhysRev.21.483). The derivation does not compute a cross section, deduce quantization or handle bound targets or oblique scattering. A successful shift measurement alone cannot select this explanation over standard kinematics.

## Finite errors

For settings $(x,y),(u,v)$ with reported gains $l$ of the first and $d$ of the second, write $e=du-v$, $f=ly-x$ and $g=d(u-x)-l(v-y)$. **Beams.audit** gives

$$
xy(u-v)-uv(x-y)=uyg-y(u-x)e+u(v-y)f .
$$

Therefore the absolute shift difference is at most

```math
\frac{|g|+|u-x|\,|e|/u+|v-y|\,|f|/y}{xv}.
```

For true readings in boxes take upper limits on the numerator and strictly positive lower limits on the denominators. Add these edge bounds along a path. A shortest weighted path can be better than a long chain. The replay exhibits a path of 24 normalized residuals of 0.001 hiding an endpoint discrepancy of 0.024. It also exhibits two disconnected scales and a size-dependent gain that counterfeits agreement on one comparison. The energy-only route recovers the same relation using one calibrated motion and its mirror. Neither argument follows from limited memory by itself.
