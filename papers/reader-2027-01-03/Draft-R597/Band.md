# The local record that a sum cannot repair

**R597 · A conditional error floor with coupled spatial response**

[Spatial equations](Spatial.md) · [Certified coefficients](Reverse.md) · [Decision check](band.py) · [Output](band.txt) · [Protection](Five.md)

## 1. Two levels of approximation

Keep the six R595 histories, nominal 31-level weights and dimensionless units. This experiment adds selected spatial modes to [R596](../Draft-R596/README.md).

* In the quadratic model the zero-frequency response is the R596 tangent dynamics. The nonzero modes are the constrained Einstein, fluid, stream and light variations in [Spatial](Spatial.md). All canonical packets are independent, pure and isotropic with covariance $hI/2$ in the stated coordinates, where $h=1/(\Omega N)$.
* In a second model replace only the zero mode by the **uncut nonlinear** R596 evolution. Keep the nonzero-mode channel computed on each central trajectory. This gives a conditional composition for the six classical preparations. It omits nonlinear interactions among the spatial waves and between them and the homogeneous motion. There is no bound here on those omitted terms, or a single full inhomogeneous unitary for arbitrary superpositions of gas preparations.

Take integer $r\ge1$, $N=10^6 r$ and length $2\pi\cdot1000r$ in $z$. Transverse area and density stay fixed. One cell is one uniform transverse slice of width $2\pi/1000$ in the material coordinates. The positions $z_i$ are slice centers. Keep the positive wave numbers $l=n/(1000r)$ in $[2,2.001)$, with both sine and cosine. There are exactly $r$ such frequencies. The band and cell geometry specify the model in advance. Changing them can change all the numbers.

For centered cell levels $x_i$ the source coefficients are
$$
 (\zeta_c,\zeta_s)=\frac{\sqrt2 W_l}{N}\sum_i x_i(\cos(l z_i),\sin(l z_i)),\qquad
 W_l=\frac{\sin(\pi l/1000)}{\pi l/1000}.
$$
The factor is the exact uniform-slice average. One has $`0.9999<W_l^2\le1`$. A mode contributes the displacement from $\zeta\ell_l$ and phase $-\Omega N K_l\zeta^2/2$ for each real component. This follows from linear canonical response and the ordering calculation in [R596](../Draft-R596/Limit.md#2-the-exact-tangent-calculation). The sources commute. Reflection symmetry makes the final displacement generators for sine and cosine commute with each other. Different frequencies act on independent variables.

## 2. What remains after every other level has been read?

The joint quadratic phase is $x^T B_j x$, where

```math
 (B_j)_{is}=\frac{\Lambda_{j,0}+2\sum_l W_l^2\Lambda_{j,l}\cos(l(z_i-z_s))}{N}.
```

At fixed spectator levels $y_s$, $s\ne0$, the remaining cell has matrix entries $r_{j,x}\bar r_{j,x'}$ of the ideal classical waveform, multiplied by

```math
 \exp[-D_j(x-x')^2+i(B_j)_{00}(x^2-x'^2)+
 2i(x-x')\sum_{s\ne0}(B_j)_{0s} y_s],
 \quad D_j=\frac{C_{j,0}+2\sum_l W_l^2 C_{j,l}}{N}.
```

This distinguishes an unknown phase that can be estimated from the others from an actual loss of coherence to the traced modes. Each fixed frequency contributes order $1/N$. The number of frequencies increases proportionally to $N$. In the stated geometry $`11.795<D_j<12.005`$.

## 3. A lower bound against arbitrary decisions with all level data

Compare cases $-1/2$ and $-1/3$, with equal priors. Write $D=D_i+D_j$, $`b_s=(B_i-B_j)_{0s}`$, $\nu=\mathbb E x^2$ and $m_3=\mathbb E|x|^3$. The [enclosures](adjoint.txt) imply

```math
 23.59<D<24.01,\quad |b_0|\le(14+2\cdot460)/10^6,\qquad
 \sum_s b_s^2\le(14^2+2\cdot460^2)/10^6 .
```

The last bound uses discrete Fourier orthogonality. All these frequencies lie below Nyquist. Thus $|b_0|+2\nu\sum_s b_s^2<0.002$.

The level strings have the same distribution in the two cases. At fixed $y$, expand the overlap $\mathrm{tr}(\rho_i\rho_j)$ by writing the real kernel as
$$
 e^{-D(x^2+x'^2)}\sum_{k\ge0}(2Dxx')^k/k!.
$$
Each term after summation over the two levels is a positive coefficient times a squared modulus. Keep $k=1$ and use Jensen's inequality in $y$. The amplitude being squared is the weighted sum of

```math
 x e^{i\omega x}\,e^{-D x^2} e^{i b_0 x^2}\,
 \mathbb E_y e^{2ix\sum_{s\ne0} b_s y_s},
 \qquad \omega=\Omega(S_j-S_i).
```

The ideal modulus is above 0.00789 by [the R595 sine bound](band.py). The other factors change it by at most $m_3(D+|b_0|+2\nu\sum b_s^2)$, using zero mean, independence and the second-order exponential remainder. This proof also works if all spectator offsets are fixed to zero. Since $m_3<0.000022$,
$$
 \mathbb E_y\mathrm{tr}(\rho_i\rho_j)\ge
 2(23.59)[0.00789-0.000022(24.01+0.002)]^2.
$$
For any binary effect $E$ insert $I=E+(I-E)$ into $\sqrt{\rho_i}\sqrt{\rho_j}$. Its Hilbert–Schmidt norm is at most the sum of the square roots of the two conditional errors by the triangle inequality and contraction of the remaining factors. Thus the equal-prior binary error is at least one quarter the trace overlap. The measurement can depend on the entire reported string. A six-label procedure can always be grouped to a binary test. Hence the worst error in the quadratic model exceeds $0.0252^2=0.00063504$.

For the second model, apply the same spatial isometry to each preparation's homogeneous comparison pair of states. This preserves the norm bound $4.2/\sqrt N$ from [Local](Local.md#3-tightening-the-finite-nonlinear-comparison). When all spectators are fixed to zero, the scalar mean shift is $x/N$ and satisfies the same second, fourth and sixth moment bounds. The root binary error is a norm in the direct sum of the two inputs weighted by the prior. It drops by at most $4.2/\sqrt N$. Therefore even this nonlinear homogeneous variant has **worst error above 0.000441**. This cannot be reconciled with transferring the homogeneous four-bit guarantee unchanged to these waves.

The test permits a single retained cell and any **level** messages. It excludes coherent joint measurements on the reporting cells and access to the gas, shape, displacement modes or optical derivatives. [Five](Five.md) changes this resource assumption.

## 4. What is unavoidable without specifying vacuum widths?

Keep the band and allow a translation-invariant Gaussian packet with arbitrary correlations among modes at each frequency, using identical translated preparations across labels. The canonical labels include the individual streams before grouping. At each $l\in[2,2.00001]$ the real cosine generator rows of the two extreme inputs have symplectic pairing greater than 13 in the normalization $`T=\sqrt{\Omega/4}\,\ell`$. This uses the same ordering of gas groups before reversing longitudinal motion. By the covariance uncertainty inequality the two costs obey $C_-+C_+>26$ at that frequency. Stationarity decouples distinct frequencies and equates the cosine and sine variances. The narrow sub-band contains at least $r/100$ positive frequencies. Therefore at least one endpoint has

```math
 D_j\ge\frac{2(0.9999)}N\,13\frac{r}{100}>2.59\cdot10^{-7}
```

from the spatial noise alone. The endpoint can depend on the covariance. Neither correlations within a frequency nor extra independent frequencies evade the bound.

Even with every spectator level available, any diagonal phase restoration at that endpoint has waveform failure at least $\mathbb E[1-e^{-d(x-x')^2}]$ with $d=2.59\cdot10^{-7}$. This exceeds $1.55\cdot10^{-10}$ by $1-e^{-u}\ge u/2$ for $0\le u\le1$ and $\nu>0.000602$. For decision error a weaker, qualitative statement follows. Dephasing of strength $d$ applied to the nominal pure waveform gives a positive definite matrix, since distinct real exponentials are linearly independent against a Gaussian measure. It dominates a positive multiple of the level diagonal. Additional normalized positive kernels and diagonal phases preserve that domination. The other hypothesis has the same level probabilities. The trace-overlap argument yields a positive worst decision floor, without claiming a large numerical value.

This last result requires a common translated Gaussian covariance, the indicated band, and access limited to level messages. It does not preclude a new encoding, monitoring the environment or a different material.
