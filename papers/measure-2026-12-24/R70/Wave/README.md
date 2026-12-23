# A pulse, a material clock and the geometry they produce

**R70 · Daniel John Murray · Bounded Observer programme**  
[Overview](../README.md) · [Finite reading](../Window/README.md) · [Clock test](../Clock/README.md) · [Calculation](check.py) · [Results](results.txt) · [Lean](Wave.lean) · [Compiler](Lean-log.txt)

A contact interaction between separated objects in [R69](../../R69/Contact/README.md) raised a locality problem. Here a field carries a classical message across a finite distance. We solve for a spatially varying metric including the carrier and the clock material. At a marked point a pointer acquires an orientation only when the pulse arrives. This changes the physical system. It does not yet implement the earlier two-body quantum gate.

## An explicit branch of Einstein matter

Use $8\pi G=c=1$, signature $-+++$, and fix the initial area scale as the time unit. Let $x$ have period $2\pi$ and the symmetry directions $y,z$ be periodic with coordinate area $\mathcal A$. Restrict to

$$
ds^2=e^{2\sigma(t,x)}(-dt^2+dx^2)+t(dy^2+dz^2),\qquad t\ge1.
$$

The coordinate $t$ measures the transverse area factor. Restrict the signal $\theta$ to maps into a circle with zero spatial winding, so it has a periodic real lift, unique up to a constant whole turn. Use scalar radius $r=1/4096$ for the examples. Introduce a material scalar $T$, an auxiliary current $j^\mu$, and an internal orientation with canonical pair $(\varphi,p)$. The action has integrand $\sqrt{-g}(R/2+\mathcal L)$, with

$$
\mathcal L=\tfrac12 j^\mu j_\mu+
j^\mu\left[\partial_\mu T+
p\left(\partial_\mu\varphi-\tfrac14 w(T)\partial_\mu\theta\right)\right]
-\tfrac{r^2}{2}(\nabla\theta)^2 .
$$

Vary before choosing initial conditions. The $\varphi$ equation transports $p j^\mu$ with zero divergence. Start at $p=0$ everywhere and take the balanced solution where it stays zero. Variation of $p$ still enforces the orientation equation. On this branch the current is $j=-\nabla T$, both scalars satisfy the massless wave equation and $\nabla_\mu j^\mu=0$. In particular the term containing $w'(T)$ in the clock equation vanishes.

Choose $T=\log t$. The current has $j^t=e^{-2\sigma}/t$ and zero spatial components. It is future timelike with density $n=e^{-\sigma}/t$ and conserved total number $2\pi\mathcal A$. Eliminating the current gives clock Lagrangian $-(\nabla T)^2/2$ and equal positive rest energy density and pressure $n^2/2$. The apparatus thus includes gravitating material. The calibrated direction, the switching function and the stress-free orientation on this branch are idealizations. No stability claim is made for perturbations of $p$.

Trace reversal gives $R_{\mu\nu}=T_{,\mu}T_{,\nu}+r^2\theta_{,\mu}\theta_{,\nu}$. The only potentially nonzero components are

$$
R_{tt}=\sigma_{xx}-\sigma_{tt}+\sigma_t/t+1/(2t^2),\quad
R_{xx}=\sigma_{tt}-\sigma_{xx}+\sigma_t/t,\quad R_{tx}=\sigma_x/t.
$$

The following equations solve them all.

```math
\theta_{tt}+t^{-1}\theta_t=\theta_{xx},\qquad
\sigma_t=\frac1{4t}+\frac{r^2t}2(\theta_t^2+\theta_x^2),\qquad
\sigma_x=r^2t\,\theta_t\theta_x,\qquad
\varphi_t=\tfrac14 w(\log t)\theta_t .
```

The wave equation makes the two derivatives of $\sigma$ compatible. A periodic $\sigma$ requires zero integrated momentum $`\int t\theta_t\theta_x\,dx=0`$, conserved by that equation. For zero velocity choose $\sigma(1,x)=0$. For velocity proportional to the initial displacement integrate the spatial constraint on the first slice. At the receiver $\sigma$ grows at least as $\tfrac14\log t$ above its initial value, hence proper time $\int e^\sigma dt$ is unbounded. Smooth periodic data have finite energy on each finite slice. The calculation checks all 16 curvature components from the metric.

The field equation belongs to the familiar areal-time wave family. Related work treats [inhomogeneous matter in polarized Gowdy models](https://arxiv.org/abs/1301.6795) and [time-rescaled fields](https://doi.org/10.1103/PhysRevD.73.084020). The questions here concern a material record and the information available to one station.

## A bit that gravity alone misses

Use $\theta(1,x)=sF(x)$, $\theta_t(1,x)=0$ and $s=\pm1$ with

```math
F(x)=\frac{64\pi}5\cos^6(x-\pi)\,\mathbf1_{[\pi/2,3\pi/2]}(x).
```

This profile is $C^5$ and has mean $2\pi$. The two signs give identical stress everywhere and hence identical geometry for matched metric normalization. At $x=0$ the field is initially zero. For $e=(\theta_t^2+\theta_x^2)/2$ we have $e_t-\partial_x(\theta_t\theta_x)=-\theta_t^2/t$. The boundary flux is bounded by $e$. Integrating over backward light cones proves zero response before $1+\pi/2$. A finite Fourier truncation used in plots need not have this exact front.

Set $\varphi(1,0)=0$ and first take $w=1$. The pointer angle follows the continuous lift of the local change divided by four. A whole turn of the signal rotates the pointer by a quarter turn, so the shift cannot be removed by a globally single-valued angular redefinition. A classical orientation has component $\sin\varphi$. For a separate spin readout convention, the equatorial state $(e^{-i\varphi/2},e^{i\varphi/2})/\sqrt2$ has $\langle Y\rangle=\sin\varphi$ and correct-sign probability $(1+s\sin\varphi)/2$. This convention adds the Born rule. The balanced field calculation by itself is classical.

## A bound and its failure

With Fourier coefficients $f_n=(2\pi)^{-1}\int sF e^{-inx}dx$, the zero mode is $2\pi s$. Each nonzero coefficient is multiplied by

$$
\frac{\pi |n|}2[J_1(|n|)Y_0(|n|t)-Y_1(|n|)J_0(|n|t)] .
$$

For $`u=\sqrt t\,\theta_n`$, the equation is $u''+(n^2+1/(4t^2))u=0$. Its energy $|u'|^2+(n^2+1/(4t^2))|u|^2$ starts at $(n^2+1/2)|f_n|^2$ and has derivative $-|u|^2/(2t^3)$. Parseval gives $`D^2=\overline{F'^2}=(64\pi/5)^2\,189/512`$. Cauchy gives $\sum_{n\ne0}|f_n|\le\pi D/\sqrt3$. Thus

$$
|\theta(t,0)-2\pi s|\le C/\sqrt t,\qquad
C=\pi D/\sqrt2<54.274,\qquad
P_{\rm wrong}\le C^2/(64t).
$$

The last inequality uses $1-\cos u\le u^2/2$. After $t=65536$ the bound is below 0.00071. The field angle tends to the same point on the circle for both signs while their pointer orientations differ. The sign remains encoded in the full wave history.

An early snapshot is unreliable. The numerical correct-sign probability falls from 0.99920 at $t=3.5$ to 0.11779 at $t=4$. More seriously, initial velocity $m s F$ gives mean $2\pi s(1+m\log t)$. The remaining modes still decay by the oscillator bound, but any nonzero $m$ eventually rotates this free integrator through both answers repeatedly. [A finite signed measurement](../Window/README.md) cancels that drift. [The quantum benchmark](../Quantum/README.md) accounts separately for field fluctuations.

The metric, field content, couplings, topology, symmetry, initial state and reference are hypotheses here. Lean verifies the displayed local algebra and inequalities listed in the compiler log. The action variation, PDE reasoning, series and physical interpretation are written arguments.
