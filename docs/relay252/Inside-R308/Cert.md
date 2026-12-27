[Reading edition](../README.md) · [R308 overview](../R308.md) · [Original source](../../../papers/relay-2026-12-28/Inside-R308/Cert.md) · [Experiment](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R308/index.html)

# Seven lights, including the preparation error

Daniel John Murray · Bounded Observer · R308 · 27 December 2026 UTC

[Guide](README.md) · [Crowd comparison](Crowd.md) · [Calculation](../../../papers/relay-2026-12-28/Inside-R308/cert.py) · [Results](../../../papers/relay-2026-12-28/Inside-R308/cert.txt)

**On the three specified exact circuits, every choice of seven lights together with both keeper qubits has probability gap below 0.80462.** In particular the 90% cutoff at eight lights for a fixed choice and unrestricted joint measurement survives the error in generating the state. The circuit claim is for the sampled binary coordinates with each gate defined by mathematical QR, with positive diagonal of the triangular factor.

Run [crowd.py](../../../papers/relay-2026-12-28/Inside-R308/crowd.py) and [cert.py](../../../papers/relay-2026-12-28/Inside-R308/cert.py) for the two parts of the check. Running `python cert.py --full` repeats all 10,296 grid purity tests as well as the gate checks.

## 1 · Specify the gates without a QR tolerance

For each of the three seeds the check records a SHA-256 fingerprint of the 558 ordered pairs of sites and Gaussian arrays, followed by the emission order. Each pair uses two bytes and each array is in row-major order with little-endian binary64 real and imaginary coordinates. The fourteen final site indices use one byte each. This specifies which samples the result concerns if generators change.

Apply Gram–Schmidt to each sampled $4\times4$ matrix, first scaling all coordinates by $2^{96}$. The code checks exact divisibility for every binary input. When removing the projection of column $x$ along an earlier unnormalized orthogonal column $v$, replace it by

$$
 (v^\dagger v)x-v(v^\dagger x).
$$

This preserves the projected direction with a positive real scale. All operations are integer operations on the two components. Every final squared length is checked positive. The normalized columns therefore give the unique QR factor with the stated convention, independently of the numerical QR used to find the sample vector.

For each resulting column coordinate with integer part $x$ and squared column length $n$, round $Gx/\sqrt n$ to the nearest integer, $G=2^{27}$. An integer square root followed by a squared midpoint comparison suffices. The operator error of a gate is bounded by its Frobenius error,

$$
 \delta \le \sqrt{32}/(2G)<22\cdot 10^{-9}.
$$

Tensoring with untouched wires does not increase the operator error.

## 2 · Accumulate a norm error for the whole state

Start with the exact four amplitudes $1/2$ of the two Bell pairs. Hold each state part in units $1/T$, $T=2^{32}$. Each real accumulation in a gate application has absolute sum at most $8GT=2^{62}$ by the checked entry bounds. The subsequent addition of $G/2$ for nearest rounding is safe in signed 64-bit arithmetic. The Euclidean rounding error per state obeys

$$
 r\le \sqrt{2\cdot2^{16}}/(2T)<43\cdot10^{-9}.
$$

No renormalization occurs in this trajectory. If $e_j$ is its distance from the exact state at step $j$, then $e_{j+1}\le(1+\delta)e_j+\delta+r$. Site permutations introduce no error. With $n=558$,

$$
 e_n\le\frac{n(\delta+r)}{1-n\delta}<0.000037.
$$

This uses $(1+\delta)^n\le1/(1-n\delta)$ by the binomial expansion. The replay compares the resulting integer vector directly with the $2^{-24}$ grid vector of Crowd before normalization. On all three seeds their distance is below 0.000020. The squared difference calculation uses at most $2^{17}$ parts each below $2^{20}$ in integer magnitude. Therefore normalizing the Crowd grid changes the total distance to the exact unit vector to at most $2(0.000037+0.000020)=0.000114$, by the reverse triangle inequality.

## 3 · Transfer to every fixed seven-light test

Crowd computes a purity upper bound on the grid by integer-valued ordinary binary64 dot products. The absolute sums of real products for each component of a Gram entry are at most the squared grid norm by Cauchy–Schwarz. That norm is below $2^{49}$. After rounding the Gram components upwards in magnitude, the final accumulation is below $2^{53}$ as detailed in [Crowd](Crowd.md). This step assumes ordinary binary64 arithmetic on these exact integers, without reduced-precision matrix multiplication. No assumption about the accuracy of the library QR factorization is needed.

For every tested cut $512P<5.115$ on the normalized grid. If the distance $\Delta$ is at least $1/2$, the purity bound of Crowd gives $\Delta\le1-1/(512P)$. Otherwise the desired bound already holds there. The change in any probability under replacement of a pure state by another is at most their trace distance, itself at most the vector distance. Thus every cut and every binary effect on it obey

$$
 \Delta_{\rm exact}<1-\frac1{5.115}+0.000114<0.80462.
$$

This controls the fixed circuits only. It gives no probability over new random circuits and no certificate for the other numerical table columns.
