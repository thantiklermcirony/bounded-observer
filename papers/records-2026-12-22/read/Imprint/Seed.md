[All studies](../../ORDER.md) · [Original source](../../collection/Imprint/Seed.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# When a stored pattern becomes geometry

[Guide](README.md) · [Radiation](Bath.md) · [Thermal cost](Ledger.md) · [Constraints before radiation](../Structure/Initial.md) · [Calculation](../../collection/Imprint/seed.py) · [Output](../../collection/Imprint/seed.txt)

**For every smooth positive distribution of material per reference cell with fixed total, there is a unique gravitational initial geometry in the class below.** Its volume and total entropy are fixed. The matter distribution selects how much of a pattern appears as local compression and how much as variation of physical volumes. The long and short wavelength limits are different. At second order there is an explicit sign change in the shift in squared expansion between initial data sets.

This is an initial-value result. We do not infer that a memory operation summons matter or chooses the pattern. Here a record is an amount of conserved material or entropy that can be measured against the physical marker labels. Its distribution is an input.

## 1. Define a physical label and fix what is held constant

On the unit three-sphere let $\langle\cdot\rangle$ denote the uniform normalized integral. Take the identity marker $S$, zero normal marker velocity, spatial metric $h=a^2\psi^4\gamma$ and mixed extrinsic curvature $H_L I$ with $H_L$ constant and positive. Fix total spatial volume by $\langle\psi^6\rangle=1$. A label cell therefore has physical volume factor $\psi^6$. Fix $\Lambda/3=A$, $a^{-2}=w y^2$ and the [chosen coupling](../Return-Field/Repair.md). All matter is instantaneously at rest in this normal frame. Radiation is isotropic on this slice.

Take smooth $L>0$ with $\langle L\rangle=1$. Put $g=L/\psi^6$. Use matter contributions to $H^2$ of $M g$ and $R g^{4/3}$ with $M,R>0$. In this note the letters denote the contributions at the selected epoch, including the powers of $y$. This prescribes one common number loading for the pressureless component and radiation entropy. It assumes local adiabatic compression, so $T/\bar T=g^{1/3}$. The total particle number and radiation entropy are unchanged because $\langle\psi^6 g\rangle=1$.

The matter term can also include the actual phase field on a slice with $\alpha=0$ everywhere. With contribution $M_\alpha g$ choose $v=\sqrt{3 M_\alpha g}$. Its energy has the prescribed form and its spatial momentum vanishes. This gives exact constraint data. The phase energy is not an exactly conserved number afterwards. For the numerical example take $M=C y^3$, $R=R_0 y^4$ at $y=10600$ in the effective matter approximation of [Bath](Bath.md). The high-frequency phase of a specified present solution need not be zero at that exact redshift.

## 2. The constraints close for every positive profile

The momentum constraint holds identically. Half the scalar curvature is $a^{-2}(3\psi^{-4}-4\psi^{-5}\Delta_\gamma\psi)$. The identity marker contributes exactly $3a^{-2}\psi^{-4}$ to the energy side. Write $D=H_L^2-A$. Thus the Hamiltonian constraint is
$$
 \boxed{-4a^{-2}\Delta_\gamma\psi+3D\psi^5
 =3M L\psi^{-1}+3R L^{4/3}\psi^{-3}.} \tag{1}
$$
The background curvature cancellation here is exact even with spatially varying $\psi$. The differential operator still knows the geometry of the sphere.

For a fixed $D>0$ let $s_D$ be the unique positive root of $M s_D+R s_D^{4/3}=D$. The constants $(\min L/s_D)^{1/6}$ and $(\max L/s_D)^{1/6}$ bracket a solution as lower and upper solutions. Indeed after moving all terms to the left the reaction term is strictly increasing in the positive variable $\psi$. Its pointwise zero is $(L/s_D)^{1/6}$.

For existence, choose $B$ larger than the supremum of the reaction derivative on this interval. Apply the inverse of $-4a^{-2}\Delta_\gamma+B$ to $B\psi$ minus the reaction. The inverse is positive by the maximum principle. Iteration from the lower constant is increasing and bounded above by the upper constant. Bounded forcing gives uniform $W^{2,p}$ estimates for any finite $p$, hence convergence along a subsequence in $C^1$ for $p>3$. Monotonicity fixes the limit, and elliptic regularity makes it smooth. The maximum principle applied to the difference gives uniqueness. This uses ordinary elliptic theory on the compact sphere. See [Holst and Tsogtgerel](https://arxiv.org/abs/1306.1801) for related methods in the conformal constraint problem.

Increasing $D$ decreases the solution strictly by the same comparison. Its dependence is smooth because the linearized operator has strictly positive zeroth-order term. The constant brackets tend uniformly to infinity as $D$ falls to zero and to zero as $D$ tends to infinity. Therefore exactly one $D$ gives the required volume. A nonpositive $D$ cannot solve (1) by integration. There is no extra choice of the expansion once $a,A,M,R,L$ and this class are fixed.

## 3. The record has two parts

The exact quantity
$$
 \zeta_L=2\log\psi+\tfrac13\log g=\tfrac13\log L
$$
adds the local logarithmic scale change to the material compression. At first order this is $-\Psi+\delta_\gamma/4$ on the specified slice, the usual curvature perturbation associated with uniform radiation density. This identity does not imply that $\zeta_L$ is conserved during arbitrary later evolution relative to the marker cells. Material crossing their boundaries changes the record.

Take $L=1+\epsilon f$, $\langle f\rangle=0$. Put $\psi=1+\epsilon p+O(\epsilon^2)$, $J=3M+4R$. The volume condition gives $\langle p\rangle=0$, hence the integrated first variation of $D$ is zero. On one harmonic with physical wavenumber squared $k^2=\ell/a^2$, (1) gives
$$
 p=\frac{J}{4k^2+6J}f,\qquad
 g=1+\epsilon\frac{4k^2}{4k^2+6J}f+O(\epsilon^2). \tag{2}
$$
At long wavelengths most of the label excess goes into physical volume. At short wavelengths most goes into density. An observer using equal *label* volumes as equal *physical* volumes would overestimate this density contrast by $1+3J/(2k^2)$ at first order. At $b=k/y=2.5$ the overestimate is about **14.45 times** for the chosen parameters. At $b=30$ it is about **1.09 times**. This is a specific measurement error that can occur in curved geometry even when bulk dynamics resemble flat equations.

## 4. A sign change with the total record held fixed

Multiply (1) by $\psi$, average and integrate by parts. Exactly,
$$
 D-M-R=R\langle\psi^6[g^{4/3}-1-\tfrac43(g-1)]\rangle
       -\tfrac43a^{-2}\langle|D_\gamma\psi|^2\rangle . \tag{3}
$$
The positive term is the photon compression cost at fixed entropy, together with any other adiabatic radiation. The negative term comes from the spatial gradient in the constraint. At order $\epsilon^2$, each orthogonal mode contributes
$$
 \left[\frac{2R}{9}\left(\frac{4k^2}{4k^2+6J}\right)^2-
 \frac{4k^2}{3}\left(\frac{J}{4k^2+6J}\right)^2\right]\langle f_k^2\rangle .
$$
The ratio of the positive to the absolute negative term is $8Rk^2/(3J^2)$. Thus a single mode has a **negative** shift below and a **positive** shift above
$$
 b_{\rm switch}=\frac1y\sqrt{\frac{3J^2}{8R}}.
$$
This is a change in the initial expansion between two worlds at the same volume, total matter and entropy. It is neither acceleration in one world nor an observed sign reversal in a galaxy spectrum. At fixed finite amplitude higher orders can move the crossing. With the 147 Mpc trial parameters and standard radiation content the continuous boundary is $10.21058$ in inverse rulers. Only the discrete frequencies are allowed.

## 5. Nonlinear inverse check

Independently prescribe $\psi$ proportional to $1+t\sqrt2\cos(n\chi)$ and normalize the volume exactly, where $\chi$ is geodesic angle. At each point solve $Mg+Rg^{4/3}=D-4a^{-2}\Delta\psi/(3\psi^5)$ for positive $g$. Vary $D$ until $\langle\psi^6g\rangle=1$. This defines a family $L=\psi^6 g$ without solving the forward elliptic problem numerically. Its two first-order harmonics have degrees $n$ and $n-2$ since $2\cos(n\chi)=[\sin((n+1)\chi)-\sin((n-1)\chi)]/\sin\chi$. The first variation of $D$ vanishes on all zero-mean profiles, so the second-order part of $L$ does not change the predicted quadratic shift.

The test chooses the input scale to give rms $\zeta_L$ close to $4.58\cdot10^{-5}$ as an illustration, motivated by the square root of the conventional primordial amplitude. It does not calculate that amplitude. The fractional shift $(D-M-R)/(M+R)$ is about $-3.99\cdot10^{-11}$ at $b\simeq10$ and $+5.57\cdot10^{-11}$ at $b\simeq10.5$. [All seven trials](../../collection/Imprint/seed.txt) independently test the energy difference (3), the quadratic formula, both signs of the input perturbation and two grid resolutions. The nonlinear experiment is a numerical check of the initial constraints. It does not test a production mechanism.

## What stays free

Smooth profiles can differ in angular shape, amplitude, scale and correlations and still have the same total record. Constant $L=1$ gives no disturbance at all. Thus constraint compatibility cannot by itself select a nonzero primordial spectrum in this class. A dynamical origin needs a reason for the choice of $L$, along with its velocity and stress history. The [plasma comparison](Plasma.md) uses the usual adiabatic growing solution. Its velocities and radiation multipoles are not implied by a zero-momentum initial slice.
