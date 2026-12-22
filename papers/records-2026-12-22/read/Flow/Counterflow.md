[All studies](../../ORDER.md) · [Original source](../../collection/Flow/Counterflow.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Can the species move while the total flux vanishes?

[Guide](README.md) · [Resting seed](../Imprint/Seed.md) · [Angular conventions](../Imprint/Angular.md) · [Transfer basis](../../collection/Flow/basis.py) · [Checks](../../collection/Flow/counterflow.py) · [Output](../../collection/Flow/counterflow.txt)

**Yes. Every smooth linear compensated velocity pattern of a tightly coupled plasma, cold dust and massless free radiation is tangent to exact gravitational initial data.** Even the individual fluxes can be arbitrarily large in the parametrization below. Their sum vanishes pointwise. The labelled particle numbers and radiation entropies can stay fixed. At fixed volume the expansion must increase relative to the resting data with those labels. Prescribing its old value as well would forbid any such motion.

There are two qualifications. A common velocity needs spatial variation in the expansion if we retain shear-free geometry and resting markers. Replacing cold dust by the actual periodic scalar also changes the answer. There is a local construction for scalar flows, a factor of two at a phase crossing, and a finite bound on the size of a coherent flow in one potential well.

These are results about preparation on one slice. They say which inputs to a transfer calculation can satisfy the constraints. Their probability and origin require other information.

## 1. What is fixed

Use the model and sign convention of [Seed](../Imprint/Seed.md). The spatial metric is $h=a^2\psi^4\gamma$ on the round unit three-sphere, the marker map is the identity, its normal derivative vanishes and $`K^i{}_j=H_L\delta^i_j`$ with $H_L>0$ spatially constant. Write $\langle\ \rangle$ for normalized round volume average and impose $\langle\psi^6\rangle=1$. Spatial velocities and fluxes below are orthonormal components for $h$. We identify these with unit-sphere vectors by the conformal isometry of tangent spaces, so a vector of length one for $\gamma$ represents a physical unit vector after division by $a\psi^2$.

Use energy and flux in the units contributing to $H^2$, or $2/3$ times the stress units of [Angular](../Imprint/Angular.md). Let $M_p,M_c,R_p,R_n>0$ be homogeneous contributions at this epoch, including powers of $y=1+z$. The subscripts $p,c,n$ refer respectively to the photon and baryon plasma, cold dust and massless free radiation. Plasma baryons are pressureless and share the photon velocity. In this note $R_c=M_n=0$. Put

$$
 M=M_p+M_c,\quad R=R_p+R_n,\quad D_0=M+R,\quad
 W_i=M_i+4R_i/3,\quad W=\sum_i W_i,\quad J=3W .
$$

Give each component a smooth positive label loading $L_i$ with $\langle L_i\rangle=1$ and write $g_i=L_i/\psi^6$. A common $L_i$ recovers the label choice in Seed. The density of conserved number or entropy measured through the slice, divided by its homogeneous value, is $g_i$. For a moving gas its rest density in these units is $g_i/\Gamma_i$, where $\Gamma_i=(1-|\mathbf v_i|^2)^{-1/2}$. This distinction fixes the kinetic cost. The particles and entropy in each label cell are held fixed in the comparison of preparations. Individual species can later move across those cells.

For $i=p,c$ the perfect-fluid stress gives the normal energy and spatial flux

$$
 E_i=M_i g_i\Gamma_i+
 \frac{R_i g_i^{4/3}}3(4\Gamma_i^{2/3}-\Gamma_i^{-4/3}),\qquad
 \mathbf j_i=
 \left(M_i g_i\Gamma_i+\frac43 R_i g_i^{4/3}\Gamma_i^{2/3}\right)\mathbf v_i .
 \tag{1}
$$

Indeed the rest dust term is proportional to number density, the rest radiation energy to entropy density to the $4/3$ power, and the normal energy is $(\rho+p)\Gamma^2-p$.

## 2. Free radiation can carry an independent quadrupole

Choose any smooth positive angular temperature factor $\Theta(x,e)$ for unit directions $e$ in the normal frame. Normalize the direction average $\overline{\Theta^3}=1$ at each point. For example take an occupation function $1/(\exp(E_{\rm particle}/T)+1)$ at temperature $T=T_0 g_n^{1/3}\Theta$, with the homogeneous normalization absorbed into $R_n$. The number and entropy integrals scale as $T^3$ by rescaling the momentum in each direction, while the energy scales as $T^4$. Thus

$$
 E_n=R_n g_n^{4/3}\overline{\Theta^4},\qquad
 \mathbf j_n=R_n g_n^{4/3}\overline{e\Theta^4}.
 \tag{2}
$$

This is a positive massless distribution on the initial mass shell. Free streaming afterwards need not preserve isotropy in a moving frame. No massive neutrino evolution, decoupling history or arbitrary spectral distortion is inferred.

There is a sharp minimum energy at specified angular flux $\mathbf b=\overline{e\Theta^4}$. For every $|\mathbf v|<1$, Hölder's inequality gives

$$
 1\le\left(\overline{(1-\mathbf v\cdot e)\Theta^4}\right)^{3/4}
       \left(\overline{(1-\mathbf v\cdot e)^{-3}}\right)^{1/4},
 \qquad \overline{\Theta^4}\ge\mathbf v\cdot\mathbf b+\Gamma^{-4/3}.
$$

The last average in parentheses equals $\Gamma^4$ by integration over the direction cosine. The maximum lower bound occurs at $\mathbf b=\tfrac43\Gamma^{2/3}\mathbf v$, a unique solution for every finite $\mathbf b$. Equality holds there for the normalized boost $\Theta=\Gamma^{-4/3}/(1-\mathbf v\cdot e)$, as follows by differentiating the same angular integral. Its energy and flux reproduce (1) with $M_n=0$. This justifies the boost as the least costly member of (2) at fixed flux.

## 3. Exact compensation and a unique geometry

Specify smooth tangent fields $\mathbf P_i$ with $\sum_i\mathbf P_i=0$ and require $\mathbf j_i=\psi^{-8}\mathbf P_i$. For free radiation either choose the boost for the specified $\mathbf P_n$, or choose $\Theta$ first and set $\mathbf P_n=R_n L_n^{4/3}\overline{e\Theta^4}$. The remaining two fields can always compensate this sum. In (1) solve

$$
 \mathbf P_i=
 \left(M_iL_i\psi^2\Gamma_i+\tfrac43R_i L_i^{4/3}\Gamma_i^{2/3}\right)\mathbf v_i .
 \tag{3}
$$

At each $\psi>0$ the radial flux strictly increases from zero to infinity as speed increases from zero to one. The inverse is smooth, including at zero, since the transverse and radial derivatives are positive. Thus compensation is exact and all speeds are subluminal. The prescribed quantities here are the rescaled fluxes. Holding the three velocities exactly linear in a finite parameter would generally violate compensation at higher order.

The momentum constraint is now satisfied. With $D=H_L^2-A$ and $A=\Lambda/3$, cancellation of the marker term against the undifferentiated round curvature gives

$$
 -4a^{-2}\Delta_\gamma\psi+3D\psi^5=3\psi^5\sum_i E_i .
 \tag{4}
$$

For fixed data each term on the right is strictly decreasing in $\psi$. For (1), the two prefactors are proportional to $\psi^{-1}$ and $\psi^{-3}$ after multiplication by $\psi^5$. Their factors depending on $\Gamma_i$ increase with speed, and (3) makes speed nonincreasing with $\psi$. Equation (2) has just the second power $\psi^{-3}$.

For each $D>0$, move the right side to the left. The reaction is strictly increasing from negative infinity to positive infinity with a unique pointwise zero. The minimum and maximum of these root values bracket the solution by constants. As in [Seed §2](../Imprint/Seed.md), choose $B$ larger than the largest reaction derivative in this interval. Iterate the inverse of $-4a^{-2}\Delta_\gamma+B$ on $B\psi$ minus the reaction, starting from the lower bracket. Positivity and monotonicity keep the iterates ordered and bounded. Elliptic estimates with bounded right side give compactness in $C^1$, and the limit bootstraps to smoothness. The maximum principle gives uniqueness and strict decrease of $\psi$ as $D$ increases. The linearized operator has positive zeroth-order term, hence the solution depends smoothly on $D$ and smooth families of inputs. Both brackets diverge as $D$ tends to zero and tend to zero as $D$ diverges, uniformly by compactness. There is exactly one $D$ giving the required volume. Integration excludes $D\le0$.

At any fixed $\psi$ a moving state has at least the resting energy with the same labels. For (2) this also follows from $\overline{\Theta^4}\ge1$ with strict inequality for any nonconstant angular temperature. If equality fails anywhere, comparison at fixed $D$ gives a strictly larger solution $\psi$ everywhere. The volume condition therefore requires a strictly larger $D$. The same comparison shows that at fixed rescaled fluxes the normalized neutrino boost minimizes $D$ over (2). These are finite-amplitude statements. Neither says that a change of the label pattern itself has positive cost.

For example let $X=(-x_2,x_1,-x_4,x_3)$ at $x\in S^3\subset\mathbb R^4$. It is a smooth unit tangent field everywhere. Set $L_i=1$, $\mathbf P_p=\epsilon W_p X$, $\mathbf P_c=-\epsilon W_c X/2$, and compensate with the radiation boost. Then $\psi=1$ exactly, since all normal energies are constant. At $\epsilon=0.5$ the three signed speeds in [the example](../../collection/Flow/counterflow.txt) are $0.46066,-0.24254,-0.56879$ and $(D-D_0)/D_0=0.16408$. The expansion can start shear-free even though the spatial stress is anisotropic. This construction supplies no reason for the shear to stay zero.

## 4. Which linear inputs survive, and at what cost?

Let $L_i=1+\epsilon f_i$ with $\langle f_i\rangle=0$. Write $\psi=1+\epsilon p+O(\epsilon^2)$. Let $\mathbf u_i$ be desired first-order velocities with $\sum_i W_i\mathbf u_i=0$ pointwise. For the free species define a temperature perturbation

$$
 \chi=e\cdot\mathbf u_n+Z,\qquad
 \overline Z=0,\qquad\overline{eZ}=0,\qquad
 \Theta=\frac{1+\epsilon\chi}{\overline{(1+\epsilon\chi)^3}^{1/3}} .
$$

This is positive for sufficiently small $|\epsilon|$ for each smooth input. It gives $\mathbf P_n=\epsilon W_n\mathbf u_n+O(\epsilon^2)$. Set $\mathbf P_c=\epsilon W_c\mathbf u_c$ and $\mathbf P_p=-\mathbf P_n-\mathbf P_c$. Equation (3) now has precisely the desired derivatives. This proves the tangent claim, including arbitrary smooth higher angular moments at first order in this temperature model. One can keep every $L_i$ unchanged when varying only the velocities.

Since $\langle p\rangle=0$, the averaged first variation of (4) gives $D'=0$ at $\epsilon=0$. The local equation is

$$
 (-4a^{-2}\Delta_\gamma+6J)p=\sum_i 3W_i f_i,\qquad
 d_i=f_i-6p .
 \tag{5}
$$

Here $d_i$ is the first variation of $g_i$. The shifts of the expansion start at order $\epsilon^2$. Multiplying (4) by $\psi$ and averaging gives

$$
 D-D_0=\left\langle\psi^6\sum_i E_i\right\rangle-D_0
          -\tfrac43 a^{-2}\langle|\nabla_\gamma\psi|^2\rangle.
$$

The integrals of $\psi^6(g_i-1)$ vanish exactly. In (1) the kinetic coefficients are $M_i/2$ and $2R_i/3$ times speed squared. In (2), $\overline{\Theta^4}=1+2\epsilon^2\overline{\chi^2}+O(\epsilon^3)$ and $\overline{\chi^2}=|\mathbf u_n|^2/3+\overline{Z^2}$. Consequently

$$
 \boxed{\displaystyle
 \lim_{\epsilon\to0}\frac{D-D_0}{\epsilon^2}=
 \left\langle
 \tfrac29(R_p d_p^2+R_n d_n^2)
 +\tfrac12\sum_i W_i|\mathbf u_i|^2+2R_n\overline{Z^2}
 -\tfrac43 a^{-2}|\nabla_\gamma p|^2
 \right\rangle .}
 \tag{6}
$$

In particular two independent compensated velocity directions remain when all label records and linear scalar geometry are fixed. For any specified plasma minus cold velocity, the least kinetic cost density is

$$
 \frac{W_pW_c}{2(W_p+W_c)}|\mathbf u_p-\mathbf u_c|^2 .
$$

Indeed the excess is $\tfrac12 W_n W|\mathbf u_n|^2/(W_p+W_c)$ by compensation. The minimum occurs with the free species at rest. With [Departure's calibration](../../collection/Departure/evolve.py) at $y=10600$, the coefficient divided by $D_0$ is **0.0765602**. An independent angular pattern can also cost energy without changing linear density or flux. For $\chi=(e\cdot X)^2-1/3$ and zero velocities the excess angular fourth moment has coefficient $2\overline{\chi^2}=8/45$.

## 5. The common velocity column

A nonzero common velocity gives nonzero total flux. Under §1 it is excluded. There is a local completion of this additional scalar input if $`K^i{}_j=H(x)\delta^i_j`$ is retained while its trace may vary. This section states the modified condition explicitly.

With the positive expansion convention, the momentum constraint reads $`-2\,dH=-3\mathbf j_{\rm total}^{\flat_h}`$, consistent with [Initial §1](../Structure/Initial.md). In orthonormal components require

$$
 \sum_i\mathbf j_i=\frac{2}{3a\psi^2}\nabla_\gamma H .
$$

Choose $H(x)=H_0(\epsilon)+\epsilon h_1(x)$, $\langle h_1\rangle=0$. Set the plasma flux to the required total minus the two others and invert (1) as before. In (4) put $D(x)=H(x)^2-A$. Local existence follows by the implicit function theorem. At $\epsilon=0$, $\psi=1$, $H_0=H_{\rm bg}=\sqrt{A+D_0}$, the derivative in $(\psi,H_0)$ of the equation and volume constraint is

$$
 (p,h_0)\mapsto
 \left((-4a^{-2}\Delta_\gamma+6J)p+6H_{\rm bg}h_0,\ 6\langle p\rangle\right).
$$

This is invertible from $C^{2,\beta}\times\mathbb R$ to $C^{0,\beta}\times\mathbb R$ for $0<\beta<1$. The volume fixes the constant part of $p$, the averaged equation fixes $h_0$ and the positive elliptic operator inverts the mean-zero part. The flux inversion is smooth and kinetic energy has vanishing first velocity derivative at rest. Thus smooth data have a smooth nearby solution by elliptic regularity.

For a unit rms real harmonic $Y_n$ let $k=\sqrt{n(n+2)}/a=by$ and use first-order physical velocities $-(v+v_i)\nabla_\gamma Y_n/\sqrt{n(n+2)}$. Set

$$
 f_i=3(\mathrm{ad}+e_i)Y_n,\qquad
 \sum_i W_i e_i=\sum_i W_i v_i=0,\qquad h_1=-\frac{Jv}{2k}Y_n .
$$

Then (5) has the additional source $-6H_{\rm bg}h_1$. The spatial potential $P$ in $\psi=1-\epsilon P Y_n/2+O(\epsilon^2)$ is exactly

$$
 P=-\frac{3J(\mathrm{ad}+H_{\rm bg}v/k)}{2k^2+3J}.
$$

Dividing $3W_i$ and $J$ by $y^2$, and $H_{\rm bg}$ by $y$, gives the weights and expansion used for [the seven transfer columns](../../collection/Flow/basis.py). The individual initial densities are $d_i=3(\mathrm{ad}+e_i+P)$ in number or entropy units, so the thermal monopoles are $d_i/3$. The code uses the positive odd-moment convention with free dipole $(v+v_n)/\sqrt3$. The quadrupole column uses $Z=qE_2$ with $\langle\overline{E_2^2}\rangle=1$ in [Angular §3](../Imprint/Angular.md). It can affect the lapse through shear stress without changing this initial spatial potential. For the squared physical-volume mean expansion, $\langle\psi^6H\rangle^2$, subtract $\langle h_1^2\rangle$ from the right side of (6), since the integrated constraint controls the mean of the square. The [numerical table](../../collection/Flow/counterflow.txt) reports this convention and uses the modified geometry only for the common velocity. Unit columns are derivatives at zero amplitude. Unit-sized velocities or temperatures need not themselves be admissible.

## 6. Replacing cold dust by the periodic phase

The [periodic scalar](../Return-Field/Repair.md) has no assumed conserved particle number. For this section alone fix its local oscillator energy, excluding spatial gradients, by $z^2+m^2\sin^2\alpha=3M_c g_c$ where $z$ is the normal derivative of $\alpha$. This is a preparation rule. The other species retain their number and entropy constraints. The scalar normal energy and flux in the units of (1) are

```math
 E_\alpha=M_c g_c+\tfrac13|\nabla_h\alpha|^2,\qquad
 \mathbf j_\alpha=-\tfrac23 z\,\nabla_h\alpha .
```

Choose a homogeneous $`\alpha_*`$ with $`z_*=\sqrt{3M_c-m^2\sin^2\alpha_*}>0`$, set $`\alpha=\alpha_*+\epsilon Q(x)`$ and choose the positive square root for $z$. Solve the plasma flux from compensation with $\mathbf j_\alpha,\mathbf j_n$. For each fixed smooth $Q$ the radicand is positive near the background, and the extra gradient energy is quadratic. The implicit function argument in §5 therefore applies, including $h_1=0$ for uniform expansion. It realizes the instantaneous equivalent dust velocity

```math
 \mathbf u_c^{\rm tot}=-\frac{2z_*}{3M_c a}\nabla_\gamma Q .
```

This includes all smooth scalar velocity potentials at first order. Vortical directions such as the example in §3 are excluded from this single-field tangent space. At a turn $`z_*=0`$ the first-order scalar flux vanishes. In (6) replace the cold kinetic contribution by

```math
 \frac{|\nabla_\gamma Q|^2}{3a^2}
 =\frac{M_c}{4f}|\mathbf u_c^{\rm tot}|^2,\qquad f=\frac{z_*^2}{3M_c}.
```

### Matching a cold evolution takes another condition

Let $Q$ now denote the amplitude of one harmonic. Write $`s=m\sin\alpha_*`$, $`\omega=m\cos\alpha_*>0`$, $J_\alpha=3M_c$, $\eta=H_{\rm bg}/\omega$, $`G=z_*s/J_\alpha`$. The initial marker displacement and velocity vanish. The dimensionless cold velocity potential inferred from the **instantaneous** flux is $`V_c=2H_{\rm bg}z_* Q/J_\alpha`$. The first-order raw fractional energy is $d_c$. The regular variables of [Phase §§1–3](../Departure/Phase.md) satisfy

$$
 \Delta=d_c+3V_c,\qquad
 L_{\rm ph}=\frac{\Delta}{1+3G\eta},\qquad
 2fV+G\eta L_{\rm ph}=V_c .
 \tag{7}
$$

These follow by substituting $`2(z_*\delta z+s\omega Q)=J_\alpha d_c`$ in the regular phase formulas. Thus the zero crossing used for the resting seed gives **$V=V_c/2$** when a counterflow is added. Initial flux matching and matching the slowly responding phase delay are different conditions. At $f=1/2$ the kinetic coefficient equals the dust value and $|V-V_c|=\eta|L_{\rm ph}|/2$. Selecting that background phase is extra input. The exact calibration, the response estimates for a common driving history and stability of a coupled evolution are distinct issues.

### A finite obstruction even for a gradient

Along a proper-length path with unit tangent $T$ define $u=\mathbf j_\alpha\cdot T/(M_cg_c)$. If $u>0$ on an open segment, $z$ cannot vanish there and $\alpha$ is monotone on the segment. Suppose $`0<g_{\min}\le g_c\le g_{\max}`$ and $`\sqrt{3M_cg_{\max}}<m`$. Continuity confines $\alpha$ to one well. Since $|z|\le\sqrt{3M_cg_c}$,

```math
 \int u\,dl\ \le\
 \frac{4\arcsin(\sqrt{3M_cg_{\max}}/m)}{\sqrt{3M_cg_{\min}}}.
```

For constant $g_c$ along the path set $x=\sqrt{3M_cg_c}/m$. Substitution $s_1=\sin\alpha/x$ in the one-well integral gives the sharper bound

```math
 \int u\,dl
 \le\frac{2}{m}\int_{-1}^1\frac{\sqrt{1-s_1^2}}{\sqrt{1-x^2s_1^2}}\,ds_1
 \le\frac{\pi}{m\sqrt{1-x^2}} .
```

For a single strictly positive half-wave $u=u_{\max}\sin(kl)$ of proper length $\pi/k$, this requires $u_{\max}\le\pi k/(2m\sqrt{1-x^2})$. With $g_c=1$, $m=10^{11}$, $k=5\times10600$ and the same calibration, the upper bound is **$8.33\times10^{-7}$** in light-speed units. This is a local path test for a prescribed profile. An arbitrary harmonic need not be a sine in proper distance, and a flux with many interior zeros or a coarse average over rapid oscillations need not obey the single-lobe test. The bound explains why a tangent-space construction by itself cannot guarantee practical finite amplitudes at very large mass.

## Replay and scope

Run `python counterflow.py` with assertions enabled. The standard-library script inverts the finite fluxes at five amplitudes, checks the boost equality and angular energy expansion, reproduces the seven linear constraint columns and their quadratic costs, and checks (7) and the path bounds. It uses rational identities and 65-digit decimal arithmetic. The general existence proofs are analytical. The examples neither evolve the nonlinear data nor show that a cosmological mechanism chooses these preparations.
