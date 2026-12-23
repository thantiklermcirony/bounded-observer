# Let the resting registers move too

**R55 · A second, more restrictive test of the same measurement**  
[Main construction](Recorder.md) · [Arithmetic](mobile.py) · [Results](mobile.txt) · [Packet lemma](Arrival/README.md)

An ideal station can keep acting even if its physical register has wandered away. That loophole matters here. A tiny register tail multiplied by a very large energy term can be appreciable. We make **all** stationary qubits massive packets, give the signal and central controls spatial activation masks and bound the answer again. The reference geometry and prescribed material patches remain in place.

At $M=10^{13}$ and $\sqrt{\mathcal A}=10^{30}$ the error in joint state norm is less than $2.03\times10^{-7}$, and the stored success exceeds **0.9995249** for either sign. This is a tighter estimate than the first comparison, primarily because we now bound the overlap of the two forces frequency by frequency. It implies no performance advantage of moving registers over fixed ones.

## 1. The additional dynamics

Use the [recorder Hamiltonian](Recorder.md), including the same symmetric ordering, scalar initial state and momentum band. Give each formerly stationary register the same orbital Hilbert space, free relativistic energy, load operators and mass as a mover, with initial packet centered on its assigned point and mean momentum zero. The original energy cap $E=10^5M$ covers two mass units for **every** slot. Stationary below means zero nominal velocity. It imposes no pinning potential on the quantum orbital.

At a transfer, multiply the SWAP projector by a mask for each participant as in the [finite-duration exchange](Arrival/README.md). At a central two-qubit gate multiply its projector by the product of two **wide** position masks. During a signal replace each site's sign by $Z_j\Xi_j$, with $\Xi_j$ the corresponding wide mask. Each mask is compressed separately onto its orbital band. A wide mask is one through radius $0.00035$ and zero outside $0.000625$, using the same smooth taper as before. Thus presence near the assigned site activates a fixed spatial profile. A mask does not translate the entire host profile to the particle coordinate. This is a specified finite-region transducer.

The spin-only reference continues to factor into free orbitals and the reference register-field evolution. In particular the orthogonal labels used to estimate the load drive are unchanged. For stationary packet centers the cube half-width $8/40000$ fits the wide plateau. The packet proof applies with the denominator in its last bracket eight times larger, with the other factors unchanged. Hence uniformly on that trajectory

```math
 \|(I-\Xi_j)\psi_j\|\le \epsilon=8\times10^{-17}/8^{64}<1.3\times10^{-74}.
```

Compression cannot increase this error. Two masks give at most $2\epsilon$ by contraction. For the narrower moving exchanges use the original two-packet error $2\cdot8\times10^{-17}$ and the same crossing centers and widths. Summed over the transfer and central angles, direct gate error is below $2\times10^{-11}$.

## 2. Keep the entire signal generator in the comparison

For either original patch $P_j=SW_j$ or signed patch $P_j=-r^2\Delta(SW_j)$ use the uniform bounds

```math
 |P_j|<P=1.4\times10^7,\quad
 |\nabla P_j|<G=2\times10^{20},\quad
 |\Delta P_j|<D=5\times10^{25}.
```

The first follows from the [partition estimate](Local/README.md). In $u=x/r$ coordinates the sum of absolute polynomial coefficients of $S$ is below $3503\cdot4^6$. Its order-$`d`$ derivative is bounded by $`1.5\times10^7\,12^d`$. For a one-axis taper the first derivative is below 400, and for orders two through four the coefficient bound is $1472\cdot9^d\le400^d$. Each derivative of the partition also brings a grid factor eight. Hence any order-$`d`$ partial derivative of $SW_j$ in $u$ coordinates for $d\le4$ is at most $U(d)=1.5\times10^7(12+3200)^d$ by the product rule. The signed gradient and Laplacian are bounded by $3\sqrt3\cdot 50U(3)$ and $9\cdot50^2 U(4)$. The joins have sufficient regularity. These intentionally loose bounds suffice.

Let $B=23.5$, $`A_*=1/200000`$, $N=4913$, and $W=59/4000$. On a reference vector the sums of the additional costs of all the signal mask differences are bounded as follows.

| Term | Upper bound in vector norm |
|---|---|
| Direct energy | $`\sqrt{\mathcal A}(B+A_*)NP\epsilon/16`$ |
| Scalar drive | $`2(1+2\cdot7000)(B+A_*)NDW\epsilon/8`$ |
| Quadratic contact | $`2\epsilon N^2(B^2+A_*^2)(P^2+5G^2)/16`$ |

For the first use $\int|f|=1/8$. For the second use the single-patch path bound with $(\langle|\nabla P_j|^2\rangle\langle|\Delta P_j|^2\rangle)^{1/4}\le D$. Sum over the two reference sign branches. For the last use $\int f^2\le1$, $a^2/K^2\le5$ and the error of a product of two contractions including the repeated-index term. The sign operators act on the spins separately from their masks. The sum is below $10^{-20}$. The direct comparison explicitly retains the factor $\sqrt{\mathcal A}$. The narrow-port estimate by itself would give no useful guarantee for that term.

## 3. The load and field share only part of their spectrum

The mixed load-signal contact now involves noncommuting factors. For each slot contributing to $e$, split the signed profile into its own term and all other sites. All other sites commute with this slot's load. Their masks and signs can be jointly diagonalized, and the pointwise absolute-sum bound is unchanged. For the own-site term pull its one mask outside the spatial integral on the appropriate side, using the bound on the convolution with the remaining scalar profile. Each piece costs at most the previous bound. Summing both orderings and the slots therefore costs at most twice the [original mixed estimate](Recorder.md). The other contact and gate force bounds still hold by contraction.

For the load drive, separate the vacuum creation term and the coherent shift. Put $r_E=E/\sqrt{\mathcal A}$. The vacuum term costs at most $5\cdot142\cdot0.55 r_E$, using $\tau_f<0.55$. The reference displacement vanishes before $z=1$. From then onward $|g_k|\le1$, $K/(2h)=3/(v+2)<0.7$, and remaining time is below $0.42$ by $v(1)>2.3$ and $v_f<13$. Thus each annihilation coefficient is bounded by $2.2r_E |C_k|/\sqrt k$. Only the weighted sum of the excited amplitudes is needed. For either coherent branch at any time,

```math
 \sum_{k>0}\frac{|\gamma_k|}{\sqrt k}
 \le \frac{W}{8}\left(B\sum k |S_k|+A_*\sum k |T_k|\right)
 <106158.
```

Use the complex plane wave coefficients over all signed vectors. This estimate uses the absolute pulse integral on partial intervals. To verify the sums, integrate the radial polynomials as in the [wave note](Wave/README.md). The third derivative moments $\langle|\nabla\Delta S|^2\rangle,\langle|\nabla\Delta T|^2\rangle$ are below $8.18\times10^{17}$ and $3.23\times10^{21}$. For $S$ count shells $j=\max_i|n_i|\le5$ directly with $k<55j$ and $|S_k|\le1$. Their upper sum is 298650. On the rest apply Cauchy–Schwarz to $k^3 |S_k|$ and $k^{-2}$ with $\sum_{j>5} k^{-4}\le26/(5\cdot31^4)$ including multiplicity. This gives $\sum k|S_k|<2450000$. For $T$ use all shells and $52/31^4$ to get $\sum k|T_k|<427000000$.

Since $|C_k|\le1$, the creation and annihilation shifts together cost at most $2\cdot2.2\cdot0.42\cdot106158 r_E$. Orthogonal reference labels allow the same estimate on their superposition. The resulting load drive is below $197000 r_E$. The [replay](mobile.txt) combines this with the doubled mixed cost, the new mask terms and the unaltered bounds from the first design. The final norm error is below $2.03\times10^{-7}$. Since $\sqrt{0.000475}<0.021795$, the probability of a wrong answer is less than $(0.021795+2.03\times10^{-7})^2$.

The [fixed-label pressure check](Local/README.md) allows larger signal strengths than used here. For the new gates the [code](mobile.py) bounds even the sum of all projectors concentrated at a single port with width $10^{-5}$. It uses $|q|,|q'|,|q''|$ before rescaling bounded by $140,840,4200$. This checks volume dependence at frozen positions and operator values. It does not pay for an autonomous spatial trigger, derive the masks from local scattering, or restore exact covariance after the momentum projection.
