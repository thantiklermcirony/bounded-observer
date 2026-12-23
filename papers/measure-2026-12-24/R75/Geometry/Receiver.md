# Can the receiver still identify the field?

[Local metric](README.md) · [R74 receiver](../../R74/Experiment/Arrival.md) · [Comparison meter](../../R74/Meter/README.md) · [Calculation](receiver.py) · [Transcript](receiver_results.txt)

**Yes, conditional on completing the cut.** On the 64-edge ring the two opposite metric patterns move the comparison reading by two or three bins in opposite directions. Both angular readings stay fixed. The unchanged decoder correctly reports all four field labels. This replay tests the data at the tip. It does not estimate the probability of reaching it.

## 1. Construct the scale directly on the ring

Let the oriented edge $e_i$ run from $i$ to $i+1$ with indices $-32,\ldots,31$ modulo 64. Use the [R74 cut](../../R74/Experiment/arrival.py) with $m=18$. Write $d_i$ for the clamped data height, extended by parity outside $[-18,18]$, and $z_i=d_{i+1}-d_i$. There are 32 positive entries of the pattern

```math
n_i=\begin{cases}
s & -17\le i\le16,\quad i\notin\{-1,0\},\\
-s & \text{otherwise},
\end{cases}
\qquad s=\pm1.
```

With $\nu=10^{-8}$, set $p_i=n_i+z_i/2$. The change of diagonal price is $\nu(p_i^2-5/4)=\nu n_i z_i$. The change of the **signed** edge difference is therefore $\nu n_i$. Its sum vanishes exactly. A fixed vertex potential $A_{i+1}-A_i=\nu n_i$ works on every cut.

The program initializes that potential once. It then rebuilds each new top scale from its left parent using the actual modified price, independently checking the right route and the other live edges. Each order contains 324 raises with 153 active data moves. Opposite choices of which available valley to raise first place the write at ranks 316 and 180. The read is at rank 324 in both. Despite the different intermediate values of $\nu\sum_i n_i z_i$, the final labels and vertex values agree. The sampled diagonal potentials range from $-4\nu$ to $4\nu$. This is a statement about the sampled cuts, with no transfer-time interpretation.

At the tip the five heights from site $-2$ through site $2$ are $16,17,18,17,16$. Neither read side is a local extremum. The corresponding off-diagonal scale terms annihilate this configuration by the [geometry rule](README.md). The receiver compares the scales on sites $1$ and $-1$. If $G$ denotes the R74 value, the actual contrast is
$$
G_s=G+A_1-A_{-1}=G+\nu(n_{-1}+n_0)=G-2s\nu .
$$
The receiver uses $2\tanh(G_s/2)$ directly. Neither the sign nor the shift is sent to its decoder.

## 2. What moved in the experiment?

For $v=6,\alpha=1$, the table compares the nearest signed scale bins of the 65,536-level meter. The field wave, material clock and carrier labels were evolved during each replay.

| $q$ | R74 | $s=+1$ | $s=-1$ | Inferred ratio for $s=+1$ | Inferred ratio for $s=-1$ |
|---:|---:|---:|---:|---:|---:|
| 1 | 11367 | 11364 | 11370 | 0.701343 | 0.700973 |
| 0 | 10406 | 10403 | 10408 | 0.545918 | 0.545656 |
| −1 | 9582 | 9579 | 9584 | 0.446549 | 0.446316 |
| −2 | 8868 | 8865 | 8870 | 0.377391 | 0.377178 |

The program also checks all four combinations of $v=5.94,6.06$ and $\alpha=0.7,1.3$, with both orders and both signs. This gives 80 modified and 40 control traversals. Both calibration endpoints passed and interchanging the comparison ports caused rejection. The directly computed changes in contrast matched the predicted shifts to within $10^{-13}$.

For a wider check, take every first word within $10^{-5}$ radians of the first turn. The dependence of later contrast on the first charge $f$ is exactly $Kf+Hf^2$ plus the simulated wave difference and the new shift, by the [record equation](../../R73/Record/README.md). Cover the full scale tolerance plus both calibration extremes and every late bin within $10^{-5}$ radians. For each possible first word the reported ratio decreases with the positive scale bin and increases with the late bin. The two extreme corners suffice. The script covers 140,429,805 bin triples across the 40 distinct shifted launch cases, including a small outward enlargement. This floating-point check concerns those launch cases.

## 3. Keep the original calibration allowance

There is a small accounting issue. The physical change $2\nu$ and the R74 deterministic calibration allowance $2.4\cdot10^{-8}$ can occur together. Keep both. The scale meter's own tolerance is $4.75\cdot10^{-7}$. The shifted contrast is below $0.00016$ in magnitude since $0\le f\le1/4$ and the wave difference is bounded by $2.5\cdot10^{-8}$. Thus $|2\tanh(G_s/2)-G_s|\le |G_s|^3/12<10^{-9}$. The total error relative to $G$ is at most $5.20\cdot10^{-7}$.

For a uniform guarantee define the first good angular event more tightly, at $9\cdot10^{-6}$ radians. This changes only the error analysis. Keep the same meter, decoder and late tolerance of $10^{-5}$. With $K>0.000603$ the reconstructed first-turn error is bounded by
$$
9\cdot10^{-6}+\frac{0.032(5.20\cdot10^{-7}+2.5\cdot10^{-8})}{K}<3.8\cdot10^{-5}.
$$
The [R73 ratio enclosures](../../R73/Record/Enclosure.md) therefore apply throughout their launch intervals. Under the [R74 meter assumptions](../../R74/Meter/README.md), put $T(a)=256/[8192\sin(\pi a/0.008)]^8$. The conditional failure bound becomes
$$
\left[T(9\cdot10^{-6})+T(10^{-5})+\sqrt{3.068\cdot10^{-19}}\right]^2<1.70\cdot10^{-18}.
$$
The script checks the arithmetic with rational upper bounds. This uses the original branch weights, calibrated comparison, orthogonal word sectors and ideal coherent operations on the completed cut. A transfer process selecting particular words preferentially would need a new estimate.

Run **python -B receiver.py** with NumPy. The replay contains its own scheduler, wave recurrence, scale integration, bin responses and decoder. It checks 80 complete distributions, sharing the unchanged angular distributions between signs. The printed triple mass is the probability of the particular nearest-bin branch under the meter model. Many other branches report the same correct label. The numerical tails in the transcript and the uniform bound above have different scopes.
