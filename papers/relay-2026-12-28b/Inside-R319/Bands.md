# Which travelling waves can a single channel see?

**Daniel John Murray · Bounded Observer · R319 · Mathematical derivation for review**

[Guide](README.md) · [Parity](Parity.md) · [Calculation](bands.py) · [Results](bands.txt)

An observer can miss an entire branch of a coupled field. For the two-channel rule below and a centred cosine, the first channel sees a fourth-order discrepancy in the layer wave number where the second has a second-order one. A different, five-layer pattern sends half the first channel's signal into each of two branches in the weak-source limit. Their splitting first appears at cubic order in source strength.

## 1. Fix the period before taking the photon limit

Use $d$ copies of the free noncompact lattice Maxwell field of R316. The direction index is spatial and the channel index runs over the copies. In the quadratic Hamiltonian, the electric momenta $p_i$ and face fluxes $b_i$ have real symmetric positive definite matrix weights $E_i(j)$ and $B_i(j)$ in channel space. There are no mixed electric and magnetic terms. The layer index $j$ along axis 1 has period $L$. A bar denotes its mean.

For either family $W=E,B$ put

```math
 W_1^*=\overline{W_1},\qquad
 W_i^*=(\overline{W_i^{-1}})^{-1}\quad(i=2,3).
```

For propagation along axis $s$, take the two ordered pairs $(i,j)$ complementary to $s$. Each contributes the $d$ eigenvalues of

```math
 (E_i^*)^{1/2} B_j^* (E_i^*)^{1/2}
```

as squared speeds. Equivalently use the product $`B_j^* E_i^*`$. Multiplying the two separately sorted spectra can fail. All speeds here are slopes of positive frequencies as photon wave number $\kappa$ tends to zero at **fixed weights and fixed period**. This requires a Bloch extension or many repeats of the same period. A lone periodic box has no such sequence of nonzero photon momenta.

**Proof.** Use a common origin vertex for each oriented cell. At Bloch vector $\kappa u$, with $|u|=1$, cross with the forward differences

$$
 (e^{i\kappa u_1}S-I,\ e^{i\kappa u_2}-1,\ e^{i\kappa u_3}-1)
$$

to form the curl $C_\kappa$, where $S$ advances the layer argument. The boundary phase across one period is $e^{i L\kappa u_1}$. Changing to the physical cell centres rephases the input and output coordinates unitarily. In energy variables $(\sqrt E p,\sqrt B b)$ the equations have off-diagonal blocks $-Q_\kappa^\dagger,Q_\kappa$ with

```math
 Q_\kappa=\sqrt B\, C_\kappa\sqrt E.
```

The positive frequencies are its nonzero singular values. Such modes have $p$ in the range of $C_\kappa^\dagger$ and $b$ in the range of $C_\kappa$. This enforces the longitudinal constraints. In layer Fourier space each unweighted curl has rank $2d$ except at the zero difference vector. The total rank thus goes from $2d(L-1)$ at zero to $2dL$ at sufficiently small nonzero $\kappa$. Precisely $2d$ positive frequencies soften. A static harmonic mode need never be prepared.

Compress the derivative of $Q_\kappa$ at zero from the right kernel to the left kernel. Indeed, in the orthogonal decompositions by these kernels the complementary block is invertible at zero and both off-diagonal blocks are $O(\kappa)$. Block elimination by multipliers $I+O(\kappa)$ changes the small block by $O(\kappa^2)$ and changes singular values by relative factors $1+O(|\kappa|)$ by min-max. Thus the small singular values divided by $|\kappa|$ tend to those of the compression. If $L=1$ the complementary block is empty.

With the period mean inner product, the selected right kernel isometries are

```math
 J_1 v=E_1(j)^{1/2}(E_1^*)^{-1/2}v,\qquad
 J_i v=E_i(j)^{-1/2}(E_i^*)^{1/2}v\quad(i=2,3).
```

Use the same formulas with $B$ on the left. These exhaust the tangential kernels, where the weighted vectors must be constant. The full normal kernel is arbitrary. Its orthogonal remainder has zero mean after weighting by $\sqrt{E_1}$ or $\sqrt{B_1}$. The derivative crosses with $i(u_1 S,u_2,u_3)$. Each entry connects distinct spatial components. At most one is normal, and the shift occurs only between tangential components where it acts on a constant. The compression therefore vanishes on the remainders and is exactly

```math
 i\sqrt{B^*}\,([u]_\times\otimes I_d)\sqrt{E^*}
```

on these coordinates, with $`[u]_\times v=u\times v`$. This proves the axial formula and gives the oblique one as well. For an isolated group of positive slopes the limiting singular subspaces are the corresponding compressed ones. To see this, take convergent subsequences of normalized left and right singular vectors. Their limits lie in the kernels. Projecting each singular-vector equation onto the corresponding kernel and dividing by $\kappa>0$ gives the paired equations for the compression. Equal multiplicities then identify the whole limiting projector.

## 2. The layer averages and weak sources

Write $N_j=1+P f_j>0$, $\bar f=0$, $\overline{f^2}=1$. At the two kinds of centres use finite positive semidefinite matrix effects summing separately to $I_d$ and set

```math
 V_j=\sum_{r\in\mathbb Z}Q_r N_{j+r},\qquad
 H_j=\sum_{s\in\mathbb Z+1/2}Q'_s N_{j+1/2+s}.
```

The triples are $E=(H,V,V)$ and $B=(V,H,H)$. Both means are $I_d$. Write $T_V=(\overline{V^{-1}})^{-1}$ and likewise for $T_H$. The exact long-wave squared speeds at this finite period are

| Propagation | Electric component | Squared speeds |
|---|---|---|
| Axis 1 | Either transverse component | Spectrum of $T_H T_V$ for each |
| Axis 2 or 3 | Along axis 1 | Spectrum of $T_H$ |
| Axis 2 or 3 | Remaining transverse component | Spectrum of $T_V$ |

Now take $P$ small. For $V_j=I+P X_j$,

$$
 T_V=I-P^2 S_V+O(P^3),\qquad S_V=\overline{X_j^2}.
$$

The same holds for $H$. Thus along axis 1 use $I-P^2(S_V+S_H)$ through second order, with the two contributions separate along the other axes. This follows by expanding the symmetric squared-speed matrix, including at degeneracies. In particular the second coefficient of the sum over all three axes and all branches is $`-4\,\mathrm{tr}(S_V+S_H)`$.

For $k_m=2\pi m/L$, $\hat f_m=\overline{f_j e^{-ik_m j}}$ where the bar means the layer mean, and $Q(k)=\sum_r e^{ikr}Q_r$, Parseval gives

$$
 S_V=\sum_{m=0}^{L-1}|\hat f_m|^2 Q(k_m)Q(k_m)^\dagger .
$$

For $H$ the extra common phase $e^{ik_m/2}$ cancels. The symbol is a contraction by compressing the diagonal matrix of phases with the isometry $`v\mapsto(\sqrt{Q_r}v)_r`$. For a real normalized cosine the paired frequencies give the real part of $Q(k)Q(k)^\dagger$. Its deficit from $I$ starts with $k^2(\sum r^2Q_r-D^2)$, where $D=\sum rQ_r$. The photon limit above precedes any expansion in the separate layer wave number $k$.

## 3. Two channels with the same first moment

Take $Q_r=w_r(1,2r)^T(1,2r)$ for $r=-1,0,1$ with weights $1/8,3/4,1/8$. Use the same outer products at $s=\pm1/2$ with weights $1/2$. Both first moments equal $\sigma_x/2$, where $\sigma_x$ exchanges the channels. Their second moments are $\mathrm{diag}(1/4,1)$ and $I/4$. The two variance matrices are $\mathrm{diag}(0,3/4)$ and zero.

Put $h=1/\overline{1/N}$, $\nu_j=(N_{j-1}+N_{j+1})/2$ and $\delta_j=(N_{j+1}-N_{j-1})/2$. In the eigenbasis of $\sigma_x$, $H_j$ has entries $N_j,N_{j+1}$ in some order. Hence $T_H=hI$ **exactly**. In the original basis,

```math
 V_j=\begin{pmatrix}(3N_j+\nu_j)/4&\delta_j/2\\
 \delta_j/2&\nu_j\end{pmatrix}.
```

There is an exact positive formula for the excess of $T_V$ over $hI$. Write $R$ for the two-by-three matrix with columns $\sqrt{w_r}(1,2r)^T$, $D_j=\mathrm{diag}(N_{j-1},N_j,N_{j+1})$ and $z=(\sqrt{3/8},-1/2,\sqrt{3/8})^T$. The rows of $R$ together with $z^T$ are orthonormal. Taking the Schur complement in the rotated inverse of $D_j$ and averaging gives

```math
 h^{-1}I-T_V^{-1}
 =\overline{\frac{u_j u_j^T}{z^T D_j^{-1}z}},\qquad
 u_j=R D_j^{-1}z=\frac{\sqrt3}{8}
 \begin{pmatrix}\ell_{j-1}-2\ell_j+\ell_{j+1}\\
 2(\ell_{j+1}-\ell_{j-1})\end{pmatrix},\qquad
 \ell_j=1/N_j .
```

The two difference sequences are orthogonal in the unweighted period sum by shifting indices. The first vanishes only for a constant and the second only at period dividing two. Thus $T_V>hI$ in both directions for every longer fundamental period. For a two-layer alternation $N=1\pm P$ one obtains $T_V=\mathrm{diag}(1-P^2/4,1-P^2)$. The second channel then ties the half-centre value.

Let $\lambda_-\le\lambda_+$ be the eigenvalues of $T_V$. Normal propagation gives $h\lambda_-,h\lambda_+$ each twice. Parallel to the layers one polarization gives $h,h$ and the other gives $\lambda_-,\lambda_+$. These are statements about slopes. Finite photon wave number can give additional dispersion.

**A strict split for a single cosine.** Set $f_j=\sqrt2\cos(2\pi j/L+\phi)$ for $L\ge3$ and $P\ne0$. Put $t_j=P f_j$ and $c=\cos(2\pi/L)$. Then

$$
 4\det V_j=4+(3+5c)t_j+(3c+1)t_j^2-2(1-c^2)P^2 .
$$

The determinant is strictly increasing on the sampled values of $t$. For $L\ge4$ the derivative of the displayed polynomial is at least $1-c$ for $t>-1$. For $L=3$ its secant slope between unequal samples is $(1+t_{\rm remaining})/2>0$. Since $t$ has mean zero, its covariance with the reciprocal determinant is strictly negative. Hence

```math
 (T_V^{-1})_{11}-(T_V^{-1})_{22}
 =\frac34(c-1)\overline{\frac{t_j}{\det V_j}}>0 .
```

The eigenvalues are distinct for every allowed nonzero $P$. At $\phi=0$ reflection makes the off-diagonal vanish, so channel 1 is exactly the lower branch. For any phase, with $s=\sin^2(\pi/L)$, the difference formula in the preceding paragraph gives

$$
 T_V=hI+P^2\mathrm{diag}\left(\tfrac34s^2,\ 3s(1-s)\right)+O(P^3).
$$

In particular the first channel's small-$`P`$ coefficient of excess over $h$ is $O(k^4)$ and the second's is $O(k^2)$ for layer wave number $k=2\pi/L$. For general phase the off-diagonal of $T_V^{-1}$ is $O(P^L)$ at fixed $L$. In its expansion the coefficient of $P^n$ is a period mean of $\sin\theta_j$ times a polynomial of degree at most $n-1$ in $\cos\theta_j$ with $\theta_j=2\pi j/L+\phi$. Those sine harmonics average to zero when $`n<L`$.

**An exact crossing is possible for other profiles.** At $L=4$ take

$$
 f_j=\sqrt{2w}\cos(\pi j/2)+\sqrt{1-w}(-1)^j,\qquad 0\le w\le1 .
$$

For $0<|P|<1/\sqrt3$ the lapse stays positive. Reflection keeps $T_V$ diagonal. The difference of the first and second diagonals changes sign between $w=0$ and $w=1$ by the alternating and cosine results. At an interior crossing the two slopes coincide within this polarization while $T_V>hI$ still holds.

## 4. What a source and detector in channel 1 measure

Specify the coupling. Use a transverse electric polarization $i$ and the first channel of the layer mean of $p_i$ in the periodic part of the Bloch field. In the energy norm its representing vector is $E_i(j)^{-1/2}e_1$. Project onto the low positive-frequency singular subspace on the electric side, initialize this projected electric vector with zero magnetic amplitude and measure the same electric observable. This describes a frequency-filtered linear wave test. It does not assume access to the channel eigenvectors. A local probe with a different layer profile or a different field coupling can have other weights.

For orthonormal eigenvectors $v_a$ of the symmetric squared-speed matrix in section 1, the normalized signal at time $\tau/|\kappa|$ tends, for fixed $\tau$, to

```math
 \frac{\sum_a b_a\cos(\tau c_a)}{\sum_a b_a},\qquad
 b_a=\left| e_1^T(E_i^*)^{-1/2}v_a\right|^2 ,
```

where $c_a$ is the positive speed. This follows from cosine evolution of the electric singular vectors and the kernel projectors in section 1, since $`\overline{E_i^{-1/2}J_i v}=(E_i^*)^{-1/2}v`$. At a degeneracy only the sum of the weights in that eigenspace is physical.

**A measurement without resolving the lines.** Replace $e_1$ by any fixed real unit vector $u$ in channel space. Minus the second derivative of the limiting normalized signal at $\tau=0$ is exactly

```math
 \frac{\sum_a b_a c_a^2}{\sum_a b_a}
 =\frac{u^T B_j^*u}{u^T(E_i^*)^{-1}u}.
```

This follows by summing the spectral projectors. Write the starred matrices as $I-P^2 S+O(P^3)$ with $S=0$ for normal components. The curvature is then $1-P^2 u^T(S_{E_i}+S_{B_j})u+O(P^3)$. The same identity works if every component has its own sampling rule. This is a way to read the quadratic forms of [Parity](Parity.md) from low-band signals even when their individual lines cannot be separated. It requires the low-frequency projection before differentiation. High frequencies of small amplitude need not give small derivatives in scaled time.

For the two-channel example a tangential electric probe has weights proportional to $`|(v_a)_1|^2/\lambda_a`$ in the eigenbasis of $T_V$, both along axis 1 and parallel to the layers. The centred cosine gives exactly one line in this limit. At fixed general cosine phase the weak-source weight of the upper line is $O(P^{2L-4})$ by the off-diagonal estimate and the order-$`P^2`$ gap. The normal electric probe available parallel to the layers sees a single speed $\sqrt h$.

**A different nearly degenerate case.** Take $L=5$ and

$$
 r=(9-\sqrt{95})/2,\quad a=\sqrt{5/(2+2r^2)},\qquad
 f=a(0,1,r,-r,-1).
$$

Writing $V=I+P X$, direct substitution using $2r^2-18r-7=0$ gives

$$
 \overline{X^2}=\tfrac7{12}I,\qquad
 \overline{X^3}=\gamma\sigma_x,\qquad
 \gamma=\frac{9a^3}{640}(r^2+r-1)\ne0 .
$$

Indeed, reflection changes $X_j$ to $-Z X_j Z$ with $Z=\mathrm{diag}(1,-1)$. This selects diagonal even moments and off-diagonal odd ones. For entries $A,B,D$ of a symmetric two-by-two matrix with off-diagonal $B$, the cubic off-diagonal is $B(A^2+AD+D^2+B^2)$. Consequently

$$
 T_V=(1-7P^2/12)I+P^3\gamma\sigma_x+O(P^4).
$$

The two eigenvectors approach the two equal mixtures of channels. Channel 1 sees **both** lines with weights tending to $1/2$ each. The squared-speed split starts at $2|\gamma||P|^3$ for either propagation direction with this polarization. An order-one relative phase needs time of order $1/(|\kappa||P|^3)$ in the slope approximation. This is an iterated limit. For each fixed nonzero $P$ the photon wave number must be small enough to resolve this splitting before $P$ decreases. The short-time combined signal alone does not identify two speeds.

The [replay](bands.txt) takes singular values of the original Bloch curl on all three axes, checks both visible weights and the moment identities, and includes a pair of noncommuting effective matrices. For the centred seven-layer cosine at $P=0.4$, the two distinct normal squared speeds are approximately $0.6867341$ and $0.7483146$. Only the first survives the chosen channel projection in the limit. For the odd five-layer pattern at $P=0.2$ the corresponding weights are about $0.5112$ and $0.4888$. These results concern the specified free lattice and couplings. They do not establish that nature contains the extra field or that a theorem for another spin or interacting matter carries over.
