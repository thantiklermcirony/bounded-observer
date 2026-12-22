[All studies](../../ORDER.md) · [Original source](../../collection/Inside-Forecast/Carrier.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Where the register can live

[Guide](README.md) · [Earlier forecast](../Whole/Argument.md) · [Derivative law](../Return-Field/Dynamics.md) · [Original phase](../Return-Field/Repair.md)

**Question.** Can we vary a record while keeping the measured oscillator's initial state fixed, then let one autonomous law evolve both? The previous homogeneous solution has no independent moving register in its three spatial labels. A larger comparison field provides one. Its stress enters the same gravitational equation as the signal.

## 1. Why the original labels cannot update

Use signature $(-+++)$, $\tau_d=\mathrm{Tr}/d$ and a round expanding metric $ds^2=-dt^2+a^2\gamma$ with $\gamma$ the unit three-sphere metric. For $U=e^{i\alpha(t)}S(t,x)\in U(2)$ write $B_\mu=-iS^\dagger\partial_\mu S$ with $S\in SU(2)$. The normalized kinetic form splits as $d\alpha^2+\tau_2(B^2)$. The determinant potential depends only on $\alpha$.

The mixed Einstein equation with comoving additional matter gives $\tau_2(B_0B_i)=0$ for each spatial index. Wherever the three spatial labels have full rank, the $B_i$ span the traceless Hermitian matrices. Thus $B_0=0$, even at a reversal of $\alpha$. The labels can retain a static setting but cannot write a changing answer. Once the oscillator pair $(\alpha,\dot\alpha)$, geometry, labels and bath are specified, there is no further register in that solution. This obstruction uses homogeneity of the central phase, full spatial rank and zero compensating momentum flux. Inhomogeneous fields are outside its scope.

## 2. Two matched blocks

Use a single $U(4)$ field with current $A_\mu=-iU^\dagger\partial_\mu U$ and Lagrangian per metric volume
$$
 K(\mathcal R-2\Lambda)-\frac{\kappa}{2}g^{\mu\nu}\tau_4(A_\mu A_\nu)
 -V(U)+\mathcal L_{\rm bath}.
$$
Keep $\kappa/(2K)=2$. Identify the unit sphere with $SU(2)$ by its identity map $S(x)$. Take
$$
 U=\mathrm{diag}\big(e^{i(\alpha+q)}S,e^{i(\alpha-q)}S\big),
 \qquad \alpha=\alpha(t),\quad q=q(t).
$$
The mean of the two block trace squares is exactly $d\alpha^2+dq^2+d\Omega_3^2$. Indeed the mixed central terms cancel between blocks, $`\mathrm{Tr}\, B=0`$ and $\tau_2(B^2)=d\Omega_3^2$. This keeps the original marker normalization and gives each phase kinetic coefficient $\kappa/2$. Seek the time-independent potential on the operating region
$$
 V/\kappa=\tfrac12m^2\sin^2\alpha+\beta^2 W(q/\beta),\qquad \beta>0 .
$$

**A global potential with the correct force.** Denote the diagonal two-by-two blocks of a general $U$ by $P,Q$, and set
$$
 r=\tau_2(PQ^\dagger),\qquad z=(\det P)\overline r .
$$
On the specified configurations $r=e^{2iq}$ and $z=e^{2i\alpha}$. Choose a smooth function $F$ on the circle with $F(e^{2iq})=W(q/\beta)$ on the operating arc. An interval in $q$ of length strictly less than $\pi$ suffices if $W$ is smooth on a neighborhood of its scaled closure. Extend with a smooth cutoff into a constant outside a slightly larger arc. This explicitly restricts the device's range. Alternately a smooth $\pi$-periodic law in $q$ works globally.

For a smooth cutoff $0\le\chi\le1$ equal to one near 1 and zero near 0 and a constant $`F_*`$, take

```math
 V(U)/\kappa=\frac{m^2}{4}(1-\mathrm{Re}\,z)+
 \beta^2\big[\chi(|r|^2) F(r/|r|)+(1-\chi(|r|^2))F_*\big].
```

Set the first term inside the brackets to zero near $r=0$. The expression is smooth and bounded below on the compact group. For nonnegative $W$ the extension can be chosen nonnegative since $|z|\le1$. A constant energy shift would affect gravity and must be counted.

To check the full equations vary $U$ by $\delta U=iU L$ for any Hermitian $L$. At block diagonal $U$, put $l_j=\tau_2(L_{jj})$. Then $\delta r=ir(l_1-l_2)$ and $\delta z=iz(l_1+l_2)$. Off-diagonal and traceless variations give zero force. Only the two central directions enter the potential gradient. The current divergence also lies in those directions because the sphere identity is harmonic, $\nabla_\gamma^i B_i=0$, and the two blocks have identical spatial currents. For instance the invariant coframe is dual to Killing fields of the round metric and their divergences vanish. Thus equations for discarded components are satisfied. This checks a solution of the full field equations without adding a constraint force to keep the blocks aligned.

## 3. Count the apparatus in gravity

Write $H=\dot a/a$, $y=a_0/a$ and let $B y^3+R y^4$ denote the same prescribed homogeneous baryon and radiation contributions to $H^2$ as in [the earlier calculation](../Whole/Argument.md). On the operating arc,
$$
 \ddot\alpha+3H\dot\alpha+m^2\sin\alpha\cos\alpha=0,\qquad
 \ddot q+3H\dot q+\beta W'(q/\beta)=0.
$$
Define $e_\alpha=(\dot\alpha^2+m^2\sin^2\alpha)/2$ and $e_q=\dot q^2/2+\beta^2W(q/\beta)$. The field density is $\kappa(e_\alpha+e_q+3/(2a^2))$ with zero momentum flux. The marker term cancels the closed-space curvature term at the chosen coupling. Consequently
$$
 H^2=\Lambda/3+\tfrac23(e_\alpha+e_q)+B y^3+R y^4,\qquad
 \dot y=-Hy,\qquad
 \dot H=-\dot\alpha^2-\dot q^2-\tfrac32 B y^3-2R y^4.
$$
Each constituent obeys $\dot e_\alpha=-3H\dot\alpha^2$ or $\dot e_q=-3H\dot q^2$. In the scaled coordinate $x=q/\beta$ the register obeys $\ddot x+3H\dot x+W'(x)=0$ and contributes $e_q=\beta^2(\dot x^2/2+W(x))$. Its response to the outside history comes through $H$. Its reaction enters that same $H$. No time-dependent controller switches the source or supplies a compensating stress. Changing the register's initial energy requires changing the initial expansion rate or compensating elsewhere. Equal-energy interventions can keep that rate fixed.

## 4. What has been added

The four channels, privileged block split, relative phase calibration, shape of $W$, prepared state and alignment of the spatial maps are physical inputs. Inversion symmetry requires a compatible even extension if imposed. The determinant of the full matrix is $e^{4i\alpha}$ and carries no $q$ information. This construction retains the [quadratic derivative cost](../Return-Field/Composition.md) while relaxing determinant-only calibration of rest energy. Its potential has no derivatives, so the metric principal cone and derivative-of-lapse term are unchanged. The [earlier recorder's variable kinetic geometry](../Return-Field/Metric.md) has not been imported.

A dynamical register can now be perturbed independently of the source coordinate. This does not guarantee error correction or access to arbitrary forecasts. The register is homogeneous, and its physical assembly, stability to general perturbations and localized readout remain open.

