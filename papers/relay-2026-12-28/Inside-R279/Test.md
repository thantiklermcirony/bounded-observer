# How much can a hit rate certify?

[Overview](README.md) · [Derivation](Range.md) · [Example calculation](certify.py) · [Output](certify.txt)

Assume one shared reference state $\rho$ with **one basis vector per allowed charge split**, fixed total $L$, no usable correlated side register and the separate laboratories of [the sign test](Range.md). Allow arbitrary unknown phases of the reference. A source supplies calibrated equiprobable signs independently. An answer is required on every run. A low score can be caused by a poor reader. A high enough score constrains the state even when the reader is inefficient.

## A test using only the longest gaps

After the reference has been prepared, draw $g=L-r$ with probability $w_g=2\lambda_r/S_n$ for $0\le r\le m$. All quantities are defined in [Range](Range.md). Keep the sign secret until the laboratory answers are recorded. The expected success probability $P$ satisfies

$$
 2P-1 \le \sum_g w_g V_g \le 1/S_n.
$$

Define $F$ as the maximum overlap of $\rho$ with the predicted pure reference $A/\sqrt{S_n}$ up to a diagonal unitary on one laboratory. This is squared fidelity. Then

$$
 1-F\ \le\ C_n\big[1-S_n(2P-1)\big],\qquad C_n=\max(2/b_m,S_n).
$$

At the optimal score even a mixed reference must be pure up to the indicated phases. This conclusion would fail if a reader could know which phase correction to use from a correlated hidden flag that is left out of $\rho$. A flagged mixture can have a diagonal reduced state while the reader undoes every random phase.

## Proof

Choose Gram vectors $v_i$ with $\rho_{ij}=\langle v_j,v_i\rangle$ and put $u_i=v_i/A_i$. With $M$ and $A$ from the previous proof,

```math
 D=1-2\sum_{r=0}^{m}\lambda_r V_{L-r}
 =\sum_{i<j}M_{ij}A_i A_j\min_{|z|=1}\|u_i-z u_j\|^2.
```

Expand the squares. Diagonal terms sum to one by $MA=A$. The minimizing phases replace inner products by their absolute values, exactly the visibility terms. Thus $0\le D\le1-S_n(2P-1)$.

Here are explicit lower bounds on the coefficients. Invert the triangular system by the coefficients of $\sqrt{1-z}$,

$$
 \lambda_i=d_i-\sum_{j=1}^{m-i}\frac{b_j}{2j-1}d_{i+j}\ge d_i b_{m-i}.
$$

Indeed $b_j/(2j-1)=b_{j-1}-b_j$, so the bound telescopes. At zero, $d_j\le 1/2$ for $j>0$ gives $\lambda_0\ge 1/2$. At every interior index with $h=\min(i,L-i)$ the weight to the more distant endpoint is $\lambda_h A_i\ge b_m A_i^2$. At a central tie pick either endpoint. In that case $\lambda_m=b_m/2$ and $b_m\le1/2$.

Align the endpoint phases to minimize their distance $d$. Align every other vector to its selected endpoint, with residual vector $e_i$ and endpoint residuals zero. These simultaneous phase choices work since the selected edges form a tree. Let $`R=\sum_i A_i^2\|e_i\|^2`$. Then $D\ge d^2/2+b_m R$.

The weighted sum of squared distances of the aligned $u_i$ to their weighted mean, with weights $A_i^2$, equals one minus the achieved overlap. The mean minimizes this sum, so the endpoint midpoint also gives an upper bound. Each squared distance to that midpoint is at most $`2\|e_i\|^2+d^2/2`$. It follows that $1-F\le2R+S_n d^2/2\le C_n D$. This is an existence guarantee on a correcting phase convention. It need not identify that convention from the counts.

## A finite check, entirely synthetic

For eight levels choose gaps 7, 6, 5, 4 with weights approximately 0.459318, 0.183727, 0.146982, 0.209974. Use the exact prescription in a trial. The ideal optimum is 66.7979003%. Set the sample size and error probability $\alpha$ in advance. Under independent identical trials, replace $2P-1$ in the overlap bound by

$$
 v_{\rm lo}=2\left(\hat P-\sqrt{\frac{\log(1/\alpha)}{2N}}\right)-1.
$$

For completeness, the centered log moment-generating function of a Bernoulli variable has zero value and slope at zero and second derivative at most $1/4$ (a tilted Bernoulli variance). Thus it is bounded by $t^2/8$. Multiply the bounds under independence and apply the exponential Markov bound with $t=4(\hat P-P)$ at a fixed positive deviation to obtain the one-sided tail $`\exp(-2N\,\mathrm{deviation}^2)`$.

| Hypothetical hits in one million runs | Lower bound on squared fidelity at 95% confidence |
|---:|---:|
| 500,000 | 0 |
| 660,000 | 0.64937 |
| 668,000 | 0.95417 |
| 670,000 | Reject the joint assumptions at this level |

The last case has $v_{\rm lo}>1/S_n$. Check source leaks, gap timing, extra charge sectors, calibration and independence before interpreting any discrepancy. Keep failed detections in the denominator under a fixed rule, for example a fresh fair guess. A useful control fully dephases the reference in its charge basis. It should give 50% success with a fair sign source. Another uses fresh, known phases and the predicted profile to check the apparatus.

These are hypothetical counts with a fixed analysis. Repeatedly looking for a favorable stopping time, trying several state models on the same counts, uncontrolled phase drift and correlated preparations require a different analysis. This test evaluates one proposed quantum realization of bounded observation. It cannot establish the full framework.
