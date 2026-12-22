[All studies](../../ORDER.md) · [Original source](../../collection/Lightcone/Carriers.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# What if the sources and observers move with the markers?

[Chapter guide](README.md) · [Marker wave](../Structure/Split.md) · [Volume current](../Structure/Clock.md) · [Calculation](../../collection/Lightcone/carriers.py) · [Output](../../collection/Lightcone/carriers.txt)

**A narrow redshift slice and a finite redshift bin give qualitatively different answers.** Consider the change in number counts when both the sources and receiver follow the spatial markers instead of the comoving geodesics in the same perturbed spacetime. For a single high-frequency standing wave, the rms change per unit initial log-volume disturbance grows at least linearly with wavenumber in an infinitesimal slice at redshift 0.61. In the bin from 0.58 to 0.64 it stays below **0.016** at every present wavenumber $b\ge10$ in inverse ruler units. The increase in the thin slice comes from shifting sources between neighbouring redshifts.

These bounds concern a **difference of two first-order predictions**. They do not by themselves bound the total observed counts. The populations are conserved ideal test objects with no luminosity selection. No galaxy dynamics or galaxy identification is assumed.

## 1. Two populations on the same light cone

Use the pure scalar marker perturbation in [Split §3](../Structure/Split.md), $c_m=2$. Primes in this paper mean differentiation in conformal time $\eta$, $`dt=a\,d\eta`$, $\mathcal H=a'/a$. Let $\gamma$ be the unit three-sphere metric and $D$ its covariant derivative. At degree $n\ge2$ write $\ell=n(n+2)$, $\Delta Y_n=-\ell Y_n$. In synchronous coordinates the fractional spatial metric perturbation and spatial map displacement are

```math
 h_{ij}=-\frac{6r}{\ell}(D_iD_jY_n)_{\rm TF},\qquad
 \delta S^i=\frac{\ell-3}{\ell}r D^iY_n,\qquad
 r''+2\mathcal H r'+\ell r=0 .
```

The geodesic population $G$ follows the synchronous normals with initially uniform proper density. The first-order spatial metric has zero trace, so this density is proportional to $a^{-3}$ with zero first variation. Population $M$ has uniform number per unit target volume of $S$. Its worldlines are the kernel of $dS$. Its conserved number current is proportional to the spacetime dual of the pullback of the target volume form, as in [Clock §1](../Structure/Clock.md). This is a specific choice of initial loading. Labelling a uniform population by $S$ without changing its density would give a different preparation.

Normalize both to the same background density. The marker population's proper density perturbation $m$ and peculiar velocity $w$ in the geodesic rest frame satisfy

$$
 m=\delta\log j=-(\ell-3)rY_n,\qquad
 w^i=-\partial_\eta\delta S^i=\frac{D^i m'}{\ell},\qquad
 m'+D_i w^i=0,\qquad
 w_i'+2\mathcal H w_i=-D_i m .                                    \tag{1}
$$

The density is the first variation of the spatial map Jacobian. The velocity follows from keeping each label fixed along its worldline. The last equation says that the markers can accelerate relative to free fall. Imposing a geodesic velocity law on this population would change the prediction.

## 2. Equal clocks and equal measured redshifts

Compare the receivers at the same observation event. At zeroth order the radial coordinate on the past light cone is $x=\eta_o-\eta_s$. Put $e$ along the outward ray, pointing from observer to source, parallel transported with respect to $\gamma$. Write $w_s^\parallel=e\cdot w_s$ and $w_o^\parallel=e\cdot w_o$. The perturbation of the corrected phase clock in synchronous time is zero for this wave, since both phase and phase speed have zero first variation and the marker tilt changes the speed only quadratically. Thus an emission cut at fixed corrected clock reading is a fixed synchronous time cut at first order, even at a phase turn.

For a common ray the log-redshift difference at this cut is

```math
 d=\delta\log(1+z)_M-\delta\log(1+z)_G
   =w_s^\parallel-w_o^\parallel.                                  \tag{2}
```

Indeed a future photon travels inward and a local boost multiplies its energy by $1+w^\parallel$ to linear order. The common propagation terms cancel. A shared projected velocity at the two endpoints drops out of (2).

For proper number density $\nu$ and source velocity $U$, count the number current crossing a pencil of rays. The invariant element is $`\nu\,|k\cdot U|\,d\lambda\,dA`$, using the affine tangent $k$ and the invariant beam area $dA$. The receiver's angle element changes by $d\Omega_M=(1-2w_o^\parallel)d\Omega_G$ from local aberration. These are the number and boost laws of [Challinor and Lewis, §II](https://arxiv.org/pdf/1105.5292#page=2). At the common clock cut the geometrical beam and affine factors cancel in the comparison. Relabelling the angular position of a linear perturbation by a first-order deflection contributes at second order. The fractional count difference per clock cut and observed solid angle is therefore

```math
                 \Delta^{\rm clock}_{M-G}=m_s+w_s^\parallel+2w_o^\parallel .
                                                                         \tag{3}
```

The observer term is a dipole and is retained throughout. For observed $u=\log(1+z)$ the background Jacobian is $du/dx=\mathcal H_s$, and background counts per $`dx\,d\Omega`$ are proportional to $\sin^2x$. Shifting the two distributions by their differential redshift (2) gives

```math
 \boxed{\Delta^{u}_{M-G}
 =m_s+w_s^\parallel+2w_o^\parallel
 -\frac{1}{\sin^2x}\frac{d}{dx}
    \left(\sin^2x\,\frac{w_s^\parallel-w_o^\parallel}{\mathcal H_s}\right).}  \tag{4}
```

Here the derivative follows the past ray. One way to check the sign is to multiply the counts by a smooth test function of measured $u$. Its first variation adds the derivative of that test function times $d$. Integrating by parts in $x$ produces (4). Counts per $dz$ have the same fractional perturbation. These formulas compare physical currents and measured angles on one light cone, so using synchronous coordinates in their evaluation introduces no identification of the two observers' local frames.

Since $d/dx=D_\parallel-\partial_\eta$ on source scalars, (1) gives an alternative expression. Put

$$
 L_s=\frac{2\cot x}{\mathcal H_s}+\frac{\mathcal H_s'}{\mathcal H_s^2}.
$$

Then

```math
 \Delta^{u}_{M-G}=
 m_s-\frac{D_\parallel w_s^\parallel+D_\parallel m_s}{\mathcal H_s}
 -(1+L_s)w_s^\parallel+(2+L_s)w_o^\parallel .                      \tag{5}
```

The density gradient in (5) is a consequence of the marker equation of motion. Omitting the time derivative of the source velocity along the light cone would miss it.

## 3. Why the thin-slice signal cannot stay small at high frequency

Take an isotropic random initial harmonic $M_n$ with point variance $p_n$ in the [previous normalization](../Population/Cost.md). Only second moments enter. Prepare $m=R(\eta)M_n$ with $R_i=1$, $R_i'=0$ at $y_i=Y=10600$, where $y=a_0/a$. Write

$$
 Z=R'/\sqrt\ell,\qquad b=\sqrt{\ell}/a_0,\qquad
 K=\sqrt\ell/\mathcal H_s=b y_s/H_s,\qquad
 E=R_s^2+Z_s^2 .
$$

Let $S_s$ denote (5) without the observer term. Its rms is given exactly by

$$
 \frac{\mathbb E S_s^2}{p_n}=
 (R_s+K Z_s/3)^2+
 \frac4{45}(1-3/\ell)K^2 Z_s^2+
 \frac13[KR_s+(1+L_s)Z_s]^2.                                      \tag{6}
$$

To derive this, $w^\parallel=Z D_\parallel M_n/\sqrt\ell$. The value, first derivative and trace-free Hessian of an isotropic harmonic have zero mutual covariance by rotations. The directional first derivative has variance $\ell p_n/3$. The total trace-free Hessian variance is $2\ell(\ell-3)p_n/3$ by the Bochner identity. A unit-direction contraction extracts $2/15$ of this, since the trace-free part of $e\otimes e$ has squared norm $2/3$ and the trace-free space has dimension five. The Hessian trace yields the $K Z_s/3$ term.

The part proportional to $K$ in (6) has squared norm per unit variance

$$
 K^2\left[R_s^2/3+\frac{3\ell-4}{15\ell}Z_s^2\right].
$$

Even when the displacement crosses zero, the velocity gradient remains. At the opposite phase the acceleration contributes. For $b\ge10$, $\ell\ge10^9$ in this model. The norm of this part lies between $0.447 K\sqrt E$ and $0.578 K\sqrt E$ per unit initial rms.

### An envelope for the standing wave

Use the [oscillating background](../Return-Field/Repair.md), $a_0^{-2}=10^{-7}$, $A=0.00080594$, $C=0.00034124$, and
$A+C(1-0.00003)y^3\le H^2\le A+C(1+0.00003)y^3$. In particular $-2\le\mathcal H'/\mathcal H^2=1-\dot\alpha^2/H^2\le1$ with the dot in proper time. Let

$$
 U=aR,\quad V=aZ,\quad q=\mathcal H/\sqrt\ell,\qquad
 F=U^2+V^2+2qUV .
$$

The wave equation gives $U'=\mathcal H U+\sqrt\ell V$, $V'=-\mathcal H V-\sqrt\ell U$, hence $F'=2q'UV$. Along the expansion from the initial slice to today,

```math
 q\le\frac{\sqrt{C(1+0.00003)y}+\sqrt A/y}{b}<0.194,\quad
 \int q\,d\log a<0.384,\quad
 \left|\frac{d\log F}{d\log a}\right|\le\frac{2q}{1-0.194}.
```

For $1\le y\le1.64$ the tighter $q<0.0035$ holds by convexity of the upper bound on $q^2$ from $H^2$. Since $F_i=a_i^2$, comparison with $(1\pm q)(U^2+V^2)$ yields

```math
              0.615\,y/Y<\sqrt{R^2+Z^2}<1.62\,y/Y .                 \tag{7}
```

### Numerical consequence

At $z_s=0.61$, $`33.8<K/b<34.4`$ and $`-2<L_s<7`$ by the distance and expansion estimates below. The remaining source terms in (6) have norm below $4.63\sqrt E$ per unit initial rms. The observer dipole contributes at most $9(1.62)/(\sqrt3 Y)<0.0008$. Using both triangle inequalities and (7), without an independence assumption for the two endpoints, gives

```math
 \boxed{0.0012\, b<
   \frac{\|\Delta^u_{M-G}\|_{\rm rms}}{\sqrt{p_n}}
   <0.0052\, b \quad (b\ge10,\ z_s=0.61).}                         \tag{8}
```

By contrast, throughout $0.58\le z_s\le0.64$ the endpoint log-redshift difference (2) has rms below $0.000234\sqrt{p_n}$. These results hold at first order for each finite degree. As $b$ increases the amplitude required for a perturbative description of differential counts can decrease. Equation (8) gives no prediction of arbitrarily large physical counts at fixed finite amplitude.

## 4. What survives counting a finite bin?

Write $x_1,x_2$ for the background distances at $z=0.58,0.64$. The background-weighted fractional count difference integrated over the observed redshift bin follows immediately from (4),

```math
 \Delta^{\rm bin}_{M-G}
 =\frac{\displaystyle
 \int_{x_1}^{x_2}\sin^2 x\,(m_s+w_s^\parallel+2w_o^\parallel)\,dx
 -\left[\sin^2x\,(w_s^\parallel-w_o^\parallel)/\mathcal H_s\right]_{x_1}^{x_2}}
 {\displaystyle\int_{x_1}^{x_2}\sin^2x\,dx}.                        \tag{9}
```

Only the edge crossings remain from the shift term. The same cancellation occurs between adjacent bins weighted by their background counts. With $x=a_0^{-1}\int_1^y d\tilde y/H(\tilde y)$, endpoint bounds on $H$ give

$$
 x_1>0.0038,\quad x_2<0.01,\quad x_2-x_1>0.000394,\quad
 x_2/x_1<1.11,\quad \mathcal H_s>89 .
$$

For the ratio use the lower bound on $x_1$ and the upper bound on the increment from the low-redshift edge. These imply $L_s<7$ since $\cot x\le1/x$. By (7) the interior term in (9) per unit initial rms is at most
$1.62[1.64+(1.64+2)/\sqrt3]/Y<0.000573$. The edges cost at most

```math
 \frac{(1+1.11^2)\,1.62(1.64+1)}{89(0.000394)\sqrt3\,Y}<0.01485 .
```

Here $\sin x/x$ decreases and the denominator in (9) is at least $(x_2-x_1)\sin^2 x_1$. Therefore, for any finite collection of uncorrelated isotropic degrees with $b_n\ge10$,

```math
  \boxed{\|\Delta^{\rm bin}_{M-G}\|_{\rm rms}
      \le0.016\sqrt{\sum_n p_n}.}                                  \tag{10}
```

For example, initial rms log-volume 0.1 gives at most 0.0016 rms in this bin from changing the population and receiver. No upper frequency cutoff is needed in (10). The comparable thin-slice bounds use $\sqrt{\sum b_n^2 p_n}$ in (8). Thus a model with power on ever shorter scales must specify radial resolution before assigning an observable count amplitude.

The window is illustrative. It does not model a survey selection function. Both estimates omit the common geodesic signal by construction, and comparisons with the total would need its cross covariance with this difference. The [calculation](../../collection/Lightcone/carriers.py) verifies the inequalities with rational enclosures. Separately, it checks (5) numerically by shifting a synthetic pencil of sources to fixed observed redshift using the full collinear boost factors on a constant-$`\mathcal H`$ test background.
