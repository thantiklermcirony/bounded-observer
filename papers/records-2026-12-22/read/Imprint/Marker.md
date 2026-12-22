[All studies](../../ORDER.md) · [Original source](../../collection/Imprint/Marker.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Can moving markers imitate the missing galaxy motion?

[Guide](README.md) · [Linear separation](../Structure/Split.md) · [Optics](../Lightcone/Ray.md) · [Moving sources](../Lightcone/Carriers.md) · [Survey comparison](../Origin/Stream.md) · [Code](../../collection/Imprint/marker.py) · [Output](../../collection/Imprint/marker.txt)

**The answer depends on what the sources follow.** A marker wave changes the light path of a freely falling source. A source attached to a marker also accelerates, changes its density and can cross a redshift-bin edge. The second effect is much larger. Both admit quantitative tests that include the initial marker velocity.

At $`0.5<z<0.75`$ in the closed example, let $\sigma_i$ be the initial rms marker disturbance defined in §1. The following are first-order bounds on the **observed fractional number counts** in a finite measurement band, with the receiver monopole and dipole projected out. The band and taper are defined in §3.

| Source and initial spectrum | Upper bound on count rms | Upper bound in inverse-wavenumber norm |
|---|---:|---:|
| Free fall, any marker frequencies | $`0.00046\,\sigma_i`$ | $`0.036\,\sigma_i`$ |
| Free fall, $b\ge2.5$ | $`10^{-8}\,\sigma_i`$ | $`0.00000078\,\sigma_i`$ |
| Marker current, $b\ge2.5$ | $`0.065\,\sigma_i`$ | $`1.83\,\sigma_i`$ |
| Marker current, $b\ge1.25$ | $`0.115\,\sigma_i`$ | $`3.22\,\sigma_i`$ |
| Marker current, any marker frequencies | $`1.4\,\sigma_i`$ | See §5 for the limit of the test |

Here $b$ is the present spatial frequency of the **input** wave, in inverse rulers. There is no upper cutoff on the input. The inverse-wavenumber norm measures how much apparent displacement is needed to produce counts. In the measured band it charges long waves more heavily. This matters because a very fast oscillation can put a large density in an infinitesimal redshift slice while hardly moving a source.

For comparison, under the [Chapter 33 survey model](../Origin/Power.md) with the qualifications in §5, the required total count rms exceeds **0.60 north and 0.58 south**. Even with an arbitrary isotropic density field supplied for free, the required additional signal in the second norm exceeds **0.80 north and 0.56 south**. These last bounds allow arbitrary angular structure and correlation in the added field at the level of the recovered moments. They use no identification of that field with a velocity.

## 1. What counts as a small disturbance?

Use [Repair](../Return-Field/Repair.md) with $A=0.00080594,\ C=0.00034124,\ w=a_0^{-2}=10^{-7},\ c_m=2$, $y=a_0/a$ and initial $Y=10600$. Put $L=\sqrt{n(n+2)}$, $b=L/a_0$, $n\ge2$. Denote the unit-sphere metric by $\gamma$ and one unit point variance harmonic by $F$. Primes mean conformal-time derivatives. Recall the pure scalar wave in [Split §3](../Structure/Split.md). The synchronous congruence follows the unperturbed phase clock including at phase turns. Write

$$
 m=\delta\log j=RF,\qquad R=-(L^2-3)r,\qquad Z=R'/L,\qquad
 R''+2\mathcal H R'+L^2R=0,\quad \mathcal H=aH .
$$

On a fixed clock cut the spatial map perturbation is $`\delta S=-R\,DF/L^2`$ and the fractional spatial metric perturbation is
$`h_{ij}=6R(D_iD_jF)_{\rm TF}/[L^2(L^2-3)]`$. Use the relative strain of the map and the physical velocity of the marker current with respect to the synchronous geodesics,

```math
 E_{ij}=\tfrac12(\delta(S^*\gamma)_{ij}-h_{ij})
 =\frac{RF}{3}\gamma_{ij}-\frac{R}{L^2-3}(D_iD_jF)_{\rm TF},
 \qquad {\bf v}=-\partial_\eta\delta S=Z DF/L .
```

The common spatial relabelling cancels out of $E$. These quantities compare the pullback of the target metric with the physical metric divided by $a^2$ on the specified cut, and two physical four-velocities in the same local frame. The trace equals $m$. The [harmonic identities](../Lightcone/Carriers.md) give

$$
 \langle |E|^2+|{\bf v}|^2\rangle
 =\frac{L^2-1}{L^2-3}R^2+Z^2\ge R^2+Z^2 .
$$

Take any finite spectrum with homogeneous isotropic second moments. Diagonalize the two initial coefficients at each degree as in [Criterion §1](../Lightcone/Criterion.md), absorb each variance into its amplitude, and put
$\sigma_i^2=\sum(R_i^2+Z_i^2)$.
Thus a bound on the rms combined strain and speed implies the same bound on $\sigma_i$. A small displacement alone controls neither its derivatives nor the velocity. The rms criterion is necessary for uniformly small data. It gives no pointwise guarantee that a finite map stays invertible or a current stays timelike.

All bounds below use unit input $R_i^2+Z_i^2=1$ for each independent component. Squared norms add over uncorrelated components by linearity, including after filtering. The theorem concerns the first variation around the identity map. It does not bound nonlinear corrections.

## 2. Control of both initial quadratures

Write $N=\log(Y/y)$, $h=H/y$, $s=\sqrt{Cy}/(2b)$ and $\epsilon=1-\sqrt{Cy}/h$. Here $h$ without indices is the expansion rate in present ruler coordinates. Put
$`J=\left(\begin{smallmatrix}0&1\\-1&0\end{smallmatrix}\right)`$ and $D=\mathrm{diag}(1,-1)$. The wave equation gives

```math
 X=a(R,Z)^t,\qquad X_N=((b/h)J+D)X,\qquad
 T(s)=\begin{pmatrix}1-3s^2&-s\\3s&1\end{pmatrix}.
```

The following change of variables removes *all* amplitude drift in the exactly pressureless, zero-constant expansion $h=\sqrt{Cy}$. More generally, since $s_N=-s/2$,

```math
 (TX)_N=(b/h)JTX+\epsilon B(s)TX,\qquad
 B=(TD-sT_s/2)T^{-1}=
 \begin{pmatrix}1-9s^2/2&(5s-9s^3)/2\\9s/2&9s^2/2-1\end{pmatrix}.
```

To verify it, use $T(J+2sD)-s^2T_s=JT$ and $2sb/h=1-\epsilon$. The rotation term is skew. Both $T$ and its inverse have norm
$`F_*(s)=(d+\sqrt{4+d^2})/2`$ with $d=\sqrt{4s^2+9s^4}$ by determinant one and the sum of squared entries. The symmetric part of $B$ has norm bounded by
$\sum_{p=0}^3 c_p s^p$ with $c=(1,3.5,4.5,2.25)$.

From [the background bound](../Lightcone/Ceiling.md),
$|\epsilon|\le 0.000016+A/(2Cy^3)$.
For $y_l\le y\le1.75$ and $b\ge b_0$, take all $s$ values on the right at $b_0$. Since $\log Y<10$,

```math
 \sqrt{R^2+Z^2}\le\frac yY\,G(b_0,y_l),
```

```math
 G= F_*(s_Y) F_*(s_{1.75})
 \exp\!\left[\sum_{p=0}^3 c_p
 \left(0.00016\,s_Y^p+\frac{A\,s_{y_l}^p}{C y_l^3(6-p)}\right)\right]. \tag{1}
```

This uses the integral of the bound on $|\epsilon|s^p$ in $N$. For $b_0=2.5$, $G(2.5,1.5)<1.74$, including any initial velocity phase. In particular the actual three-dimensional speed at $y=1.61$ rewound by the factor $Y/y$ of [Stream](../Origin/Stream.md) is below $1.74\sigma_i$ for these modes. The marker current accelerates. The following calculation handles that acceleration on the light cone directly.

For long wavelengths a different estimate is useful. The unscaled norm $\sqrt{R^2+Z^2}$ is nonincreasing in $N$. Starting with the same data in the pressureless comparison, the equations for the unscaled pair differ by $(b/h-b/\sqrt{Cy})J$. Variation of constants with a contractive propagator, followed by contraction from any intermediate $u\in[1.75,Y]$ to observation, gives

```math
 \sqrt{R^2+Z^2}\le\min\left\{1,
 \frac{u}{Y} F_*(s_Y) F_*(s_u)
 +b\left(\frac{18.4}{u^{7/2}}+\frac{0.00174}{\sqrt u}\right)\right\}. \tag{2}
```

Indeed the difference integrates to at most
$b[A/(7C^{3/2}u^{7/2})+2(0.000016)/\sqrt{Cu}]$.
Also $|Z|\le17.7b+3\cdot10^{-8}$ on the survey shell by integrating $(a^2R')'=-L^2a^2 R$ as in [the optical estimate](../Lightcone/Ceiling.md).


## 3. Finite propagation and the measured redshift

Population G consists of freely falling sources at rest in the synchronous congruence with uniform initial proper density. Population M follows the labels of $S$ with uniform number per unit target volume. They are ideal complete populations, with their own observers at one observation event. There is no independent peculiar motion or intrinsic selection. A frozen initial density carried into free fall is a separate [loading hypothesis](../Lightcone/Fossil.md).

Use radial distance $d=a_0 x$ with $x=\eta_o-\eta$ and $p(d)=a_0\sin x$. The background volume measure is $`p^2\,dd\,d\Omega`$. At a fixed emission clock, [Ray](../Lightcone/Ray.md) gives the log-redshift perturbation $`\mathcal Z_G=\int_0^x g\,dx`$ from the conformal strain rate $`g=h'_{\parallel\parallel}/2`$. For M add $v_s-v_o$, the projections of the two velocities along the outward ray. At **fixed observed redshift** the exact first-order result is

```math
 \mathcal N_M=\mathcal N_G +m+v_s+2v_o
 -\frac{1}{p^2}\partial_d\!\left[p^2(v_s-v_o)/h\right]. \tag{3}
```

This is [Carriers (4)](../Lightcone/Carriers.md) in ruler units. The derivative follows the light cone including the time derivative. The $2v_o$ arises from receiver aberration. Going to synchronous coordinates alone eliminates none of the velocity terms. Below we expressly project out the sky monopole and dipole on each sphere. This removes $v_o$ and the radial derivative of its coefficient. It assumes an ideal angular subtraction before any masking.

For G the integrated result [Ceiling §1](../Lightcone/Ceiling.md) gives $`\|\mathcal N_G\|\le0.00046`$. For $b\ge b_0$ replace the original energy bound along the *whole ray* by $`E_*=1.75G(b_0,1)/Y`$. The rms of $g$ is bounded by $`g_*=2E_*/\sqrt{5(b_0^2/w-3)}`$. The rms of the conformal focusing perturbation is below $`Q_*=1.156E_*+108g_*`$. The sine-kernel estimate there, with $X=0.0071$, yields

```math
 \|\mathcal Z_G\|\le Xg_*,\qquad
 \|\mathcal N_G\|\le
 \frac{g_*X+Q_* X^2/3}{1-X^2/6}+3g_*/92+2Xg_* .
```

At $b_0=2.5$ these give $4\cdot10^{-10}$ and $10^{-8}$ respectively. Observer and emitter terms, changes of beam area and integrated frequency shifts are included.

### The two norms

Take a radial taper $W$ supported inside $`0.5<z<0.75`$, zero at its edges, with $`\|\partial_d W\|_2\le1.5\|W\|_2`$. For instance $\sin[\pi(d-13.2)/4.8]$ on $13.2\le d\le18$, zero elsewhere, satisfies the condition. The shell has $`12.9<d<19`$, $h>0.029$. Norms use the background measure above. Filter $W\mathcal N$ into present spatial wavenumbers $b_l=2.5$ through $b_h=9.6$, and divide by $`\|W\|_2`$. Call its rms $\mathcal B$. For the second norm $\mathcal S$ also multiply each output amplitude by $\Lambda/b$ at its **output** wavenumber, where

```math
 \Lambda=\frac{Y\sqrt{A+C y_*^3}}{y_*^2}<194,\qquad y_*=1.61 .
```

This weighting matches the velocity conversion of [Stream](../Origin/Stream.md) when a radial derivative produces the counts. Here it is applied to the entire count signal. For a precise spherical realization use the spectral projector of the round spatial Laplacian at $a_0$, extend the tapered signal by zero and take the ensemble rms of its $L^2$ norm. This defines the sky test without assuming spatial stationarity of its output.

By duality the first norm tests the unnormalized field $W\mathcal N$ against functions with $`\|\psi\|_2\le1`$ and $`\|\partial_d\psi\|_2\le b_h`$. For $\mathcal S/\Lambda$ the bounds are $1/b_l$ and 1. They follow from the full spatial gradient norm on the chosen spectral subspace. Integrate (3) against $W\psi$ with the background measure. The derivative term pairs $v_s/h$ with $W\partial_d\psi+\psi\partial_d W$. There is no derivative of the unknown velocity left and no discarded edge term. Write $g_N$ for the bound on $\mathcal N_G$, $E_s=1.75G(b_0,1.5)/Y$. Since $`\|v_s\|\le E_s/\sqrt3`$ at a point, Cauchy–Schwarz gives

```math
 \begin{aligned}
 \mathcal B_M &\le g_N + E_s\left(1+0.578+\frac{0.578(1.5+b_h)}{0.029}\right),\\
 \mathcal S_M &\le194\left[\frac{g_N}{b_l}+E_s\left(\frac{1+0.578}{b_l}
                  +\frac{0.578(1+1.5/b_l)}{0.029}\right)\right].
 \end{aligned} \tag{4}
```

The inequalities hold for the rms of the filtered field itself. For example, before taking the expectation in the dual bound, the integral with $`\psi\,\partial_d W`$ costs at most $`\|\psi\|_2\|v_s\,\partial_d W/h\|_2`$. This avoids summing a separate upper bound for every output mode. Angular projection is contractive and commutes with radial multiplication and differentiation. Equation (4) controls arbitrarily short input waves leaking into the band. Without finite resolution, the [thin-slice counterexample](../Lightcone/Carriers.md) still applies.

## 4. Very long waves in the moving population

We also bound $\mathcal B_M$ with no lower input cutoff. For $b\le2.5$ use [Carriers (5)](../Lightcone/Carriers.md) after projecting out the two lowest sky orders. In the following expression $F_x$ and $F_{xx}$ are spatial derivatives along the background great circle. Apply the angular projection to the full expression,

$$
 \mathcal N_M-\mathcal N_G =
 RF-K\left(Z F_{xx}/L^2+R F_x/L\right)
 -(1+\mathcal L) Z F_x/L,\qquad
 K=b/h,\qquad \mathcal L=2\cot x/\mathcal H+\mathcal H'/\mathcal H^2 . \tag{5}
$$

Here $|1+\mathcal L|\le2+2/(dh)$. In particular (5) includes the acceleration term $-KR F_x/L$.

Let $z_b=19b$. Upper bounds on the projected rms of $F,F_x/L,F_{xx}/L^2$ are respectively

```math
 m_*=\min(1,0.224z_b^2),\qquad v_*=\min(0.578,v_0),\qquad
 t_*=\min(0.448,0.299+m_*/3),
```

```math
 v_0=\min(0.448z_b,\,0.299z_b+0.19z_b^2).
```

Indeed $F(0)$ is a sky monopole, $F_x(0)$ a dipole, and $F_{xx}(0)$ after monopole removal has rms at most $\sqrt{4/45}L^2$. The radial [frequency sum](../Lightcone/Ray.md) has second, fourth and sixth moments $L^2/3$, $L^2(3L^2-4)/15$ and $L^2(3L^4-12L^2+16)/21$. Thus the last two are bounded by $L^4/5$ and $L^6/7$. Integrate the Taylor remainders along the ray using $Lx=bd$. For $`t_*`$ split off the trace $-F/3$ and use the trace-free Hessian bound. For terms containing $1/d$ use the Taylor bounds before replacing $d$ by 19. This gives the following bound on the last coefficient times the projected derivative,

```math
 c_*=\min\!\left[(2+2/(12.9\cdot0.029))0.578,\ (2+2/(19\cdot0.029))v_0\right].
```

With $`K_*=b/0.029`$ take $`A_0=m_*+K_*v_*`$ and $`A_1=K_*t_*+c_*`$. If $E$ is the upper bound from (2), the projected count rms is at most

```math
 0.00046+\min\left\{E\sqrt{A_0^2+A_1^2},\
 A_0E+A_1(17.7b+3\cdot10^{-8})\right\}. \tag{6}
```

This is a shell bound before the spatial filter, so it bounds $\mathcal B_M$ as well. The [calculation](../../collection/Imprint/marker.py) covers $`0<b\le2.5`$ by 1,024 intervals using rational bounds, with integer square roots rounded outwards. In each interval it takes $`F_*`$ at the lower frequency, and the additive error of (2) and coefficients of (6) at the upper frequency. The first interval uses contraction. The largest result is below 1.36. Combining with (4) by addition of variances yields the quoted 1.4.


## 5. A survey test without prescribing the angular dependence of the signal

Use the [BOSS DR12 extracts, wide-angle and window matrices, noise convention and covariance](../Selection/Multipoles.md), as in [Power §§1–2](../Origin/Power.md). The baseline uses the 24 recovered moments at eight nodes with linear interpolation, no additional noise offset and squared covariance distance at most 36. In the local continuum convention $b=s_V k$ with $s_V=100.8530\ldots$ and $0.025\le k\le0.095$ in $`h\,\mathrm{Mpc}^{-1}`$. These are inside the band of §3.

**Identification assumption.** For the comparison, assume the underlying recovered moments represent the band power of the ideal filtered counts of §3, or that the passage to the recovered band does not increase the corresponding two norms. This includes subtraction of the lowest sky orders, and assumes leakage from unmodelled higher moments into the recovered 0, 2 and 4 is negligible. The supplied survey matrices describe a particular estimator of local power. They do not prove this identification for arbitrary light-cone fields. The bounds on the spherical sky and those on the recovered moments hold separately without it.

Write the hypothetical count amplitude as $g+e$, with $\mathbb E|g|^2$ independent of the cosine $\mu$ to the line of sight. Allow $e$ to depend arbitrarily on direction and be arbitrarily correlated with $g$. Let $P=\mathbb E|g+e|^2$, $P_j=(2j+1)\langle L_j(\mu) P\rangle_\mu$ with Legendre polynomials and uniform angular average. In this convention the two target squared norms are

```math
 \mathcal B_{\rm tot}^2=\int \frac{k^2 P_0}{2\pi^2}\,dk,\qquad
 \mathcal S_e^2=\frac{(\Lambda/s_V)^2}{2\pi^2}
       \int \langle\mathbb E|e|^2\rangle_\mu\,dk .
```

The first uses the monopole alone. To bound the second choose any two numbers $a,c$ with $z=5|a|+9|c|<1$. Set $u=(5a^2+9c^2)/(1-z)$ and $`W_*=-u+5aL_2+9cL_4`$. The following inequality is pointwise in $k$,

$$
 \boxed{\langle\mathbb E|e|^2\rangle_\mu\ge -uP_0+aP_2+cP_4.} \tag{7}
$$

Indeed $`W_*<1`$ and completing the square gives
$`W_*|g+e|^2-|e|^2\le W_*|g|^2/(1-W_*)`$.
Write $`t=W_*+u`$. By $\langle t\rangle=0$ and orthogonality,

$$
 \left\langle\frac1{1+u-t}\right\rangle
 \le\frac1{1+u}+\frac{5a^2+9c^2}{(1+u)^2(1+u-z)}\le1 .
$$

The right side after angular averaging the square bound is therefore nonpositive. In particular a large but isotropic hidden field cannot be used to evade (7) by choosing a finely correlated small correction.

Choose the tabulated witness pairs in [the script](../../collection/Imprint/marker.py) at each node. Interpolate the **three weights** $(-u,a,c)$ linearly. Convexity preserves the inequality between nodes. Integrating against the interpolated recovered powers gives a linear functional $l$ on the 24 moments. On the covariance ellipsoid with data $d_{\rm obs}$, covariance $V$ and squared radius $q$ its value is at least

```math
 l^t d_{\rm obs}-\sqrt{q\,l^t V l}.
```

The script computes the first functional by exact polynomial quadrature and the second using the integral of pairs of linear basis functions, both in floating point. The witness coefficients were chosen using the data. Their validity follows directly from (7), independent of optimality. The [output](../../collection/Imprint/marker.txt) includes two other radii and noise offsets.

| Cap at $q=36$ | Lower $\mathcal B_{\rm tot}$ | Lower $\mathcal S_e$ |
|---|---:|---:|
| North | 0.6058 | 0.8058 |
| South | 0.5884 | 0.5627 |

**Consequences under the identification assumption.** With purely marker-carried sources at any frequencies the total amplitudes alone require $\sigma_i>0.43$ north and $>0.42$ south. A combined initial strain and speed of 0.1 rms falls short. For waves with $b\ge2.5$, even allowing an extra arbitrary isotropic count field, the directional test still requires $\sigma_i>0.44$ north and $>0.30$ south. For free-fall optics plus arbitrary isotropic density at all frequencies the corresponding requirements exceed 22 and 15. These are necessary extrapolations of a linear model, with no assertion that large deformations stay physical.

A remaining loophole is a large independent isotropic density superposed with marker-following contributions at **low** input frequencies. The all-frequency total bound does not apply to such a sum and the second norm bound is weaker there. A claim about that case requires controlling its angular and radial leakage. More generally, changing the tracer current, adding intrinsic anisotropy, selection, later forces or substantial gain from processing changes the test. Neither the identification assumption nor a specific marker loading is derived from observation alone.

Run `python marker.py` with NumPy and SciPy. The propagation inequalities use rational arithmetic. The survey replay reads the archived Chapter 32 products locally. This is a covariance-distance diagnostic on the same data as the earlier tests, with no independent significance assigned.
