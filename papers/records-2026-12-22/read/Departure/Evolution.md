[All studies](../../ORDER.md) · [Original source](../../collection/Departure/Evolution.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# One pattern, two epochs

[Guide](README.md) · [Starting geometry](../Imprint/Seed.md) · [Angular equations](../Imprint/Angular.md) · [Early limit](Memory.md) · [Projection](Projection.md) · [Test on the sky](Sky.md)

**Question.** If the excess material in a labelled cell partly changes its physical volume, what does an observer subsequently see in galaxy motion and radiation? We evolve both with one specification of the initial perturbations. The conventional growing transfer is held back as a comparison.

## 1. Scope and units

Use a round space with the gravitating material coordinates of [Repair](../Return-Field/Repair.md). Their background gradient energy cancels the curvature term in the expansion law at the chosen coupling. Curvature remains in the spectrum of spatial frequencies, free propagation, the response to shear and the radial projection. This is a specified relativistic model with additional fields. A finite observer alone has not selected the action or the spatial topology.

Take [the second calibration](../Imprint/Plasma.md) and $y=1+z$. Lengths are in rulers of $d=147.76460497$ Mpc, with light speed one. With $A=0.00080594$, $C=0.00033987793462$, $w=10^{-7}$ and $L=2997.92458$ Mpc, put

```math
 B=0.02237(d/L)^2,\quad C_c=C-B,\quad
 G=2.4729027417213614\cdot10^{-5}(d/L)^2,\quad
 N=G(7/8)(4/11)^{4/3}\,3.044,\quad R=G+N .
```

Here $G,N$ denote photon and free relativistic densities. A prime is a derivative in comoving light travel distance $\eta$ increasing to the future, $x=-\log y$, $x'=H_c$,
$$
 H_c^2=A/y^2+Cy+Ry^2,\qquad b^2=w n(n+2),\quad n\ge2 .
$$
The matter consists of pressureless cold material and baryons with negligible thermal pressure but photon drag. This cold-fluid assumption matters. [Phase](Phase.md) establishes only a conditional comparison in part of the domain. In particular its error bound does not cover starts above 10,600, frequencies above 30 or feedback between different solutions. We have not replaced the whole history by a proven solution of the fast scalar equations.

## 2. The initial state has no adjustable velocity

At $y=Y$, put a common perturbation of material number and radiation entropy per marker cell on a slice of constant expansion. The unit response has $\zeta_L=\delta L/3=1$ as a linear transfer convention. This is a derivative at zero amplitude. For $J=3CY+4RY^2$, set
$$
 m=\frac{2b^2}{2b^2+3J},\qquad P=m-1,\qquad
 \delta_c=\delta_b=3m,\qquad g_0=\nu_0=m .
$$
All velocities, higher moments, polarization, marker perturbation $r$ and its derivative vanish. Then $g_0-P=1$ and $2b^2 P+3Jm=0$. There is no selection of a preferred $Y$ in this construction. The nonlinear constraint allows the uniform solution too. [Memory](Memory.md) discusses which of the initial transients decay in an idealized early regime.

## 3. Evolution in the adjusted variables

Use the potentials $P,F$, densities and velocities after the marker subtraction of [Angular](../Imprint/Angular.md). Write $g_j,\nu_j$ for normalized temperature coefficients $(-1)^jX_j$ of photons and neutrinos. Use an internal electric polarization coefficient $E_j$ for $j\ge2$. In inverse rulers define
$$
 \lambda_j^2=b^2+(1-j^2)w,\quad d_j=j\lambda_j/\sqrt{4j^2-1},\quad
 e_j=\sqrt{j^2-4}\lambda_j/\sqrt{4j^2-1}\quad(j\ge2\text{ for } e_j).
$$
The streaming chains vanish at $n+1$. Put $V_g=\sqrt3 g_1$, $V_\nu=\sqrt3\nu_1$, $q$ the positive opacity per ruler, and
$$
 M=\tfrac32y(C_c V_c+B V_b)+2y^2(GV_g+NV_\nu),\quad
 \pi=\frac{8 y^2(Gg_2+N\nu_2)}{5d_1d_2}.
$$
Then [the implementation](../../collection/Departure/evolve.py) evolves
$$
 F=P-(1-3w/b^2)\pi,\quad P'=M/b-H_c F,\qquad
 r''+2H_c r'+b^2r=-w\pi .
$$
The pressureless densities have $`\delta'_i=3P'-bV_i`$ and

```math
 V'_c=-H_c V_c+bF,\qquad
 V'_b=-H_c V_b+bF+\frac{4Gy}{3B}q(V_g-V_b).
```

The independently checked energy constraint is
$$
 b^2 P+\tfrac32 y(C_c\delta_c+B\delta_b)+6y^2(Gg_0+N\nu_0)+3H_c M/b=0 .
$$
For either massless chain $X$ start with $X_j'=d_j X_{j-1}-d_{j+1}X_{j+1}$, omitting the first term at zero. Add $P'$ at zero, $d_1 F$ at one, and $D=3d_1d_2 r'/b^2$ at two. Polarization streams with $e_j$. For $\Pi=(g_2-\sqrt6 E_2)/10$, the photon collisions add
$$
 q[-g_j+g_0\delta_{j0}+(V_b/\sqrt3)\delta_{j1}+\Pi\delta_{j2}],
 \qquad q[-E_j-\sqrt6\Pi\delta_{j2}]
$$
to intensity and polarization respectively. The drag terms cancel in total momentum. The local time and velocity adjustment is common to photons and baryons. It leaves the velocity difference, shear, polarization and linear collision operator in this form. Neutrinos stream without collisions. The standard parts use [Ma and Bertschinger](https://arxiv.org/abs/astro-ph/9506072) and [Hu, Seljak, White and Zaldarriaga](https://arxiv.org/abs/astro-ph/9709066).

The [opacity generator](../../collection/Departure/opacity.py) imports the conventional recombination and reionization history from [CAMB](https://camb.info/) for the fixed background. No CAMB perturbation history is fed to these equations. The conventional spectrum and fitted background parameters remain major external inputs.

## 4. From those same trajectories to the two observations

At $y=1.61$ take the comoving matter contrast and the velocity divergences
$$
 \Delta=\frac{C_c\delta_c+B\delta_b+3H_c(C_cV_c+BV_b)/b}{C},\qquad
 u_i=-bV_i/H_c .
$$
[Motion](../../collection/Departure/motion.py) gives [the eight-node power predictions](../../collection/Departure/motion.txt). [Test](Test.md) constructs galaxy multipoles and compares the regional BOSS summaries. [Accuracy](Accuracy.md) checks the effects of the finite hierarchy, rounding and curvature switch.

For light reaching us today, shift the photon monopole by $F$ to absorb the lapse dipole into streaming. At the receiver the shifts affect only the monopole and dipole. Put $`t(\eta)=\int_\eta^{\eta_0}q\,d\eta`$. Removing attenuation from the free-streaming solution gives the four source weights
$$
 e^{-t} d\eta\left(P'+F'+q(g_0+F),\quad qV_b/\sqrt3,\quad q\Pi+D,\quad \sqrt6 q\Pi\right).
$$
The observable E has the opposite sign to the internal polarization convention. The first three terms propagate through the scalar monopole, dipole and quadrupole columns, the fourth through the electric quadrupole column. [Projection](Projection.md) derives their radial kernels. [The source integrator](../../collection/Departure/sources.py) differentiates $F$ with the evolution equations. It uses optical depth to today but retains emission only from $2000\ge y\ge180$ in the main run. This gives an approximation to primary, unlensed temperature and polarization at angular orders 90 through 989. Late redshift effects, late scattering into the beam and gravitational lensing are absent. We make no low-order prediction here.

## 5. What is numerical

Solve in $x$ with LSODA to $y=1500$, then DOP853. [The two numerical paths](../../collection/Departure/horizon.py) share the same low moments and use distinct resolutions. The main sky run uses angular order 28, relative tolerance $2\cdot10^{-7}$ and a cubic interpolant of the source weights on 397 nodes $b=0.4,0.5,\ldots,40$. The top half of each angular hierarchy has cubic damping rising to $b$ to absorb outgoing structure. This is an approximation to its low moments. The high angular orders observed today come from the radial kernels, never from identifying the truncated hierarchy with today's sky.

The time panels use the coordinate $2(\sqrt{R+C/y}-\sqrt R)/C$, the conformal time without $A$, and restore the exact Jacobian. Six Gauss points per panel of width at most 0.15 give 210 source times. Optical depth and distance use a separate fine log grid. The second calculation uses order 36, relative tolerance $10^{-7}$, 456 times, eight Gauss points, a panel width at most 0.125, $y$ down to 120 and $b$ up to 45. Both interpolate source functions in frequency before applying the rapidly oscillating radial kernels. [The resulting differences](../../collection/Departure/certificate.txt) are diagnostics. Neither arbitrary numerical errors nor changes of physical assumptions are bounded by them.
