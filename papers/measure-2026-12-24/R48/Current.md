# A material clock powered by the density around it

**R48 · Local field equations and a classical ambiguity**  
[Main result](README.md) · [Quantum reduction](Pairs.md) · [Exact certificate](history.py) · [Output](history-results.txt)

A battery of four switches was the most exposed assumption in the previous construction. Here the angle advances as matter flows and its speed falls as the matter dilutes. The same law gives the energy that sources the geometry. We can make the memory sensitive to expansion history, then ask whether its observed motion determines the underlying energy law.

## 1. What is assumed

Use $c=\hbar=1$, signature $-+++$, and an Einstein term $`K\int\sqrt{-g}(R-2\Lambda)\,d^4x`$ with $K>0$. Spatial flatness will later be a special solution chosen for the calculation. No spatial distance enters the matter response. Let $J^\mu$ be a future timelike current density of weight one. Put

```math
 n=\sqrt{-g_{\mu\nu}J^\mu J^\nu}/\sqrt{-g},\qquad
 J^\mu=\sqrt{-g}\,n u^\mu,\qquad u^2=-1.
```

A normalized internal two-component amplitude $\xi$, a material projector $P=|1\rangle\langle1|$, and a real potential $\ell$ define

```math
 x=\xi^\dagger P\xi,\quad B_\mu=\frac i2(\xi^\dagger\partial_\mu\xi-\partial_\mu\xi^\dagger\,\xi),\quad
 S_m=\int d^4x\,\{J^\mu(\partial_\mu\ell+B_\mu)-\sqrt{-g}\,\rho(n,x)\}.
```

The current construction follows the variational approach to fluids in [Brown (1993)](https://arxiv.org/abs/gr-qc/9304026). Here we supply a specific internal degree of freedom and restrict the flows. No claim of a general fluid representation is needed. Phase changes $\xi\mapsto e^{i\chi}\xi$ shift $B$ by $-d\chi$ and are absorbed by $\ell\mapsto\ell+\chi$. An internal reference for relative phases is a separate physical requirement.

Variation of $\ell$ gives $\partial_\mu J^\mu=0$. Vary the normalized ray tangentially, integrating by parts with that conservation law. Up to a real term along $\xi$, the result is
$$
 i u^\mu\partial_\mu \xi=(\rho_x/n)P\xi .
$$
Consequently $u^\mu\partial_\mu x=0$. Current variation gives $\partial_\mu\ell+B_\mu=-\rho_n u_\mu$ since $\partial n/\partial J^\mu=-u_\mu/\sqrt{-g}$. Holding the density $J$ fixed, $\partial n/\partial g^{\mu\nu}=n(g_{\mu\nu}+u_\mu u_\nu)/2$. The metric variation therefore yields
$$
 T_{\mu\nu}=(\rho+p)u_\mu u_\nu+p g_{\mu\nu},\qquad p=n\rho_n-\rho .
$$
These formulas include the internal energy in the stress. In a homogeneous solution the remaining potential is obtained by integrating the time component of the current equation. Smooth, timelike flow and a choice of preparation are assumed throughout. The classical ray describes a relative phase. The statistical interpretation of a spin reading is added below.

## 2. A family with exactly the same balanced clock

Choose an inverse time $H_0>0$, $\Lambda=3H_0^2$ and a density scale $`n_*=KH_0`$. Write $`z=n/n_*`$ and $d=x-1/2$. Define a one-parameter material law

```math
 f_\lambda=\rho/(6KH_0^2)=2z+2xz^2+\lambda d^2\,\frac{z^4}{(1+z)^2},\qquad 0\le\lambda\le1.
```

The first two terms amount to rest energy $12H_0 n$ and a positive density interaction $12n^2 x/K$. The third changes the response to a change of composition. Its coefficient and density dependence were chosen to give a sharp control. The scales and the form of this law are inputs. Einstein gravity, quantum amplitudes, an initial state and the Born rule also enter. None is being inferred from finite memory here.

All these fluids have positive energy and $0\le p\le\rho$. At advected $x$ the sound speed squared is $z f_{zz}/f_z$. Indeed $f_z>0$, $f_{zz}\ge0$, and

```math
 f_z-z f_{zz}=2-\lambda d^2\,2z^3(z+4)/(1+z)^4>0.
```

For the last inequality use $|d|\le1/2$, $z/(1+z)<1$ and $(z+4)/(1+z)\le4$. The correction has second derivative $2z^2(z^2+4z+6)/(1+z)^4$ before its coefficient. Integrating $0\le dp/d\rho<1$ from zero proves the pressure bounds. This checks the adiabatic sound mode. The [convexity test](Convex/README.md) shows how the conclusion changes when composition can redistribute. A general nonlinear stability or quantized causality theorem does not follow.

On a flat expanding FLRW solution start at $`n=n_*`$ with $V=V_i$. Then $z=V_i/V$, $\dot z=-3Hz$, $h=H/H_0=\sqrt{1+f_\lambda}$. For the initial ray $(|0\rangle+|1\rangle)/\sqrt2$, $x=1/2$. In every member of the family,
$$
 h=1+z,\qquad \rho_x/n=12H_0z,\qquad
 \theta(z_f)=4\log\frac{2}{1+z_f}.
$$
The ray becomes $(|0\rangle+e^{-i\theta}|1\rangle)/\sqrt2$. The change from $z_f$ to infinite dilution is at most $4z_f$ radians. The $-X$ population is $(1-\cos\theta)/2$, with $X$ interchanging the material basis states. This is an asymptotically stable phase against further dilution in the ideal law. A durable classical copy, protection against noise, and the operation that reads the phase have yet to be supplied. No part of the local evolution calls for the volume of the torus.

## 3. Can the record distinguish growth from simply waiting?

Yes, when another component changes the history. Use the same balanced material in two worlds. In units of $H_0$ specify the inverse expansion

```math
 w_\pm(z)=1/h_\pm(z)=\frac{1}{2(1+z)}\ \pm\ \epsilon z\,g(z),\qquad
 \epsilon=1/4000,\quad g=t(1-t^2)^2,\quad t=4z-3
```

on $1/2\le z\le1$ and take $g=0$ elsewhere. Both $g$ and its first derivative join continuously. The extra fluid has density in the same units $G=w^{-2}-(1+z)^2$ and pressure $zG'-G$. This separately satisfies energy conservation. $G$ is strictly increasing, so pressure is a single-valued function of its density along the interval. Two different extra equations of state are allowed. The [rational check](history.py) proves $G,G',2G-zG',G'',G'-zG''>0$ on each perturbed segment by expanding the numerators in a Bernstein basis. The basis is nonnegative and sums to one. Outside that segment $G=3(1+z)^2$ and the same inequalities follow directly. The extra component has negative pressure below half density and leaves $H$ approaching $2H_0$ at infinite dilution. At the joins use one-sided derivatives for the sound speeds.

Between the same two densities the elapsed time is $`\int_{1/2}^1 w\,dz/(3H_0 z)`$. The difference vanishes since $`\int g\,dz=0`$ there. Both endpoint rates, their first time derivatives and the total expansion also match. Yet the spin phase is $`4\int w\,dz`$ and $`\int zg\,dz=1/105`$. Thus
$$
 \theta_+-\theta_-=8\epsilon/105=1/52500\ \text{radians}.
$$
Sending the two materials through the same subsequent dilution leaves this offset intact. The final limiting populations are about 0.40827619 and 0.40826683. The small separation is an existence proof. One phase measures only one weighted integral modulo $2\pi$. It cannot determine a full history. The [reflected-order experiment](Signal/README.md) is a different method, with much larger contrast and a prescribed background.

## 4. What measurement would fix the extra law?

A single balanced trajectory cannot distinguish any $\lambda$ in this family, even with exact continuous access to its stress and ray. A second preparation can. At fixed measured $z>0$ with every other source fixed, use $x=1/2\pm b$ and $1/2$, $`0<b\le1/2`$. The centered difference gives
$$
 \lambda=\frac{h_+^2-2h_c^2+h_-^2}{2b^2}\frac{(1+z)^2}{z^4}.
$$
Errors of at most $\eta$ in each squared rate give an error at most $2\eta(1+z)^2/(b^2z^4)$. Dilution rapidly erases this opportunity. This is a comparison of prepared solutions in the model. Controlling the composition of a whole cosmological source has no established laboratory protocol.

There is also a structural way to select $\lambda=0$. If at fixed $n$ the cost of a uniform composition must equal the weighted mean of the costs of pure subvolumes at the same $n$, then $\rho(n,x)=(1-x)\rho(n,0)+x\rho(n,1)$. Our quadratic term violates that equality for every interior $x$ when $\lambda>0$. Combining material can change interactions. The mixing premise adds physics. The [quantum calculation](Pairs.md) shows another route to this missing second derivative.
