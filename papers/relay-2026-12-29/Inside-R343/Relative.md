# Counting the reference as part of the apparatus

**Daniel John Murray · Bounded Observer · R343 · A finite result for relative phase**

[Guide](README.md) · [One input and an axis](Copies.md) · [Certificate](relative.py) · [Report](relative.txt) · [Second calculation](Audit.md)

Give an observer two banks of spins. One follows the signal and the other supplies a comparison. Rotate both by the same unknown angle. Can the observer still reproduce the [122 recorded means](../Inside-R341/Sources.md)? Under a precisely specified product preparation, **4,138 spins suffice and 4,137 cannot suffice**, whatever fixed split is chosen. This counts the inputs of a binary measurement. Its implementation can be very expensive.

## 1. Model and lower bound for all splits

Write $|\psi_t\rangle=(|0\rangle+e^{it}|1\rangle)/\sqrt2$. Supply $a$ independent spins at $\theta+\phi$ and $b$ at $\theta$, with $a+b=K$ fixed. No other input depends on either angle. Read a fixed effect invariant under joint rotation. If only the resulting probabilities are invariant for all $\theta$, averaging the effect over that rotation gives an invariant one with identical probabilities. This is the standard symmetry restriction associated with lacking a reference, as discussed by [Bartlett, Rudolph and Spekkens](https://arxiv.org/abs/quant-ph/0610030). With only one bank, changing the input is itself a common rotation and the response is constant.

For the lower bound we are free to evaluate each setting at $\theta=-\phi/2$. The two banks then point at opposite offsets. After harmless column phases the joint overlap is

$$
G_{ij}=\cos^K((\phi_i-\phi_j)/4).
$$

The split has disappeared. Even granting **every** binary effect on this chosen family, the [trace bound](Copies.md) with [these weights](witness/relative-weights.csv) and [this matrix](witness/relative-dual.csv) forces at least 3.00297364 bars for $K=4,137$. A smaller input can ignore surplus spins in a larger one and retain invariance. The argument also bounds a classical mixture of fixed splits independent of the setting since the same linear bound applies to each.

## 2. A feasible invariant measurement

Take $m=2,069$ per bank and $L=122$. First work on the exact grid $\phi_i=2\pi i/L$ for $`0\le i<L`$. Decompose into orthogonal sectors of total excitation $r=0,\ldots,2m$. In a sector the common angle contributes only a global phase. Group symmetric basis states by $h$ excitations in the signal and $r-h$ in the reference. Up to a sector phase, the unnormalized column for setting $i$ has components

```math
X_r(h,i)=2^{-m}\sqrt{\binom mh\binom m{r-h}}\,
 e^{i(h-r/2)\phi_i}.
```

Out-of-range binomial coefficients are zero. The sector probabilities are already in these amplitudes. No outcomes are discarded.

Group the squared coefficients by $j=(h-\lfloor r/2\rfloor)\bmod L$ and denote their sums by $w_{r,j}$. Put $s=r\bmod2$. Then the positive square root of $X_r^\dagger X_r$ is the real matrix

```math
B_r(u,v)=\sum_{j=0}^{L-1}\sqrt{w_{r,j}/L}\,
 \cos\!\left(\frac{2\pi}{L}(j-s/2)(u-v)\right).
```

Indeed the normalized Fourier columns at frequencies $j-s/2$ are orthonormal, because all frequency differences are integers. In that basis the Gram eigenvalues are $Lw_{r,j}$ with the corresponding choice of Fourier sign. Interchanging $h$ with $r-h$ pairs opposite frequencies with equal weights. Thus the imaginary parts cancel even at odd $r$. Taking the positive roots gives the displayed expression.

The columns of $X_r$ and $B_r$ have the same Gram matrix. Map the former isometrically onto the span of the latter for each sector independently. Pull back [the even effect](witness/even.csv) or [the odd effect](witness/odd.csv) according to $s$ and extend by zero. Such an effect commutes with the common rotation since each sector transforms by a scalar. For $|r-m|>310$ use zero, meaning the outcome is always no. The answer is

```math
p_i=\sum_{|r-m|\le310} (B_r E_{r\bmod2} B_r)_{ii}.
```

This uses one measurement, fixed before the setting is chosen. The grid indices label the calibration columns in its design. No setting index enters the reader. Complementing both banks pairs $r$ and $2m-r$ with identical real roots, reducing the work by almost half.

## 3. Arithmetic and robustness

[The checker](relative.py) uses the [positive pivot test](Copies.md) on both effects and their complements. It constructs sector weights from integers. For $H=10^{25}$, integer square roots round down with error below $1/H$. The Machin identity for $\pi$ with alternating series remainders, then interval cosines, certify absolute error at most $1/H$ for each cosine. The exact and rounded factors have magnitude at most one. Thus each entry of a root errs by at most $2L/H$ and each column by at most $\delta=2L^2/H$. The ideal column has norm at most one. Bounding each contraction gives total error at most

$$
(2m+1)\delta(2+\delta)+\Pr(|r-m|>310)<10^{-15}.
$$

The tail is charged conservatively even though the proposed measurement gives zero there. The printed angles differ slightly from the ideal grid. Fix the physical effect constructed above. At common rotation zero a change $\Delta$ of the signal angle moves each input spin by at most $|\Delta|$ in vector norm. Telescoping tensor products and comparing quadratic forms costs at most $2m|\Delta|$ in probability. The total including rounding is less than $10^{-9}$ per row.

At the **printed** angles, the maximum discrepancy is at most **2.99941778** bars after adding these errors. With the exclusion above, the threshold is exact for the specified tolerance of three. The same minimum follows for tolerances in $[2.99941778,3.00297364)$. The certificates establish one feasible split. They leave uniqueness of the split open.

## 4. Which assumption carries the result?

If $k$ signal and $l$ reference spins must return exactly in their specified pure states for the whole continuous family, the [return argument](Copies.md) divides out their overlaps on a dense set and extends by continuity. The remaining Gram matrix is the one for $a-k,b-l$. An answer on the remainder invariant for every common rotation can again be averaged. At least 4,138 spins beyond the returned ones are necessary, and leaving surplus spins alone suffices with the balanced construction.

Now change the source. A pair prepared in $(|01\rangle+e^{i\phi}|10\rangle)/\sqrt2$ already carries a relative phase in one fixed excitation sector. Any logical measurement within that sector is invariant. Taking 1,035 such pairs, or **2,070 physical spins**, implements the one-axis solution by a logical basis change. Preparing these correlated pairs is an extra capability. The nearly fourfold ratio between the two product counts is specific to the preparation and target. It is no universal constant of observation.

With more general correlations, just [120 spins suffice](Depth.md) and that count is optimal in the specified one-pass model. The result tests which preparations could deliver the curve under a given rule. The [three-setting proposal](Three.md) describes a smaller discrimination experiment. A theory of nature would have to explain how the preparations, couplings and measurements become available together.
