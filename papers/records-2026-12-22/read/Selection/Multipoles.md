[All studies](../../ORDER.md) · [Original source](../../collection/Selection/Multipoles.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# The galaxy power spectrum requires an angular response. How coherent is it?

[Chapter guide](README.md) · [North extract](../../collection/Selection/multipoles_ngc.txt) · [South extract](../../collection/Selection/multipoles_sgc.txt) · [Calculation](../../collection/Selection/multipoles.py) · [Output](../../collection/Selection/multipoles.txt)

**A single coherent linear response fits these three angular moments. The data also permit a substantial uncorrelated component.** In the northern BOSS sample the squared covariance distance falls from 193.51 with no motion to 17.83 with a coherent response. Allowing the density and motion to have a free correlation coefficient improves that to 17.49. The corresponding southern results are 89.63, 18.05 and 17.94. The coherent fit has 15 nominal residual dimensions in each cap.

The fourth angular moment helps separate **motion unrelated to the density pattern** from **motion partly aligned with it**. It gives much less information about whether that alignment is perfect. This is a test of a proposed linear tracer law. Identifying a particular source of gravity or motion would require more physical predictions.

## 1. What was measured

Use the BOSS DR12 northern and southern Galactic caps before reconstruction at $`0.5<z<0.75`$, effective redshift 0.61. We use the renormalized measurements, wide-angle and window matrices, and 2,048-mock covariances of [Beutler and McDonald, Table 1 and Appendix A](https://arxiv.org/abs/2106.06324), from their [public data page](https://fbeutler.github.io/hub/deconv_paper.html). The formalism includes the wide-angle terms of [Beutler, Castorina and Zhang](https://arxiv.org/abs/1810.05051). The underlying products are [SDSS DR12](https://doi.org/10.1088/0067-0049/219/1/12), the [BOSS catalogue of Reid et al.](https://doi.org/10.1093/mnras/stv2382) and the [MultiDark-Patchy mocks of Kitaura et al.](https://academic.oup.com/mnras/article/456/4/4156/2892161).

The measurements are Fourier power multipoles of orders 0, 2 and 4, in $(h^{-1}\mathrm{Mpc})^3$. Here $k$ is in $`h\,\mathrm{Mpc}^{-1}`$. The main band is $`0.02<k<0.10`$ with eight centres from 0.025 to 0.095. This choice limits sensitivity to the largest survey modes and to small-scale velocity effects. The caps are reported separately. The [earlier configuration-space test](../Lightcone/Anisotropy.md) overlaps these galaxies and is not an independent replication.

## 2. A two-field test

In the distant-observer linear approximation let the observed tracer mode be $g+\mu^2 u$, where $g$ is the real-space tracer fluctuation, $u$ is a scalar velocity response with positive sign for coherent infall, and $\mu$ is the cosine to the line of sight. Denote their auto-powers by $A,D$ and their real cross-power by $B$. The clustering part obeys $A,D\ge0$, $B^2\le AD$. Allow an additional constant monopole $N$ for residual shot noise. Expanding

$$
 P(k,\mu)=A+2B\mu^2+D\mu^4+N
$$

in Legendre polynomials gives

$$
 P_0-N=A+\tfrac23 B+\tfrac15D,\qquad
 P_2=\tfrac43 B+\tfrac47 D,\qquad
 P_4=\tfrac8{35}D .
$$

One contrast is particularly useful,

$$
 \boxed{B=\tfrac34 P_2-\tfrac{15}{8}P_4.}                           \tag{1}
$$

It eliminates both the monopole and the velocity auto-power. If there is no cross-power, even a large unrelated motion field must give $P_4=0.4P_2$. This statement is per true wavenumber. It allows arbitrary variation in the powers between bins.

For the common-response fits set $\beta=\sqrt{D/A}$ and $r=B/\sqrt{AD}$. Let $\beta\ge0$ and $-1\le r\le1$ be constant over the fitted band. Each node retains its own free amplitude. Coherent positive response means $r=1$. A stochastic density component unrelated to the velocity can lower $r$. Stochastic motion, extra tracer physics or a scale dependence hidden by averaging may do the same. In particular, $\beta$ is a ratio of rms amplitudes, with no identification here of a separate growth rate and galaxy bias.

## 3. How the survey enters

The identities in §2 apply to underlying angular coefficients. The released estimates mix angular orders and wavenumbers. We use the following finite-dimensional forward model.

1. Combine ten fine data bins into each 0.01-wide measured bin using their recorded mode counts, following the authors' [reader](https://github.com/fbeutler/pk_tools). Retain the first 25 bins in each even order and the matching rows and columns of the pre-reconstruction covariance $C$. This produces 75 measured numbers $d$. The odd measurements are omitted. Their predicted contributions to the even measurements through the window are retained.
2. Use 25 underlying nodes per even order at $k=0.005,0.015,\ldots,0.245$. The interpolation matrix $U$ maps these 75 numbers to all 1,200 input values at the authors' 0.001 spacing through 0.4. Interpolate linearly, hold the first node fixed below 0.005, and continue the last as $k^{-2}$ above 0.245. The high-frequency continuation is a modelling assumption. It supplies the window integral without using data beyond the chosen measured range.
3. Apply the supplied wide-angle matrix $M$ and window $W$ on this full input grid. With $J$ the selected rows, define $`H=(WM)_J U`$. The square matrix has condition numbers 11.91 north and 16.85 south. Use $y=H^{-1}d$ and $V=H^{-1}C H^{-t}$ together. Taking the subvector and covariance submatrix for the target band is equivalent to allowing unrestricted amplitudes in all other recovered nodes in the linear least-squares problem. The inversion can visibly amplify individual fluctuations, especially in $P_4$. The full transformed covariance is essential.

This operation is conditional on the interpolation basis. It cannot uniquely recover arbitrary unresolved power. The main run uses the fiducial geometry of the measurement. A sensitivity test varies the geometric distortion and applies it before the survey matrices. The calculation never treats the three raw moments as independent.

Use the released power as tabulated. The baseline adds zero residual shot noise. For a test offset $N$, subtract $`(WM)_J (N\mathbf1,0,0)^t`$ from $d$ before the inverse, with the constant extending over the entire fine input grid. The reference amplitudes from the original headers are 7,380.51 north and 7,856.56 south. They set the size of the scan only. Subtracting that whole level again by default would impose a different monopole. A coloured or directional noise term is outside this test.

## 4. What the two caps decide

**Cross-power without a fixed bias.** Apply (1) to the eight recovered triples and propagate the same linear combination through $V$, obtaining $\widehat B$ and $V_B$. Test zero cross-power with $Q_B=\widehat B^t V_B^{-1}\widehat B$. A signed summary uses the mean with weights proportional to $k_i^2$.

| Cap | $Q_B$ for 8 bins | Nominal upper tail | Weighted cross-power ± mock error |
|---|---:|---:|---:|
| North | 21.06 | 0.0074 | 5,480 ± 1,739 |
| South | 14.57 | 0.0698 | 5,834 ± 2,919 |

The sign is consistent across the two summaries. Zero cross-power is under more pressure in the north. The tail areas assume independent Gaussian mocks and data with the same covariance under the tested hypothesis. For $n$ bins and $\nu=2047$ mock covariance degrees of freedom, $(\nu-n+1)Q_B/(n\nu)$ then has the $F_{n,\nu-n+1}$ law. This follows by whitening the data and mock vectors, rotating the data to the first axis and using the residual sum of squares of the first mock coordinate after projecting out the other $n-1$. The actual mocks describe galaxies in a specific cosmology, not repeated draws under every null considered here. The tails are conditional diagnostics, without adjustment for multiple bands.

**Coherence after profiling amplitudes.** Write $u_2=P_2/(P_0-N)$ and $u_4=P_4/(P_0-N)$ for the theoretical ratios from §2. Apply the linear operator

```math
 L=\begin{pmatrix}-u_2 I&I&0\\-u_4 I&0&I\end{pmatrix}
```

to the recovered vector after removing the trial noise. Minimize

$$
             Q=(Ly)^t(LVL^t)^{-1}(Ly).
$$

At fixed ratios this is the exact least-squares distance to the subspace of all amplitudes $(a,u_2a,u_4a)$, because that subspace is the kernel of $L$. The script compares the calculation with independent direct fits of the amplitudes. The optimum amplitudes in the reported coherent and free fits are positive, even though their signs are unrestricted in the projection.

| Cap | No motion $Q$ | Coherent $\beta$ | Coherent $Q$ | Free $r$ | Free $\beta$ | Free $Q$ | Improvement |
|---|---:|---:|---:|---:|---:|---:|---:|
| North | 193.51 | 0.277 | 17.83 | 0.543 | 0.427 | 17.49 | 0.34 |
| South | 89.63 | 0.303 | 18.05 | 0.594 | 0.439 | 17.94 | 0.11 |

These use 24 numbers and eight amplitudes. The coherent fit adds one common ratio and the free fit adds two. The optimum free $r$ is weakly determined. In the north $r=0.50$ and $r=1$ give $Q=17.50$ and $17.83$ respectively. In the south they give 17.96 and 18.05. The boundary at $r=1$ and the lack of an identified $r$ at zero velocity matter for any formal likelihood ratio calibration. No parameter significance is attached to the improvements.

## 5. Hold the quadrupole ratio fixed and check the fourth moment

For a direct comparison choose the illustrative ratio $u_2=0.37063$ given by the coherent $\beta=0.30$, close to both fitted values. Change $r$ and solve for $\beta$ to keep $u_2$ unchanged. This gives three models with the same lower angular ratio and very different predictions for $P_4$.

Write the two blocks of $Ly$ as $a,b$ and the blocks of $LVL^t$ as $C_{aa},C_{ab},C_{ba},C_{bb}$. Compare the fourth-moment residual after accounting for the correlated lower-moment residual,

```math
 b_* = b-C_{ba}C_{aa}^{-1}a,\qquad
 C_* = C_{bb}-C_{ba}C_{aa}^{-1}C_{ab},\qquad
 Q_{4|02}=b_*^t C_*^{-1} b_* .
```

The lower-order distances $Q_{02}=a^tC_{aa}^{-1}a$ are 6.73 and 7.31 in the two caps. The script verifies $Q=Q_{02}+Q_{4|02}$ at each fixed pair of ratios.

| $r$ | $\beta$ | Predicted $P_4/(P_0-N)$ | North $Q_{4|02}$ | South $Q_{4|02}$ |
|---:|---:|---:|---:|---:|
| 1 | 0.300 | 0.01689 | 12.21 | 10.75 |
| 0.5 | 0.475 | 0.04292 | 11.60 | 10.68 |
| 0 | 0.863 | 0.14825 | 21.33 | 14.77 |

Within this model the unrelated-motion explanation needs nearly nine times the fourth-moment fraction of the coherent one. The data have more leverage on that difference than on the factor of 2.5 between the first two rows.

The [output](../../collection/Selection/multipoles.txt) also gives nominal fixed-ratio tails. Under the Gaussian assumptions of §4, regress the second block of the mocks on the first. Conditional on the first block, estimating its regression coefficients multiplies the residual data covariance by $1+Q_{02}/\nu$. The independent residual mock scatter has $\nu-n$ degrees of freedom after the regression. Thus $(\nu-2n+1)Q_{4|02}/[n(\nu+Q_{02})]$ has the $F_{n,\nu-2n+1}$ law at fixed correct ratios. The illustrative ratio here was chosen after seeing the fit. The recovered components also mix the original measurements through the window inverse. This is a conditional contrast, not a blind prediction from a disjoint dataset.

## 6. Sensitivity and limitations

| Change | Coherent $\beta$, north / south | Gain from free $r$, north / south |
|---|---:|---:|
| Baseline | 0.277 / 0.303 | 0.34 / 0.11 |
| End at 0.08 | 0.304 / 0.323 | 0.00 / 0.00 |
| End at 0.12 | 0.267 / 0.313 | 0.80 / 0.57 |
| End at 0.15 | 0.260 / 0.280 | 0.27 / 0.00 |
| Residual noise −20% of reference | 0.260 / 0.283 | 0.38 / 0.12 |
| Residual noise +20% of reference | 0.296 / 0.325 | 0.30 / 0.09 |
| Piecewise constant spectrum, flat tail | 0.277 / 0.301 | 0.44 / 0.09 |
| Geometric stretch | 0.274 / 0.300 | 0.29 / 0.08 |

The geometric test takes $\alpha_\parallel/\alpha_\perp=101.021839/100.516238$ from [the earlier distance conversion](../Lightcone/Anisotropy.md) with unit volume dilation. At fiducial $(k,\mu)$ the spectrum is sampled at $k'=k\sqrt{(1-\mu^2)/\alpha_\perp^2+\mu^2/\alpha_\parallel^2}$ and $\mu'=k\mu/(\alpha_\parallel k')$. Reproject onto orders 0, 2 and 4 before applying the survey window. This isolates anisotropic stretch. Higher induced orders and absolute dilation at fixed node positions are omitted. The script verifies the identity limit. The [full sensitivity table](../../collection/Selection/multipoles.txt) includes a flat high-frequency tail alone and omitting the mask as a control. Omitting the mask changes the inferred southern coherent ratio to 0.285.

The zero-cross-power tail varies with the chosen scales. In the south it ranges from 0.015 to 0.092 across the listed upper cuts including the baseline. The larger wavenumbers are precisely where nonlinear velocities, scale-dependent bias and additional angular orders become more important. The cuts reuse measurements. The data give a clear reason to include an angular response, but fitting these three moments cannot establish that every tracer and velocity mode has the same underlying cause.

## Reproduction

Run `python multipoles.py` in this directory with NumPy and SciPy. No network is used. The two text extracts give the original URLs and SHA-256 hashes, fine data columns, selected covariance blocks and the precomputed product $`(WM)_J`$ retaining all 1,200 model columns. The raw column indices in zero-based order are 0, 1, 2, 6, 10 and 12. The selected measurement indices are 0–24, 80–104 and 160–184. The product is stored at nine significant digits. Supplying a local directory with the eight original files as the script's sole argument verifies the hashes, inputs and matrix products. The extraction was checked against those originals.

In the output, $Q_{\rm none}$ sets $\beta=0$. The columns labelled 02 use only the first block of the transformed contrast. The add_4 column is the change in profiled coherent distance when adding the second block and refitting, distinct from the fixed-ratio calculation in §5. The optimization uses $t=\beta/(1+\beta)$ on $[0,1]$, a grid and bounded refinements. It is numerical and does not certify global optimality.
