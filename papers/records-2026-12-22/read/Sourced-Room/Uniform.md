[All studies](../../ORDER.md) · [Original source](../../collection/Sourced-Room/Uniform.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Holding the source fixed per unit proper volume

[Guide](README.md) · [Fixed-geometry comparison](../Common-Cone/Observables.md) · [Numerical checks](../../collection/Sourced-Room/uniform.py)

As the metric responds, keeping a uniform source requires readjusting the scalar profile. For this preparation with zero initial extrinsic curvature, the area of concentric spheres reaches a **finite, smooth first maximum**. Up to that sphere the shifted gauge energy exceeds the flat prediction at equal volume. At equal radial distance its **average** exceeds the flat average, while its **total** can lie on either side of the flat total.

## 1. Initial data

Take $8\pi G=1$, zero cosmological constant, $K_{ij}=0$, and spatial metric $d\ell^2+r(\ell)^2 d\Omega^2$. Use a spatially constant clock with normal derivative $w$. Take the scalar triplet $\phi=a\chi n$ with $n$ the radial unit vector on the unit sphere and define

```math
 A=4\pi r^2,\qquad V=\int_0^\ell A(u)\,du=\frac{4\pi}{3}\chi^3,\qquad
 s=ga^3 .
```

The radii $\ell,r,\chi$ match the distance, area and volume, respectively, to a Euclidean ball. The radial and two tangential scalar gradients in orthonormal frames are $a\chi',a\chi/r,a\chi/r$. Their product is $a^3$ since $\chi^2\chi'=r^2$.

Choose the rotationally invariant two-form $L_B=(g/3)\sum_{\rm cyclic}\phi^1 d\phi^2\wedge d\phi^3$, with no other shifts. Set the ordinary fields $B=D=0$ and the triplet momenta to zero. The shifted radial field in the energy is
$$
 \widehat B=\frac{s\chi^3}{3r^2}=\frac{sV}{A},\qquad
 A\widehat B=sV.
$$
The second identity gives the exact boundary flux. Its derivative is $sA$, so the shifted divergence is constant per proper volume. The ordinary gauge constraints and the matter momentum constraint hold. On any such ball the shifted field is a radial gradient with potential chosen zero at the boundary. It attains the gauge minimum for the given metric and scalar profile with the flux freedom of the [fixed-geometry calculation](../Common-Cone/Observables.md).

Write $p=r'$, $z=\chi/r$, $\rho_0=(3a^2+w^2)/2$. The scalar curvature of the slice is $2(1-p^2-2rp')/r^2=2\rho$, giving
$$
 \rho=\frac{a^2}{2}(z^{-4}+2z^2)+\frac{w^2}{2}+\frac{s^2 r^2 z^6}{18},
 \qquad
 r'=p,\quad 2rp'=1-p^2-r^2\rho,\quad
 \chi'=z^{-2}. \tag{1}
$$
The centre has $r(0)=\chi(0)=0$ and $p(0)=\chi'(0)=1$. Only $s^2$ enters the geometry.

## 2. Regular centre

Put $t=\ell^2$, $R=r/\ell$, $C=\chi/\ell$. The equations become
$$
 2t\frac{d}{dt}(R,p,C)
 =\left(p-R,\ \frac{1-p^2-tR^2\rho}{2R},\ (R/C)^2-C\right),
 \qquad z=C/R.
$$
For $U=(R-1,p-1,C-1)^T$ the right side is $JU+N(t,U)$ with

```math
 J=\begin{pmatrix}-1&1&0\\0&-1&0\\2&0&-3\end{pmatrix},
 \qquad N=O(|t|+|U|^2).
```

All functions are analytic near zero. The regular solution satisfies

```math
 U(t)=\frac12\int_0^1 v^{-J/2}N(vt,U(vt))\,\frac{dv}{v}.
```

The matrix factor is $O(v^{1/2}(1+|\log v|))$. The right side is a contraction on a sufficiently small closed sup-norm ball of functions continuous on a small complex disk, holomorphic inside and vanishing at zero. Indeed the integrated kernel has finite norm, $D_U N$ can be made arbitrarily small, and the image of the zero function is $O(\sup|t|)$. The same uniqueness holds among continuous regular solutions on a small real interval by integrating the equation from zero. This gives a real analytic solution with
$$
 R=1-\rho_0 t/18+O(t^2),\quad
 p=1-\rho_0 t/6+O(t^2),\quad
 C=1-\rho_0 t/45+O(t^2),\quad
 z=1+\rho_0 t/30+O(t^2).
$$
In Cartesian normal coordinates $x=\ell n$ the scalars are $aC x$ and the spatial metric is $R^2\delta_{ij}+(1-R^2)x_i x_j/\ell^2$. Both are smooth at the origin.

## 3. A finite turning sphere

Assume $\rho_0>0$. Otherwise $a=w=s=0$ for finite $g$ and the regular solution is flat. Let $\omega^2=\rho_0/3$. The following bounds hold up to the first zero of $p$,

```math
 \boxed{\ell_*\le\frac{\pi}{2\omega},\qquad
 1\ \ge\ \omega^2 r_*^2+\frac{s^2 r_*^4}{90},\qquad
 p'_* \le -\rho_*r_*/3<0.} \tag{2}
```

Initially $p>0$ is strictly decreasing. While this holds,

```math
 r^3=3\int_0^\ell r(u)^2p(u)\,du,\qquad
 1<z^3<1/p,\qquad z'=\frac{1-z^3p}{rz^2}>0 .
```

Hence $\rho$ is nondecreasing since $z^{-4}+2z^2$ increases for $z\ge1$. The constraint also gives

```math
 r(1-p^2)=\int_0^\ell r^2\rho p\,du\le \rho(\ell)r^3/3 .
```

Equation (1) implies $p'\le-\rho r/3\le-\omega^2 r$. This strict bound prevents a first loss of decrease while $p>0$. The opposite estimate on the integral using $\rho\ge\rho_0+s^2r^2/18$ gives $1-p^2\ge\omega^2r^2+s^2r^4/90$.

There is no finite obstruction to continuation while $p>0$. Away from the centre on finite intervals $r,\chi$ stay bounded and bounded away from zero, and $`0<p\le1`$. To bound the length, set $f=\sin(\omega\ell)/\omega$. Then $(p f-r f')'=(r''+\omega^2 r)f\le0$ until the earlier of the turn and $\pi/(2\omega)$. Its initial value is zero. Positive $p$ at the latter endpoint would contradict $f'=0$. This proves (2). The pure clock case $a=0$ gives $r=f$ and saturates the length bound.

At the turn $r,\chi>0$ and (1) continues smoothly across $p=0$. The two future null expansions with normals given by the future unit normal plus or minus the outward unit radial vector are $\pm2p/r$ on this slice. Both vanish there. The result concerns the first maximum of area about this centre. It supplies neither a spacetime event horizon nor an upper limit on every possible spatial extension.

## 4. Three energy comparisons

Let $`E=\int\rho\,dV`$ be the proper matter energy and $`E_B=\int\widehat B^2\,dV/2`$ its shifted gauge part. These quantities include no gravitational binding term. In particular $E$ and $`4\pi r(1-p^2)=\int p\rho\,dV`$ have different weights. A flat comparison ball of radius $b$ has
$$
 F_B(b)=\frac{4\pi s^2 b^5}{90},\qquad
 F(b)=\frac{4\pi\rho_0 b^3}{3}+F_B(b).
$$

**Equal volume.** Changing the integration coordinate to $q=\chi(u)$ gives

```math
 E_B=\frac{4\pi s^2}{18}\int_0^\chi q^4 z(q)^4\,dq,\qquad
 E-F(\chi)=E_B-F_B(\chi)
 +2\pi a^2\int_0^\chi q^2(z^{-4}+2z^2-3)\,dq .
```

Since $z>1$ throughout the increasing branch away from the centre, $E_B>F_B(\chi)$ for $s\ne0$. The scalar gradient difference is strictly positive for $a\ne0$ even with $s=0$. Comparing two self-consistent balls with and without coupling therefore need not isolate $E_B$.

**Mean at equal distance.** Write $L$ for the outer proper radius. Completing a square gives

```math
 \frac{2 E_B}{s^2}=\int_0^L\frac{V^2}{A}\,du
 \ \ge\ \int_0^L\left(\frac{2uV}{3}-\frac{u^2A}{9}\right)du
 =\frac{L^2 V(L)}{3}-\frac49\int_0^L u^2 A(u)\,du .
```

Strict concavity of $r$ makes $A(u)/u^2$ decreasing. Under the probability measure proportional to $u^2du$, this decreasing factor has negative covariance with $u^2$ by averaging the product of their differences at two independent points. Thus $`\int_0^L u^2 A\,du/V(L)<3L^2/5`$. It follows for $s\ne0$ and $`0<L\le\ell_*`$ that
$$
 \boxed{\frac{E_B}{V(L)}>\frac{s^2 L^2}{30}.}
$$

**Total at equal distance.** The smaller volume competes with the increased mean. The centre series gives $E_B/F_B(L)=1-\rho_0 L^2/63+O(L^4)$ for fixed $s\ne0$. The opposite sign is also possible. To see this analytically fix $a=w=1$ and take $s>0$. Rescaling all three lengths by $\sqrt s$ in (1) replaces $(a,w,s)$ with $(s^{-1/2},s^{-1/2},1)$. At the formal limit of these coefficients the series in the rescaled length $u$ gives
$$
 r=u(1-u^4/900+O(u^8)),\qquad
 \chi=u(1-u^4/3150+O(u^8)).
$$
Indeed the leading density is $u^2/18$, and the coefficient of $u^4$ in $p$ is $-1/180$. The integrand $\chi^6/r^2=u^4(1+u^4/3150+O(u^8))$ yields $E_B/F_B=1+U^4/5670+O(U^8)$ at small fixed rescaled boundary $U>0$. The centre contraction works uniformly near these limiting coefficients, so the positive difference persists at sufficiently large finite $s$ with $L=U/\sqrt s$. The ratio is unchanged under the rescaling. The limiting coefficients are used only for continuity of the differential equations. They would violate $s=ga^3$ at $a=0$ for finite $g$.

## 5. Numerical boundary tests

Run [uniform.py](../../collection/Sourced-Room/uniform.py) with standard Python. For $a=w=1$ the first turning spheres give the following rounded values. Energies include the angular factor $4\pi$.

| $s$ | $`\ell_*`$ | $`r_*`$ | $`\chi_*`$ | $`V_*`$ | $`E_*`$ | $`E_{B,*}`$ | $`E_*/F(\chi_*)`$ |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 0 | 1.843927 | 1.204639 | 1.579516 | 16.50673 | 35.15587 | 0 | 1.06489 |
| 1 | 1.771451 | 1.178874 | 1.530048 | 15.00389 | 34.07362 | 2.28849 | 1.09285 |
| 4 | 1.386096 | 1.002031 | 1.243256 | 8.04953 | 27.86177 | 11.17002 | 1.22551 |
| 8 | 1.092857 | 0.828416 | 1.002106 | 4.21531 | 22.60693 | 13.95470 | 1.29470 |

To keep the boundary prescription explicit, the script also stops separately at $L=1$ and $\chi=1$. The three final columns below correspond to Rlength, Rvolume and Raverage in the output. The $s=0$ control has $E_B=0$ at every boundary and undefined ratios.

| $s$ | Boundary | $L$ | $E_B$ | $E_B/F_B(L)$ | $E_B/F_B(\chi)$ | $(E_B/V)/(s^2 L^2/30)$ |
|---:|:---|---:|---:|---:|---:|---:|
| 1 | $L=1$ | 1 | 0.13564 | 0.97147 | 1.21646 | 1.11181 |
| 1 | $\chi=1$ | 1.051016 | 0.17349 | 0.96888 | 1.24256 | 1.12486 |
| 1 | turn | 1.771451 | 2.28849 | 0.93959 | 1.95460 | 1.45817 |
| 4 | $L=1$ | 1 | 2.17959 | 0.97563 | 1.25366 | 1.13403 |
| 4 | $\chi=1$ | 1.058733 | 2.89468 | 0.97405 | 1.29573 | 1.15595 |
| 4 | turn | 1.386096 | 11.17002 | 0.97724 | 1.68331 | 1.35425 |
| 8 | $L=1$ | 1 | 8.86542 | 0.99209 | 1.38873 | 1.21393 |
| 8 | $\chi=1$ | 1.089782 | 13.75323 | 1.00129 | 1.53907 | 1.29592 |
| 8 | turn | 1.092857 | 13.95470 | 1.00174 | 1.54527 | 1.29929 |

In the $s=8$ run the equal-distance total crosses its flat prediction **before** the turning sphere. The equal-volume enhancement and equal-distance mean enhancement persist on both sides of the crossing.

### Accuracy and independent checks

The solver starts at $\ell=1/64$ with the centre expansion through order six in $p$ and order seven in $r,\chi$. It advances (1) and the proper integrals by fourth-order Runge–Kutta, bisecting the last step for each requested boundary. It integrates $V$ separately from $\chi$, evaluates $E_B$ both from the field and from $s^2 V^2/(2A)$, and checks the mass integral of §3 and

```math
 \frac{E}{4\pi}=L+\int_0^L p^2\,du-2r(L)p(L)
```

by integration of (1). Reported changes are maximum absolute differences of the event length and all state components with angular factors omitted.

| $s$ | $h=1/128$ to $1/256$ | $1/256$ to $1/512$ | $1/512$ to $1/1024$ | Largest final integral residual at turn |
|---:|---:|---:|---:|---:|
| 0 | 1.60e-9 | 1.02e-10 | 6.38e-12 | 7.88e-14 |
| 1 | 1.62e-9 | 1.02e-10 | 6.42e-12 | 9.86e-14 |
| 4 | 1.87e-9 | 1.19e-10 | 7.45e-12 | 5.46e-13 |
| 8 | 5.43e-9 | 3.41e-10 | 2.13e-11 | 1.93e-12 |

At $h=1/1024$, halving the starting radius changed each result at the turn by less than $5\times10^{-13}$. The pure clock control $a=s=0,\ w=\sqrt6$ has $r=\sin\ell$ and $V/(4\pi)=\ell/2-\sin(2\ell)/4$. The maximum error at $L=1$ and the turn was below $2\times10^{-12}$. The code also reverses $s$ and checks opposite signs of $p$ at $`\ell_*\pm0.001`$. These floating-point checks provide empirical accuracy estimates. The existence, turning and energy inequalities above are analytic.

**Scope.** This constructs interior initial data with the stated matter law. It assumes those field values are allowed. The comparisons hold on the branch from the regular centre to the first turn. They do not address exterior matching, a globally uniform source on a closed slice, later evolution, experimental preparation costs, or minimization over gravitating geometries.
