# Two ways to sample the same lapse

**Daniel John Murray · Bounded Observer · R316 · Mathematical models for review**

[Guide](README.md) · [General bound](Ledger.md) · [Independent calculation](examples.py) · [Results](examples.txt)

**The same flat oscillators and the same first variation reach both ends of the tradeoff.** With arithmetic averages the vacuum response vanishes at order $k^2$, while two transverse flux measurements disagree with the continuum. Changing just those two face weights to harmonic averages restores the flux measurements. The vacuum then acquires a negative term at order $k^2$.

## The finite system

Use a periodic unit cube lattice of side $L>2$ with $V=L^3$ vertices. Set $k=2\pi/L$, $f_j=\sqrt2\cos(kj)$ and $N_j=1+P f_j$ on layer $x=j$, with $|P|<1/\sqrt2$. Write $\langle\cdot\rangle$ for the mean over layers and $H(a)=1/\langle1/a\rangle$. Define

$$
 a_j=\frac{N_j+N_{j+1}}2,\qquad
 h_j=\frac{2}{1/N_j+1/N_{j+1}},\qquad g=\sin^2(k/2).
$$

Use the fixed noncompact Maxwell oscillator model of R312 and R314. Each link electric square and each face magnetic square contributes half its square times the indicated multiplier. The face label is its normal.

| Rule | $E_x$ | $E_y,E_z$ | $B_x$ | $B_y,B_z$ |
|---|---|---|---|---|
| A | $a_j$ | $N_j$ | $N_j$ | $a_j$ |
| H | $a_j$ | $N_j$ | $N_j$ | $h_j$ |

A averages the lapse on each cell's vertices. H uses arithmetic means on links and harmonic means on faces. Both agree for constant lapse and have identical linear response at every cell. H is nonlinear in the lapse. An additional requirement of exact lapse linearity would exclude it.

## Six independent static tests

Prescribe the mean flux of each field and minimize over its divergence-free, zero-mean fluctuations. The coefficient is the multiplier of half the squared imposed flux in the minimum energy density. These are comparisons between prescribed flux sectors. The vacuum calculation below keeps its own flux fixed at zero.

For either field, averaging over translations parallel to the layers preserves the constraints and cannot raise this convex energy. The layer average of the longitudinal component must be constant by the divergence equation. Each transverse component may vary freely by layer, since its own directional derivative then vanishes. Such mean-zero variations are allowed curl modes on the torus. The longitudinal coefficient is therefore the arithmetic mean of its weights. The transverse minimizer is proportional to the reciprocal of its weight, giving the harmonic mean. No cross term remains.

In order $E_x,E_y,E_z,B_x,B_y,B_z$ the exact coefficients are

```math
 \begin{aligned}
 A&:\quad (1,H(N),H(N),1,H(a),H(a)),\\
 H&:\quad (1,H(N),H(N),1,H(N),H(N)).
 \end{aligned}
```

Indeed $\langle1/h\rangle=\langle1/N\rangle$ by translation. For a continuous sinusoid of the same amplitude the harmonic coefficient is $\sqrt{1-2P^2}$. This follows by integrating $1/(1+\sqrt2 P\cos\theta)$ over a period with the tangent half-angle substitution. Both discrete and continuous $N$ have mean one and mean squared fluctuation $P^2$. Thus $H(N)=1-P^2+O(P^3)$ on the finite lattice. The two neighboring samples in $a$ reduce that variance by the factor $\cos^2(k/2)$, so $H(a)=1-(1-g)P^2+O(P^3)$.

Let $\delta$ sum the six quadratic coefficient differences from the continuum. Then $\delta_A=2g$ and $\delta_H=0$ exactly. Agreement at this order leaves room for higher-order differences between discrete and continuous averages.

## Vacuum response and the two endpoints

Let $e_L$ be the flat vacuum energy per vertex and $E$ the coefficient of $P^2$ in the vacuum energy density. Here $E$ is in energy units. Its value in flat vacuum units is $E/e_L$. A uniform lapse rescales the Hamiltonian linearly, so the uniform quadratic coefficient is zero. Both rules have the same transition term $-R_L$ from the two-photon calculation in R312. The arithmetic weights have no direct second variation. For the harmonic change,

$$
 h_j-a_j=-\frac{P^2(f_j-f_{j+1})^2}{4a_j},\qquad
 \big\langle(f_j-f_{j+1})^2\big\rangle=4g .
$$

Each of the six kinds of square contributes $e_L/6$ per vertex in the flat vacuum by equipartition and cubic symmetry. Only two change. Hence

$$
 E_A=-R_L,\qquad E_H=-R_L-\frac{e_L g}{3},\qquad
 \delta-\frac{6E}{e_L}=2g+\frac{6R_L}{e_L}
$$

for either choice in the last equality. More generally a fixed convex interpolation $(1-\lambda)a_j+\lambda h_j$ on the two faces gives $\delta=2(1-\lambda)g$ and $E=-R_L-\lambda e_L g/3$. The first variation stays fixed. This reaches every intermediate point to the same order.

The replay also tests **M**, with $\lambda=3/4$. Each of the two affected flux coefficients then exceeds its continuum value at quadratic order by $g/4$. The normalized vacuum loss is $-E/e_L=g/4+R_L/e_L$. Thus the three magnitudes agree to leading order. At finite amplitude use the harmonic mean of the interpolated weights. Interpolating the two final harmonic means would generally give a different value.

For clarity, the small term can be controlled without fitting a power law to the replay. In the axial polarization sum of R312 and R314 set $v=2\sin(p_x/2)$, $v'=2\sin((p_x-k)/2)$, $r=4\sin^2(p_y/2)+4\sin^2(p_z/2)$, $u=\sqrt{v^2+r}$, $w=\sqrt{v'^2+r}$ and $c=\cos(k/2)$. Use the displayed signed sine lift. Omitting pairs with $uw=0$, the exact sum is

$$
 R_L=\frac1{8V}\sum_p
 \frac{(uw-r-cvv')^2+[c(uw-r)-vv']^2}{uw(u+w)},
 \qquad e_L=\frac1V\sum_p u .
$$

The vectors $(v,\sqrt r)$ and $(v',\sqrt r)$ differ by at most $k$. Normalizing them gives a separation at most $2k/\max(u,w)$ by the triangle inequality. Thus $1-(r+vv')/(uw)$, half the squared separation, is at most $2k^2/\max(u,w)^2$. Dividing each numerator bracket by $uw$ changes this estimate by at most $1-c$ in absolute error. Since the frequencies are bounded, each resulting bracket is $O(k^2/\max(u,w)^2)$. The remaining factor $uw/(u+w)$ is at most $\max(u,w)$. In the centered reciprocal cube, the shell of integer indices of maximum norm $m\ge1$ has at most $24m^2+2$ points and $u\ge4m/L$. Summation gives $0\le R_L=O(k^4\log L)=o(k^2)$.

Consequently for the pair $(\delta/k^2,-E/k^2)$ the two limits are

$$
 A\longrightarrow (1/2,0),\qquad
 H\longrightarrow (0,e_\infty/12).
$$

Here $e_\infty$ is the positive Brillouin-zone average of $u$. At $L=256$ the two pairs are approximately $(0.499975,0.00000311)$ and $(0,0.198960)$. The finite transition cost is retained. The endpoint statement concerns the leading coefficient after taking the weak-source expansion at each finite size.

## Independent finite check

The [replay](examples.py) builds the entire real curl matrix $C$ on cubes of side 3 through 6. It takes a reduced singular value decomposition $C=U\Omega W^\top$ with $2(V-1)$ positive singular values. The columns of $W$ span the physical link space and those of $U$ the face space. With diagonal multipliers $D_E,D_B$ the kinetic and stiffness matrices are

$$
 T=W^\top D_E W,\qquad K=\Omega U^\top D_B U\Omega.
$$

Write subscripts for powers of $P$. Since $T_0=I$, $K_0=\Omega^2$ and $T_2=0$, expanding the principal square root $S=(TK)^{1/2}$ gives

```math
 (S_1)_{ij}=\frac{(T_1 K_0+K_1)_{ij}}{\omega_i+\omega_j},\qquad
 (S_2)_{ii}=\frac{(K_2+T_1 K_1-S_1^2)_{ii}}{2\omega_i}.
```

The vacuum coefficient is $\mathrm{tr}(S_2)/(2V)$. For a second check, at $P=\pm1/64,\pm1/128$ the replay factors $T=FF^\top$, diagonalizes $F^\top K F$ afresh and sums the positive frequencies. This matrix is similar to $TK$. Even differences at the two amplitudes cancel the leading discretization error by Richardson extrapolation.

For each static test let $Z$ consist of the three normalized constant fields and $B$ be the appropriate fluctuation basis $W$ or $U$. Direct minimization gives the matrix

$$
 Z^\top D Z-Z^\top D B(B^\top D B)^{-1}B^\top D Z .
$$

At order two its correction to $Z^\top D_2 Z$ is $-(B^\top D_1 Z)^\top(B^\top D_1 Z)$. The script also tests the unexpanded matrix at $P=0.29$. All flux and analytic coefficient comparisons use absolute tolerance $2\times10^{-11}$, with $8\times10^{-8}$ for the finite-difference check. Larger cubes use only the momentum sum. The [results](examples.txt) are numerical checks on specified free-field models. They supply no measurement of a physical gravitational coupling.
