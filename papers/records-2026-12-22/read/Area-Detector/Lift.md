[All studies](../../ORDER.md) · [Original source](../../collection/Area-Detector/Lift.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# A four-dimensional realization and a failed alternative

[Chapter guide](README.md) · [Reduced detector](Room.md) · [Exact checks](../../collection/Area-Detector/lift.py) · [Output](../../collection/Area-Detector/lift.txt) · [Earlier area reduction](../Local-Clock/Geometry.md)

**Result.** On the classical sector there is an explicit lift to four-dimensional Einstein gravity with positive scalar and three-form energy. The full equations have a causal initial-value formulation even for perturbations breaking the symmetry. The receiver variables are local, with no absolute electromagnetic potential to read. The construction needs paired fields and a calibrated metric. In the ordinary Einstein metric the clock and reference fields cost energy and change proper time. We give that cost explicitly.

There is an obstruction to doing this more directly. In a natural class of actions with two winding scalar marks and canonical base waves, strict positive stiffness for the marks along the room and the original light cone are incompatible. Section 6 retains the failed model. The successful lift is a different physical assumption. Neither result proves a quantum theory of all four-dimensional degrees of freedom.

## 1. The positive-energy theory

Write $\mathcal K>0$ for the gravitational coefficient called $K$ in [Room](Room.md). Use the area conventions of [chapter 21](../Local-Clock/Geometry.md), signature $(-,+,+,+)$, and normalize by the common transverse coordinate volume. Denote the ordinary Einstein metric by $\bar g$. Use a scalar $\chi$, a positive constant $k$, and for every index $I$ a real scalar $S_I$ and an independent two-form potential $C_I$ with three-form field strength $H_I=dC_I$. The action density divided by $\sqrt{-\bar g}$ is

```math
 \mathcal K{\cal R}_{\bar g} -\frac{k}{2}|d\chi|^2
 -\frac14\sum_I\left[e^{-\chi}|dS_I|^2+e^\chi |H_I|^2\right],
 \qquad |H|^2=H_{\mu\nu\rho}H^{\mu\nu\rho}/3! .
```

All contractions here use $\bar g$. Scalar and form kinetic terms have positive coefficients. To see the sign for the forms, work locally on an oriented patch. The field equation says $`e^\chi\bar *H=d\psi`$ for a local scalar potential $\psi$. The Bianchi identity gives $\bar\nabla_\mu(e^{-\chi}\bar\nabla^\mu\psi)=0$. The form stress is
$$
 \frac{e^{-\chi}}{2}\left(\psi_\mu\psi_\nu-\tfrac12\bar g_{\mu\nu}|d\psi|^2\right).
$$
This follows by contracting the two alternating tensors in the stress, or by decomposing $H$ into spatial and mixed components. Substituting a dual directly back into the original kinetic Lagrangian without the dualization boundary term would give the wrong sign. Each of these stresses satisfies the classical dominant energy condition because $2|\dot\psi||\nabla\psi|\le\dot\psi^2+|\nabla\psi|^2$ in every orthonormal frame. The same applies to $S_I,\chi$. The local proof does not require a global dual potential.

In wave coordinates the Ricci equations have principal operator $\bar g^{\mu\nu}\partial_\mu\partial_\nu$ acting on each metric component. The scalar equations, including the local duals, have the same operator after division by their positive coefficients. Every coupling in the sources uses at most first derivatives. Thus on the regular branch this is an ordinary quasilinear wave system with the Einstein constraints and form equations imposed initially. The contracted Bianchi identity propagates the gauge constraints. The dual gradients agree on overlaps by uniqueness, up to the orientation sign of the dual and constant shifts of its potential. This gives local existence, uniqueness up to gauge, continuous dependence for smooth constraint-satisfying data and the causal domain of dependence of $\bar g$. For the underlying Cauchy theory see [Choquet-Bruhat on Einsteinian spacetimes](https://academic.oup.com/book/56195/chapter/443488559). On a compact regular time interval sufficiently close smooth data stay close by iteration of the local result. This is a finite-interval stability statement, with no claim about all future perturbations.

## 2. Why a free wave appears

On the covering space write

```math
 \bar g=\bar\gamma_{ab}dx^a dx^b+R(dy^2+dz^2),\qquad
 C_I=c_I(t,x)\,dy\wedge dz .
```

Use the even fields under $(x,y,z)\mapsto(-x,y+\pi,z)$ for the glide quotient. The displayed tensors descend. The form divergence equations can be written directly without a global orientation. Reduction gives the following two-dimensional density divided by $\sqrt{-\bar\gamma}$, with derivatives contracted using $\bar\gamma$,

```math
 \mathcal K\left(R{\cal R}_{\bar\gamma}+\frac{|dR|^2}{2R}\right)
 -\frac k2 R|d\chi|^2
 -\frac14\sum_I\left[R e^{-\chi}|dS_I|^2+
                 \frac{e^\chi}{R}|dc_I|^2\right].
```

In particular the inverse area in the last term is essential. Two inverse transverse metric components contribute $R^{-2}$ while the volume contributes $R$. The remaining form equations vanish because all coefficients are orbit invariant. The scalar and three-form stresses have no mixed base and orbit entries. Their transverse stresses are isotropic since the only transverse form used is the area form. The unused shear equation is consequently satisfied at zero shear.

All kinetic terms have zero base trace, so $\Box_{\bar\gamma}R=0$. Choose the increasing area branch. Then impose
$$
 \chi=\log R,\qquad c_I=S_I .
$$
The equations of both members of every pair become $\Box_{\bar\gamma} S_I=0$. The $\chi$ equation is

```math
 k\,\bar\nabla_a(R\bar\nabla^a\chi)
 +\tfrac14\sum_I\left[R e^{-\chi}|dS_I|^2-
                 e^\chi |dc_I|^2/R\right]=0 .
```

The sum vanishes pair by pair and the first term is $k\Box_{\bar\gamma}R$. This cancellation keeps the clock calibration consistent in an inhomogeneous wave. Using just the scalar part would generally drive $\chi$ away from $\log R$.

Use three pairs with $S_I=Y,Z,Q$ and take $Q=qR$, $q>0$. The last condition solves the free equation. Additional free pairs can be included. The reduced action on this branch becomes

```math
 \mathcal K\left(R{\cal R}_{\bar\gamma}+\frac{|dR|^2}{2R}\right)
 -\frac12\left[\left(k/R+q^2\right)|dR|^2+|dY|^2+|dZ|^2\right].
```

This substitution is consistent at the level of the field equations. The trace equation is unchanged. On that equation the eliminated $\chi$ and $Q$ equations hold, and the differences of the paired equations vanish identically. Thus the remaining area variation adds only equations already satisfied. In particular no negative-energy sector is used to cancel the clock force.

## 3. Which metric do the clocks use?

Define
$$
 W(R)=1+R/6,\quad h(R)=W'/W=1/(6+R),\quad F=Z/W,\quad
 D=\frac{h(R)Z^2+k\log R+q^2 R}{2\mathcal K}-D_0,
 \qquad \bar\gamma=e^D\gamma .
$$
The constant $D_0$ is a calibration of the overall base normalization. Under this change $`\sqrt{-\bar\gamma}R{\cal R}_{\bar\gamma}`$ supplies an additional $`\sqrt{-\gamma}\,\nabla R\cdot\nabla D`$ after integration by parts, with the same gravitational multiplier $\mathcal K$. All two-dimensional scalar kinetic densities are conformally invariant. Affineness of $W$ gives the exact identity
$$
 \tfrac12|dZ|^2=\tfrac12 W^2|dF|^2+
       dR\cdot d\left(\tfrac12 W W' F^2\right).
$$
The first term in $\mathcal K D$ is $W W' F^2/2$. The other two variable terms account for the clock and the reference. Hence the resulting density divided by $\sqrt{-\gamma}$ is exactly

```math
 \mathcal K\left(R{\cal R}_{\gamma}+\frac{|dR|^2}{2R}\right)
      -\tfrac12\left[|dY|^2+W^2|dF|^2\right].
```

There is no additional condition fixing the shape or sign of the wave. The factor $1/6$ itself is an input. The argument works for any positive affine $W$ on a prescribed area interval.

Here is an independent check through the constraints. Put $R=t$, $\bar\gamma=e^{2\bar\sigma}(-dt^2+dx^2)$. Use
$$
 E_0=(Y_t^2+Y_x^2+Z_t^2+Z_x^2)/2,\qquad
 J_0=Y_tY_x+Z_tZ_x .
$$
The ordinary Einstein constraints give
$$
 \bar\sigma_t=\frac{E_0+k/(2t)+q^2/2}{2\mathcal K}-1/(4t),
 \qquad \bar\sigma_x=J_0/(2\mathcal K) .
$$
Evenness supplies the zero integral of $J_0$ on the circle. In $\sigma=\bar\sigma-D/2$, the energy in the first equation replaces $Z_t$ by $Z_t-hZ$ and the momentum in the second replaces $Z_t$ by $Z_t-hZ$ as well. Differentiating the two reference contributions in $D$ cancels the corresponding source terms. The square in the wave energy uses $h'=-h^2$. These are precisely the weighted $F$ constraints.

The ordinary proper time of an observer at fixed spatial coordinates is $d\bar\tau=e^{\sigma+D/2}dt$. The time of the calibrated base metric is $d\tau=e^\sigma dt$. They agree up to a **variable** factor $e^{D/2}$. Timing by the scalar reading $e^\chi$ avoids this ambiguity. Both signs of a simultaneous reversal of $Y,Z$ give identical $D$, stresses and proper times. An apparatus made of ordinary matter minimally coupled to $\bar g$ would follow $\bar g$ proper time. The equations here do not justify discarding the reference energy in that frame.


## 4. A local reconstruction away from symmetry

The area clock, $Z$ and $Y$ are ordinary scalar readings. To extract the base plane use the three-form of the reference pair. In any candidate metric $b$ on the branch with timelike $d\chi$, form

```math
 K_{\mu\nu}=b^{\rho\lambda}\chi_\lambda (H_Q)_{\rho\mu\nu},
 \quad N=K_{\mu\nu}K^{\mu\nu}/2,\qquad
 P_{\mu\nu}=K_{\mu\rho}K_\nu{}^\rho/N ,
```

raising indices here with $b$ and requiring $N>0$. The two-form $K$ lies in the spatial three-plane perpendicular to $d\chi$. A nonzero two-form in three Euclidean dimensions has one nonzero skew block. It follows that $P$ is the induced metric on that block, a rank-two orthogonal projector after raising one index. In the symmetric solution $K_{yz}=q|dR|^2/R\ne0$ and $P=R(dy^2+dz^2)$.

Use the same $D$ with $e^\chi$ in place of $R$. Set
$$
 \bar g=e^D(g-P)+P .
$$
Computing $P$ either from $g$ or $\bar g$ gives the same covariant tensor. The vector dual to $d\chi$ scales by $e^{-D}$, so $K$ scales by $e^{-D}$. The metric used for the remaining contractions on its two-plane is unchanged. Numerator and denominator of $P$ therefore scale alike. Thus $g=e^{-D}(\bar g-P)+P$ is a smooth local inverse even when the data break symmetry. It uses only field strengths and first derivatives, with no gauge potential readout. Away from the symmetric branch $e^\chi$ is a clock variable and need not be the area of any orbit.

This is a derivative-dependent change of metric variable. There is a simple way to avoid interpreting its higher derivatives as new freely specifiable initial data. Vary the action first in $g$ at fixed matter fields. The pointwise metric Jacobian is invertible, so the result enforces the original Einstein equation. Varying the matter fields adds the adjoint linearization of the metric map times that Einstein equation. It vanishes when the latter holds. This verifies equivalence for smooth solutions on the regular branch, in agreement with the general transformation analysis of [Takahashi and collaborators](https://arxiv.org/abs/1702.01849). Use the original wave formulation for evolution and reconstruct the calibrated metric locally. Reconstruction can cost one derivative of the matter fields. There is no claim of a well-posed unconstrained higher-order system with arbitrary extra data.

For any vector $v$,
$$
 \bar g(v,v)=e^D g(v,v)+(1-e^D)P(v,v).
$$
On a prescribed compact classical collar choose $D_0$ strictly above the supremum of $(h Z^2+k\log R+q^2R)/(2\mathcal K)$ over the allowed preparations. This is one fixed normalization for that bounded family. For instance on $1\le R\le5$, $|Z|\le M$, it suffices to take $\mathcal K D_0>M^2/14+(k/2)\log 5+5q^2/2$. Then $D<0$ with a margin, so all original causal directions are causal for $g$ too. Continuous dependence preserves this strict sign and the projector's regularity for sufficiently close smooth data on the collar. In the base plane the cones always coincide. If $D>0$, an original null ray with a transverse component is spacelike according to $g$. The cone comparison depends essentially on calibration. No bounded $D_0$ guarantees it on unbounded field ranges. The ordinary physical metric $\bar g$ itself needs no such restriction. Positive matter energy here refers to that metric. The calibrated description includes a nonminimal gravitational coupling away from the sector.

**Cost for the chapter's classical launch.** Take $k=q=1$, $\mathcal K=10^6$, $D_0=1/5000$. For the nonnegative even profile in [Room §3](Room.md), the integration interval in the classical d'Alembert formula has length at most 8, less than two full periods. Hence $|Z|\le 2G/\sqrt2=32\sqrt2$ on both sign histories. The above margin gives $-1/5000\le D<0$. At fixed spatial labels the two proper time rates then differ by less than one part in ten thousand relative to the calibrated rate. The clock and reference add $\pi(1/(2t)+1/2)\le\pi$ to the integrated ordinary area-time energy, against 3072 for the signal at launch. The pulse formulas use finite regularity. The smooth stability theorem can be applied to smooth even profiles of the same mass and support, which preserve the displayed rate bound. These estimates concern classical means. Vacuum fluctuations are outside this bound.

## 5. Time extent and the quantum boundary

For smooth paired even data, the free waves extend to every $t\ge1$. The integrated constraints and $J_{0,t}=E_{0,x}$ reconstruct the ordinary metric throughout. In fact both conformal factors $\omega=\bar\sigma,\sigma$ obey
$$
 \omega_t-|\omega_x|\ge-1/(4t)
$$
by the sum-of-squares energy and momentum formulas. For a future causal geodesic of the corresponding metric $e^{2\omega}(-dt^2+dx^2)+t(dy^2+dz^2)$, put $p=dt/dr>0$ with $r$ affine and $v=dx/dt$. The geodesic equation gives
$$
 \frac{d\log p}{dt}=-\omega_t(1+v^2)-2\omega_xv
       -\frac{e^{-2\omega}}2\left[(dy/dt)^2+(dz/dt)^2\right]
 \le\frac{1+v^2}{4t}\le\frac1{2t}.
$$
On any bounded time interval the right side of the equality is also bounded below by smoothness, compactness and the causal cone. Thus a geodesic cannot end at finite $t$ and $p\le C\sqrt t$ gives infinite future affine length. The argument lifts to the smooth cover of the quotient. This future completeness applies to the exact symmetric branch. The preceding finite-collar cone comparison and perturbation result have smaller scopes.

**Why the construction is still classical.** At $R=t$ the symplectic potential of one pair is $`(S_t\,\delta S+c_t\,\delta c)/2`$ integrated over the circle. Its restriction to the diagonal is the ordinary free potential $`S_t\,\delta S`$. Quantizing after this restriction gives the single field used in the reduced experiment. In the unconstrained pair, however, the field difference and the difference of its two canonical momenta have equal-time commutator $2i\hbar$ times the spatial delta distribution. Requiring both differences to vanish sharply is impossible for nonzero test functions. Also $\chi=\log R$ was imposed classically. The lift therefore does not place the reduced quantum state inside a normalizable full quantum state obeying the same sharp identities. Controlling relative fluctuations and their reaction on the clock is a further physical question.

## 6. Why a simpler winding action can fail

The following obstruction applies to a **specified class** of minimally coupled first-derivative scalar actions. Take two marks $\Theta^i$ with spacelike Gram matrix $B_{ij}=d\Theta^i\cdot d\Theta^j$ and $s=\sqrt{\det B}$. Consider

```math
 {\cal L}=-\tfrac12\sum_A A_A(s)|d\Phi_A|^2
 +\tfrac12\sum_{ABij}\Lambda_{AB}\sqrt{A_A A_B}
 (d\Theta^i\cdot d\Phi_A)(B^{-1})_{ij}(d\Theta^j\cdot d\Phi_B)
 +{\cal L}_{\rm sh}.
```

The coefficients $A_A$ are positive. The symmetric matrix $\Lambda$ may depend smoothly on the background invariants. The shear term is at least quadratic in the traceless part of $B$. There is no independent rest energy for the marks. The two desired coefficients are $A_Y=s$, $A_F=s(1+1/(6s))^2$, since $s=1/R$ on the symmetric sector. The orthogonal projection prescription is $\Lambda=I$. This ansatz is broad enough to include additional scalar waves with separate weights and transverse gradient corrections. It does not cover all conceivable support materials.

Freeze coefficients in an orthonormal frame where $`d\Theta^1=\sqrt s\,dy`$, $`d\Theta^2=\sqrt s\,dz`$ and the waves have base gradients only. Write

```math
 m_A=\sqrt{A_A}\,\partial_x\Phi_A,\quad n_A=\sqrt{A_A}\,\partial_t\Phi_A,\quad
 \alpha=\mathrm{diag}(s A_A'/A_A),\quad
 M=m^t\alpha m,\quad N=n^t\alpha n,\quad B_0=(M-N)/2 .
```

Take a perturbation $`\delta\Theta^1=\sqrt s\,\pi`$, $\delta\Theta^2=0$, $\delta\Phi_A=\phi_A/\sqrt{A_A}$ with covector $(-\omega,1,u,0)$. Define $d_\omega=m+\omega n$. The corresponding principal quadratic form is

```math
 (\omega^2-1-u^2)|\phi|^2+u^2\phi^t\Lambda\phi
 +2u\pi\,\phi^t(\Lambda-\alpha)d_\omega
 +\pi^2[B_0(\omega^2-1)+d_\omega^t\Lambda d_\omega+O(u^2)] .
```

Indeed $s_{\rm pert}/s=1+\pi_y+(\pi_x^2-\pi_t^2)/2+O(|d\pi|^3)$ on these perturbations. The first variation of the mixed gradient, in normalized units, is $u\phi+d_\omega\pi$. The shear and second derivatives of the weights only affect the $O(u^2)$ coefficient for the pure mark. The stiffness for a longitudinal static mark gradient is
$$
 H=B_0-m^t\Lambda m .
$$

Assume strictly positive kinetic matrix in this frame and no characteristic faster than the metric cone. The full principal quadratic form must be positive semidefinite on both metric-null sheets. A negative value there would imply a zero eigenvalue at larger $|\omega|$ by continuity and positivity at large frequency. In particular this applies to the displayed subspace. On $\omega=\pm\sqrt{1+u^2}$ set $\pi=1$, $\phi=(2m-d_\omega)/u$. The scalar wave term vanishes identically. Averaging the two signs and sending $u$ to zero now gives the necessary inequality
$$
 0\le4m^t\Lambda m-4M+2M+2N=-4H.
$$
The growing test amplitude is harmless for a homogeneous quadratic form, since it can always be normalized. **Strict positive longitudinal stiffness is impossible under those hypotheses.** Equality supplies no such control either. For example, when all matter gradients vanish this action has no mark kinetic term at all. This is an obstruction to a strictly positive quadratic perturbation energy with that light cone, rather than a theorem excluding all constrained or degenerate matter systems.

For a concrete local check take only the $Y$ gradient with $m=1,n=0,\alpha=1$. The projection choice $\Lambda=1$ gives the longitudinal equation $\omega^2=-1$ at $u=0$. At arbitrarily high wave number its growth rate scales with that wave number. Changing to $\Lambda=1/4$ restores positive longitudinal stiffness. Give the shear term the value $`-(\mathrm{tr}\,B/(2s)-1)/4`$. At $u=1$ the determinant in the two perturbed fields is
$$
 (\omega^2-7/4)(\omega^2-1)/2-9/16
   =(\omega^2-5/2)(\omega^2-1/4)/2 .
$$
The faster squared speed is $5/4$ because the spatial covector has squared length two. This example has the other mark decoupled by reflection symmetry. Thus positive stress on the symmetric solution alone would miss both failures.

[The calculation](../../collection/Area-Detector/lift.py) checks the two action identities, the calibrated constraints, local projector inversion, both failed dispersion tests and the near-null obstruction using rational arithmetic. It does not numerically evolve the full Einstein system.

