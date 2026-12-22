[All studies](../../ORDER.md) · [Original source](../../collection/Imprint/Bath.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# The energy of the signal changes the early history

[Guide](README.md) · [Original continuation](../Origin/Basin.md) · [Plasma control](Plasma.md) · [Code](../../collection/Imprint/bath.py) · [Output](../../collection/Imprint/bath.txt)

**The photons we use to see the early universe carry enough energy to change the mathematical answer.** In the trial physical conversion, the photon contribution to $H^2$ alone is 1.85 times the entire fitted matter term at $1+z=10600$. If we include it with ordinary redshifting, the same periodic scalar cannot drive an earlier sustained acceleration on the interval of the assumptions below. The alternative past of [Basin](../Origin/Basin.md) belongs to the radiation-free model.

## 1. What is measured and what is added

Use [Fixsen's temperature determination](https://arxiv.org/abs/0911.1955) $T_0=2.72548\pm0.00057$ K and ordinary photon thermodynamics. The present mass equivalent density and physical density are
$$
 \rho_{\gamma0}=\frac{\pi^2(k_BT_0)^4}{15\hbar^3 c^5}
 \simeq4.645\cdot10^{-31}\ {\rm kg/m^3},\qquad
 \omega_\gamma=\frac{8\pi G\rho_{\gamma0}}{3H_{100}^2}\simeq2.4729\cdot10^{-5}.
$$
Here $H_{100}=100$ km/s/Mpc and $L=c/H_{100}=2997.92458$ Mpc. Use ruler length $d$ in Mpc, $R_\gamma=\omega_\gamma(d/L)^2$. The optional relativistic component is $R=R_\gamma[1+(7/8)(4/11)^{4/3}N_{\rm eff}]$, with [standard effective count 3.044](https://arxiv.org/abs/2012.02726) and the simplifying assumption of massless neutrinos. We impose this redshifting history and Einstein coupling. Today's temperature alone does not prove the content at arbitrarily early times.

Keep the closed marker configuration and coupling of [Repair](../Return-Field/Repair.md). Let $M_\alpha=C-C_b>0$, $`0\le C_b<C`$ and use $e=(v^2+m^2\sin^2\alpha)/2$, $\alpha_o=0$, $v_o=\sqrt{3 M_\alpha}$, $m=10^{11}$, $y=a_0/a$. Add a homogeneous pressureless component $C_b y^3$ and radiation $R y^4$. Then
$$
 H^2=A+\tfrac23e+C_b y^3+R y^4,\qquad
 \dot H=-v^2-\tfrac32 C_b y^3-2R y^4,\qquad \dot e=-3Hv^2.
$$
Separating out baryons avoids counting them twice. The source of the photons, baryons, neutrinos and their interactions has not been derived. These are explicit new physical inputs. The volume clock $y$ still works. The old phase-only expression for $H$ no longer does. One may add independently calibrated readings of the new components to the local clock.

## 2. No accelerated interval above the old starting surface

Assume $A=0.00080594$, $0.00033\le C\le0.00035$, $4.9\cdot10^{-8}\le R\le1.3\cdot10^{-7}$. These radiation bounds enclose the photon-only and massless-neutrino examples from 135 to 160 Mpc. The following argument does not resolve individual turns.

Write $u=2e/3$. On $1\le y\le y_1=2\cdot10^6$, temporarily suppose $u\le2M_\alpha y^3$. Then $H/m<0.015$, $|\dot H|\le3H^2$ and the field stays in its initial well. The exact correction $B=e+3H\alpha v/2$ in [Repair §3](../Return-Field/Repair.md) gives
$$
 |B/e-1|\le2.36H/m,\qquad
 |d\log(B/y^3)/d\log y|\le8H/m.
$$
Integrating the bound $`H\le\sqrt A+\sqrt{2C}\,y^{3/2}+\sqrt R\,y^2`$ gives $\int (H/m)d\log y<0.008$. Thus $`0.9<u/(M_\alpha y^3)<1.12`$ throughout by continuity. On the shorter interval ending at $Y=10600$ we have $H/m<5\cdot10^{-7}$ and the relative error is below $0.00005$.

To test acceleration use
$$
 \ddot a/a=A+(m^2\sin^2\alpha-2v^2)/3-C_b y^3/2-R y^4.
$$

* From $Y$ to $y_1$, $`A+u\le A+1.12 C y^3<R y^4`$.
* From $y_1$ to $10 y_1$, $du/d\log y=2v^2\le6u$. Hence $`u/(R y^4)\le[1.12 C/(R y_1)]\,(y/y_1)^2<0.41`$. The constant $A$ fits easily in the margin.
* Above $10 y_1$, even $`A+m^2/3<R y^4`$.

Consequently $\ddot a<0$ for **every** $y\ge Y$ while this law holds. Neither a different turn count nor a neighbouring value of $C$ within the stated interval changes it. Moreover $`H\ge\sqrt R\,y^2`$ bounds the elapsed proper time to larger $y$ by $`1/(2\sqrt R\,y^2)`$ and the remaining comoving light distance by $`1/(\sqrt R\,y)`$ in rulers. Extrapolation to infinite $y$ is only a mathematical limit. Reheating, conversion of species or an earlier epoch outside the assumed equations is not covered.

## 3. Enough time for light, too little for this acoustic ruler

Assume a tightly coupled photon and baryon fluid before a chosen drag epoch $y_d$. Take $\omega_b=0.02237$ as a conventional input from [Planck Table 2](https://arxiv.org/pdf/1807.06209), $C_b=\omega_b(d/L)^2$. In this fluid $\delta\rho_b/\rho_b=(3/4)\delta\rho_\gamma/\rho_\gamma$. Dividing the pressure perturbation by the total energy perturbation yields the standard [sound speed](https://iopscience.iop.org/article/10.1086/305424) $c_s=[3(1+F/y)]^{-1/2}$ with $F=3\omega_b/(4\omega_\gamma)$.

Put $x=1/y$. In the smooth matter approximation the causal acoustic distance in rulers is

```math
 s(y_s,y_d)=\int_{1/y_s}^{1/y_d}\!
 \frac{dx}{\sqrt{3(1+Fx)}\sqrt{R+Cx+A x^4}}.
```

Omit the sound factor for light. At $d=147$ Mpc with standard radiation, from $10600$ to $1060$ light covers 1.6741, sound **0.84467**. With photons alone sound reaches 0.93307. Using the lower expansion envelope of §2 and upper endpoint sums in the decreasing integrand gives an acoustic upper estimate **0.97275** over the entire coefficient range above. Thus this particular starting epoch is too late. The older causal result for an adjustable-speed signal remains valid for its original contents.

Allowing the smooth model to continue to $x=0$ gives 1.00210 for the standard case. The proxy integral is strictly decreasing in $d$ at fixed $C,\omega_b,N_{\rm eff},y_d$, since $R$ grows as $d^2$. Its root for unit distance is 147.615 Mpc with $y_d=1060$. The early tail above $2\cdot10^6$ of either model is below $`1/(\sqrt{3R}\,2\cdot10^6)`$ if the acoustic law persists. The full proxy root is not an exact solution for the oscillating field. [Plasma](Plasma.md) replaces the chosen drag time by a standard numerical recombination calculation.

Run `python bath.py` for rational envelope checks, distance quadrature, ruler variations and the earlier 13-row DESI comparison. The acoustic integration and fitted values use floating point.
