[All studies](../../ORDER.md) · [Original source](../../collection/Lightcone/Criterion.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# When two sky maps determine whether a wave equation holds

[Overview](README.md) · [Geometry and the weaker check](Shear.md) · [Exact reconstruction](../../collection/Lightcone/criterion.py) · [Output](../../collection/Lightcone/criterion.txt) · [Algebra in Lean](../../collection/Lightcone/Lightcone.lean)

**Conditional converse for ensemble covariances.** Take a statistically homogeneous and isotropic, trace-free scalar strain in a specified synchronous frame on a round spatial background. Leave its time dependence free. Seventeen angular covariance derivatives from two ideal maps and their radial changes determine a strictly positively weighted sum of squared errors in the proposed wave equation at emission. Zero requires the equation for every populated spatial degree, almost surely at that epoch. Arbitrary initial spectra, correlations of position with velocity within each degree and both signs of the errors are allowed.

The inputs are the redshift at calibrated emission time and the distortion of images by gravity. A physical experiment would need time calibration, radial tomography and an estimate of ensemble statistics. An ordinary galaxy map does not supply this information. This construction also has a sharp instability, proved in §6.

## 1. A kinematic comparison class

Use the [geometry of image shear](Shear.md) and [light propagation](Ray.md). Work to first order in the maps and second order in their moments. Adopt a known expanding background, geodesic emitters and receiver, and null propagation by the metric. Let $x$ be the unit-sphere lookback radius, $`0<x<\pi`$, and write $s=\sin x,\ c=\cos x,\ t=c^2/s^2$. The conformal expansion is $h=a'/a$ and primes denote conformal time increasing **toward** the observer.

The fractional spatial metric in synchronous coordinates is a sum of strains $`-6r(D_iD_jY)_{\rm TF}/\ell`$ at spatial degree $n\ge2$, $\ell=n(n+2)$. Allow arbitrary twice continuously differentiable time profiles with the indicated second moments. Take finitely many spatial degrees, with no prescribed maximum. The joint law of the field and its time derivatives is invariant under the isometries of the spatial three-sphere. At each degree decompose the covariance of the three time coefficients into rank-one terms. Each term uses a harmonic $Y$ of unit point variance and weight $p\ge0$. Cross moments between the resulting terms vanish. This follows from the harmonic addition rule and positive semidefinite covariance, without independence or Gaussianity.

For one term put $v=r',\ u=r'',\ A=\ell r+3u,\ S=(\partial_\parallel^2+\ell/3)Y$ with $\partial_\parallel$ the spatial radial derivative. Let $Z$ be the variation of log redshift at fixed emission clock and $W$ the sum of the longitudinal potentials. The three scalar maps used below are

$$
 g=\partial_x Z=-3vS/\ell,\qquad
 b=\partial_x g=3(uS-v\partial_\parallel S)/\ell,\qquad
 W=A Y/\ell . \tag{1}
$$

The first two are derivatives along the cone where $\partial_x\eta=-1$. For the third pass to longitudinal coordinates with spatial potential $L=3rY/\ell$ and time shift $L'$. The potentials sum to $L''-\Delta L/3$ for arbitrary $r$. No field equation has been used. Two radial derivatives of the observed shear give the trace-free sky Hessian of $W$ divided by $s^2$, by [Shear (1)](Shear.md). Inverting that Hessian recovers all sky multipoles except zero and one. Those two are unnecessary for $W$. Keep them for $g,b$. The count replacement for a clock in [Ray §3](Ray.md) requires uniform conserved sources, or their independently known abundance.

The squared wave error is $(u+2hv+\ell r)^2=(A-2u+2hv)^2$. We need **one common positive weight** on its six terms.

## 2. The seventeen numbers

Let $M_j(f,k)$ denote the $j$-th derivative in the cosine $\mu$ of the angle between two directions, at $\mu=1$, of $\mathbb E[f(x,\hat n)k(x,\hat n')]$. This is the ordinary derivative without a factorial. Use the following orders.

| Pair | Orders $j$ |
|---|---|
| $g,g$ | 0, 1, 2, 3 |
| $g,b$ | 0, 1, 2 |
| $b,b$ | 0, 1, 2 |
| $W,W$ | 2, 3, 4 |
| $g,W$ | 2, 3 |
| $b,W$ | 2, 3 |

The missing sky degrees of $W$ contribute at most a linear polynomial in $\mu$ by isotropy about the receiver. Those terms disappear exactly. Each angular derivative at coincidence uses a sum over **all** contributing sky multipoles. Seventeen objects or pixels would not suffice.

Define $[f;X,Y]=\sum p K_\ell f(\ell)XY$, where $K_\ell=4(\ell-3)/(5\ell)$. The sum includes the rank-one terms above. In brackets the last two slots denote time coefficients.

## 3. Recovering the velocity and acceleration moments

For radial variables $a,b_0$ independent until evaluation, the sphere addition kernel is $`P_n(\cos a\cos b_0+\sin a\sin b_0\,\mu)`$, where $P_n(\cos d)=\sin((n+1)d)/[(n+1)\sin d]$. Write $F_j=P_n^{(j)}(1)$. Differentiating $(1-z^2)P_n''-3zP_n'+\ell P_n=0$ gives

$$
 F_0=1,\qquad F_{j+1}=\frac{\ell-j(j+2)}{2j+3}F_j .
$$

The angular derivative kernel at $\mu=1$ is $B_j=(\sin a\sin b_0)^j P_n^{(j)}(\cos(a-b_0))$. Put $D_a=\partial_a^2+\ell/3$ and likewise for $b_0$. Form $G_j,H_j,I_j$ by applying, respectively, $1,\partial_a,\partial_a\partial_{b_0}$ to $D_aD_{b_0} B_j$, then setting $a=b_0=x$ and dividing each by $4F_2/3$. Thus

$$
 M_j(g,g)=[G_j;v,v],\quad
 M_j(g,b)=[H_j;v,v]-[G_j;v,u],
$$
$$
 M_j(b,b)=[G_j;u,u]-2[H_j;v,u]+[I_j;v,v].
$$

Indeed $12 F_2/\ell^2=K_\ell$. Derivatives on the cosine difference can increase the order of $F_j$ by at most one per **two** derivatives at coincidence. Including the explicit $\ell$ factors, the three numerators are polynomials of degree at most $j+2,j+2,j+3$. At $\ell=0,3$ the operator $D$ annihilates degrees zero and one along every great circle. Division by $F_2=\ell(\ell-3)/15$ therefore yields polynomials of degree at most $j,j,j+1$.

The leading coefficient of $G_j$ is positive. Apart from positive factors from $F_j$, $s^{2j}$ and normalization, it is

$$
 1/9-\frac{2}{3(2j+3)}+\frac{3}{(2j+3)(2j+5)}
 =\frac{4j^2+4j+12}{9(2j+3)(2j+5)} .
$$

The factor 3 comes from the fourth derivative of the cosine composition. Thus the $G_j$ form a triangular basis. First recover all $[f;v,v]$ through polynomial degree three. Then recover $[f;v,u]$ and finally $[f;u,u]$ through degree two. The script changes basis by evaluating polynomials at the first few distinct $\ell$. These interpolation nodes place no restriction on the physical spectrum.

Also $M_j(W,W)=s^{2j}[F_j/F_2;A,A]/12$ for $j\ge2$. Orders 2 through 4 supply $[f;A,A]$ through degree two.

## 4. The mixed terms and the missing low multipoles

The unknown spatial-gradient part of $b$ obstructs a direct square. Define for $j=2,3$, with $d_2=1,d_3=7$,

$$
 X_j=-4d_j M_j(g,W)/s^{2j},\quad
 Y_j= 4d_j M_j(b,W)/s^{2j}.
$$

Using (1), $X_j=[L_j;v,A]$ and $Y_j=[L_j;u,A]-(c/s)[D_j;v,A]$, with

$$
 L_2=2t-6/7+4\ell/21,\qquad D_2=-4\ell/21-8/7,
$$
$$
 L_3=(\ell-8)(6t-4/3+2\ell/9),\qquad D_3=6(t-1)(\ell-8).
$$

To verify these, $D_a B_j$ at equal radii gives $s^{2j}F_j$ times
$j(j-1)t-j+\ell/3-(\ell-j(j+2))/(2j+3)$.
Differentiating in $a$ **before** equating the radii instead gives $s^{2j} F_j j(c/s)$ times
$(j-1)(j-2)t-(3j-2)+\ell/3-3(\ell-j(j+2))/(2j+3)$.
Multiply both by $d_j F_j/F_2$ after stripping the common $s^{2j}F_j$ and the indicated $c/s$ in the second expression, retaining $j$. The resulting polynomial formulas also hold when $F_j=0$.

Choose $`a_*=21(3t+1)`$ and $`P=a_*L_2+2L_3`$. The key cancellation is

```math
 a_*D_2+2D_3=-84 L_2 .
```

Consequently $`[P;v,A]=a_* X_2+2X_3`$ and
$`[P;u,A]=a_* Y_2+2Y_3-84(c/s) X_2`$. No scalar dipole of the lensing potential was needed. For $\ell\ge8$, $L_2>0$ and $L_3\ge0$, so $P>0$.

## 5. A test in both directions

Assemble the measured quantities

$$
 \mathcal E=[P;A,A]+4[P;u,u]+4h^2[P;v,v]
 -4[P;u,A]+4h[P;v,A]-8h[P;u,v].
$$

The preceding algebra proves

```math
 \boxed{\mathcal E=\sum p\,K_\ell P(\ell,t)
       (r''+2h r'+\ell r)^2\ \ge0 .}
```

Each coefficient multiplying a square is positive on the populated support. Thus vanishing is equivalent to the equation holding in mean square for every harmonic component, hence almost surely at that time. For continuous sample derivatives, vanishing on a countable dense set of shells gives the interval statement by continuity. A single shell cannot certify the full time history. Different laws sharing these solutions remain possible. The result tests the realized dynamics in a specified metric class. It cannot establish that the strain is produced by any particular material.

[The exact experiment](../../collection/Lightcone/criterion.txt) synthesizes the 17 numbers by expanding the addition polynomial in powers of $\mu$. The recovery receives those numbers, $s,c,h$ only. It reproduces the direct square for 240 single jets through degree 41 and four mixed solutions, including an equatorial shell and a shell with $s$ near 0.004. Two opposite residuals carried by uncorrelated components never disappear. These are exact rational examples. The proof covers arbitrary finite spectra. [Lean](../../collection/Lightcone/Lightcone.lean) checks the coefficient cancellation, positivity, assembly of the square and finite-sum implication. The optical reduction and polynomial basis argument are on paper.

## 6. What bounded measurements lose

There is **no uniformly stable recovery from the undifferentiated maps** in the rms norm without additional regularity. Fix a shell and choose one unit-variance degree at a time. Take a static synchronous strain $r=\ell^{-2}$ with $u=v=0$. This comparison metric has zero $g,b$ and $W=Y/\ell^2$. Its reconstructed tidal rms tends to zero since its variance is $K_\ell A^2/6$ with $A=1/\ell$. By the positive propagation kernel in [Shear §1](Shear.md), the image shear rms also tends to zero on any fixed compact radial interval short of the antipode. Yet

$$
 \mathcal E=K_\ell P(\ell,t)/\ell^2\ \longrightarrow\ 16/45
$$

because the leading coefficient of $P$ is $4/9$. The limiting zero maps have zero residual. Even exact knowledge of a sufficiently small undifferentiated rms therefore cannot bound this statistic near zero. A finite-resolution test needs a bandwidth or tail assumption, radial calibration, instrument response, covariance estimates and a treatment of missing modes. No observational estimate of $\mathcal E$ is claimed.

Lensing and velocity comparisons have an established history, including [Reyes et al.](https://arxiv.org/abs/1003.2185), [Amendola et al.](https://arxiv.org/abs/1311.4765) and [Pullen et al.](https://arxiv.org/abs/1511.04457). The question here concerns a particular synchronous scalar strain and a positive converse using angular derivatives. A priority claim would require a separate literature review.
