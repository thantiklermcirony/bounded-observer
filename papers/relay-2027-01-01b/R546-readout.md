# Can we challenge a joint test without building all its branches?

**Daniel John Murray · Bounded Observer · R546 · Proposed readout · 1 January 2027**

[Founding comparison](Draft-R546/Relative.md) · [Six arrangements](Where-we-stand-R546.md) · [Arithmetic](R546-six.py) · [Results](R546-six.txt)

Yes, provided a single closed loop already has a calibrated readout. Even a large joint test can be estimated by drawing just **two indexed entries per trial**. This does not contradict the failure of individual pair contrasts. Their signed cross terms are being sampled together as one statistic. Sampling cannot make a sign assumption true.

## What the reader must supply

Freeze a finite, nonzero, zero-sum coefficient list $c$ and an order $k$. Let $L=\sum |c_i|$. Assume a common known scale $B\ge1$ and access to an independent complex reading $Z_g$ for each loop $g$ required by this test, with
$$
 |Z_g|\le1,\qquad {\mathbb E}Z_g=W(g)/B.
$$
This may require a phase reference and access to both quadratures. For example, if bounded real outputs in $[-1,1]$ have means $`\mathrm{Re}\,W(g)/b`$ and $`\mathrm{Im}\,W(g)/b`$ on two settings, choose a fair setting, report its real output or $i$ times its output respectively, and use $B=2b$ for $b\ge1/2$. The scale and calibration cannot be inferred from these equations alone. In particular a device reporting only *normalized* traces does not automatically give the unnormalized return needed here.

## A single trial

1. Draw $i,j$ independently with probabilities $|c_i|/L$ and $|c_j|/L$. Set $z_i=c_i/|c_i|$ on the support.
2. Form the loops of the prescribed exchange comparison $E_{ij}$, using its stated starting positions. Let their number be $m\le k$.
3. Take a fresh reading for each loop, even for repeated labels, and record

```math
 X=\bar z_i z_j\, B^{m-k}\prod_{a=1}^{m}Z_{g_a}.
```

The empty product is one. Conditioned on the pair, the product rule and independent readings give mean $\bar z_i z_j E_{ij}/B^k$. Averaging the labels gives
$$
 |X|\le1,\qquad \mathbb E X= Q_E(c)/(L^2 B^k).
$$
Thus a trial uses two labels even for an arbitrarily long list. One still needs a way to sample the labels and execute the chosen loops. The small normalized signal may make the required number of repetitions prohibitive.

## A predeclared rejection rule

For $N$ independent trials and a chosen false flag probability $\alpha$, set $h=\sqrt{2\log(3/\alpha)/N}$. Flag the model if the real part of the sample mean is less than $-h$ or its imaginary part has magnitude greater than $h$. Under the relative law and the stated ideal readout assumptions the real mean is nonnegative and the imaginary mean is zero. Three one-sided applications of [Hoeffding's bounded-sum inequality](https://doi.org/10.1080/01621459.1963.10500830) give false flag probability at most $\alpha$. If the mean bias in each coordinate is bounded by $\eta$, use $h+\eta$ under the same sampling assumptions. Searching for a violation and testing it on the same trials needs separate selection control.

For the six arrangements at weight $3/2$, take deterministic readings $Z=1$, $B=3/2$. The ideal mean is $-1/54$. With 100,000 trials and $\alpha=0.05$ the threshold is approximately 0.00905. The ideal chance of missing this violation is at most 0.012 by the opposite one-sided bound. This example deliberately uses an invalid return rule. It is a check of the decision procedure. If the return were already known exactly the direct algebra would be cheaper.

A flag would challenge the combined return assignment, composition convention, calibration and independence claims. Failure to flag one frozen menu does not verify a universal law. No physical data have been collected. This is a written proposal outside the formal proof.
