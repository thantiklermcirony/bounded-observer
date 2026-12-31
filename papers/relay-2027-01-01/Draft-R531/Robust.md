# How the extra comparisons tolerate reader errors

**R531 · Quantitative companion to [the schedule theorem](Repair.md)**  
[Finite checks](robust.py) · [Better bounds for the star alone](Faster.md)

The exact proof uses operators with exactly vanishing kernels. Does it break discontinuously if there is a small test loss? Here is a constructive bound independent of the dimensions of the three readers. It uses a verifier of **exactly** the prescribed dimension with **exact** calibration capability, even though the state under test may be arbitrary. The constants are too large for a practical sixteen-bit trial. A mathematical continuity result and an experimental tolerance are different goals.

## Statement

Take $n\ge2$ and a fixed set $T$ of $t=n-2$ extra comparisons on readers A and B. Assume the contract of [Repair.md](Repair.md). Let $p$ be loss conditional on the anchor, $q_i$ loss on pair check $i$, and $l_j$ active loss if role $j$ is used on every active trial. For uniform role selection these are ordinary conditional losses. For a split depending on the active outcome one may upper bound each $l_j$ by total conditional active loss divided by the smallest role probability. Define

```math
\begin{aligned}
\alpha&=2\max_j(\sqrt p+\sqrt{l_j}),&
\rho&=\sqrt2\sum_{i\in T}(\sqrt p+\sqrt{q_i}),\\
\delta&=\sqrt{nt}\,(\alpha/2+\sqrt t\,\rho),&
R&=\alpha+2(\rho+\delta),\\
K&=\sqrt{1+(n-1)^2}\,(\delta+\sqrt{41/2}\,R).
\end{aligned}
```

There exist local readouts of complete words. The probability of failing the joint projection onto matching words and the corresponding calibrated verifier ray is at most

```math
\boxed{\min\{1,[K+\sqrt2\,n(\alpha+2K)]^2\}.}
```

All errors below are vector norms on a purification, summed in quadrature across explicitly indexed orthogonal registers. All local readouts are alternatives to playing the comparison, with the same restrictions as in [Extraction.md](Extraction.md).

## 1. Read the checked signs at A

Use the local dilation, anchor product $S$, active product $M_{ji}$ and local unitary $R_{ji}=M_{ji}S$ of the exact proof. The active isometry embeds the verifier in its $2n$ outcome coordinates with reader vectors $\eta_{i,y}$, including any spectator. Put

```math
h_{ji}^2=\sum_y\|(R_{ji}-y)\eta_{i,y}\|^2 .
```

The array norm of $(M_{ji}-y)\eta_{i,y}$ over $i,y$ is $2\sqrt{l_j}$. That of $(S-I)\eta_{i,y}$ is $2\sqrt p$ by isometry. Thus $`\|h_j\|_2\le\alpha`$. Similarly, multiplying the extra pair product by $S$ and using the triangle inequality gives

```math
\|(R_{Ai}-R_{Bi}^\dagger)\Psi\|
=\|(R_{Ai}R_{Bi}-I)\Psi\|\le 2(\sqrt p+\sqrt{q_i}).
```

For a unitary $V$ the operation $U(V)a=\sum_{b=\pm1}|b\rangle(I+bV)a/2$ is isometric. Its difference from $U(V')$ on $a$ has norm $`\|(V-V')a\|/\sqrt2`$. Apply $U(R_{Ai})$ in order at A for all checked indices. Any prefix can be replaced on $\Psi$ by the reversed prefix of $U(R_{Bi}^\dagger)$ at B, identifying the appended registers by index, at cost at most $\rho$. Transfer the earliest operation first and commute its remote copy past the remaining A operations, repeating on the original vector. This also works after a verifier row restriction because the latter is a contraction.

At index $i$ the verifier amplitude with sign $y$ and extracted sign $-y$ has norm, summed in quadrature over $y$, at most $h_{Ai}/2+\rho$. Indeed replace the preceding prefix by its B copy, which commutes through the current A operation. Later steps preserve that norm. Thus the norm across all excluded coordinates in the sectors of recorded signs $s$ is at most $`\alpha/2+\sqrt t\,\rho`$.

## 2. Project to the two remaining indices

In each sector $s$ project the verifier onto the section $H_s$ of [Repair.md](Repair.md), excluding the wrong checked rows. To bound the cost, for each excluded row choose an honest normalized vector flipping only that checked bit from $s$, choosing its phase for amplitude $1/\sqrt n$ there. Subtract that vector tensored with $\sqrt n$ times the unwanted row vector. It leaves the other excluded rows unchanged. The triangle and Cauchy inequalities give distance at most $\sqrt{nt}$ times the excluded norm. Orthogonal projection costs no more, so the total change is at most $\delta$. Keep this projected state unnormalized.

For each role, the active residual on the remaining rows has norm at most $R$. Projection changes it by at most $2\delta$ because the row-wise residual operator has norm at most two. Before projection, for roles B and C the A readout commutes with it. For role A transfer the full checked prefix to B first at residual cost at most $2\rho$.

## 3. Read the last two signs at A

Call these indices $a,b$. Rephase the four rows in each $s$ sector as in [Repair.md](Repair.md), only for analysis. Call the common sum of either pair $v$ and the two differences $w_a,w_b$. These vectors include all sectors in direct sum. The ratio operators act on the dilated local reader spaces, leaving the appended registers alone. For either index $i$ we have $`\|R_{ji}v-w_i\|\le\sqrt2 R`$ by adding the two row residuals.

Read $a$ then $b$ at A using the same local isometries. The wrong-sign row norm for $a$ is at most $R/2$. For $b$ compare the preceding operation $U(R_{Aa})$ with $U(R_{Ba})$. The difference on $v$ is at most $2R$. For $w_b$ substitute $R_{Cb}v$ in both maps. This costs at most $2\sqrt2 R$ in addition, since the C operator commutes with both. The two rows at $b$ are $(v\pm w_b)/2$. By parallelogram identity the combined difference on them is bounded by

$$
\sqrt{\big[(2R)^2+(2R+2\sqrt2 R)^2\big]/2}\le4R .
$$

The B copy commutes with the $b$ operation at A. Hence the wrong-sign norm there is at most $4R+R/2$. The checked rows remain correct on the projected state. Combining the last two costs in quadrature and returning to the original unprojected preparation gives total wrong-row norm at most $`\delta+\sqrt{41/2}\,R`$ for the full word read by A. None of these isometries needs to know the rephasing.

## 4. Bring the other two readers into agreement

For each A word $x$ project the verifier onto its calibrated ray. By [the universal spectral estimate](Character.md) the wrong-sign operator dominates the complementary projection divided by $1+(n-1)^2$. The aggregate distance to this controlled projection is therefore at most $K$. Write the projected vector as $\sum_x |x\rangle_A|\psi_x\rangle r_x$, including all residual systems in $r_x$.

For either untouched reader $j=B,C$, the original active residual commutes with A's full readout and grows by at most $2K$ upon projection. Each correct row on the calibrated ray has amplitude of modulus $1/\sqrt n$. Thus

```math
\sum_{i,x}\|(R_{ji}-x_i)r_x\|^2\le n(\alpha+2K)^2 .
```

For a single bit, the norm difference between $U(R_{ji})$ and simply appending $x_i$ is the corresponding residual divided by $\sqrt2$. Telescope against ideal appends, replacing the earliest actual operation first. Cauchy gives total distance at most $n(\alpha+2K)/\sqrt2$ per reader. The ideal appends are used only to compare vectors. The actual local measurements have no access to A's output. The ideal vector lies in the desired subspace. Add both distances and $K$ and square to obtain the claim.

The construction also gives an alternative proof of perfect recoverability at zero loss. It does not recover the full operator structure of the exact argument. Small errors in the verifier calibration itself or uncounted dimensions are outside the theorem.
