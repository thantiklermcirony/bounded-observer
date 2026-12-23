# A readout that stays switched on

**R69 · Daniel John Murray · Bounded Observer programme**  
[Overview](../README.md) · [Source equations](../Stress/README.md) · [Direct simulation](../Replay/README.md) · [R68 flight](../../R68/Flight/README.md) · [Calculation](check.py) · [Results](results.txt) · [Lean](Contact.lean) · [Compiler](Lean-log.txt)

Two clocks share one excitation. They set off at the same place, pass through the same small region after a turn, and can then separate again. Give them a pointer that couples to the excitation whenever they are near one another. There is no external cue to ignore the launch.

**Conditional result.** In the model below the minus outcome after one turn has the following probability bounds. They hold throughout $0.91\le s\le1$ in units of a light crossing of the original box, with a self-consistent homogeneous classical metric. No clock or position outcome is selected.

| Interaction in the Hamiltonian | Enclosure for the minus probability |
|---|---:|
| Fixed comoving strength | $`0.52534<P_-<0.52743`$ |
| Strength following central relative speed | $`0.52630<P_-<0.52695`$ |
| Identical energies for the two excitation labels at all momenta | $P_-=0$ |

The earlier instantaneous age prediction was about 0.5280465. It lies **outside both intervals**. The two contacts above differ in their coupling to the metric. Both include the departure interaction. This is a controlled change of model, using a finite-range two-body potential in the homogeneous frame. We have not constructed a relativistic mediator.

## 1. One generator, including the pointer

Use the [coupled equations](../Stress/README.md) with $P=2^{34}$, $s=t/L$, $\alpha=\log a$, $L=2^{40}$, $N=2^{32}$ and dimensionless relative coordinate $\xi=(X_A-X_B)/L\pmod1$. On $L^2(S^1)\otimes\mathbb C^2\otimes\mathbb C^2$, set $q=-i\partial_\xi$ with eigenvalues $2\pi n$. The first qubit describes the two locations of one shared excitation. The second is a degenerate pointer. Write $Z=\mathrm{diag}(1,-1)$ on the shared code, $S$ for interchange of the two qubits and
$$
 h(m,q)=\sqrt{m^2+q^2/a^2},\quad H_f=h(P+5Z,q)+h(2P-5Z,q).
$$
The actual generator and longitudinal stress operator are
$$
 H=H_f+u(a)b_w(\xi)\frac{\pi S}{2},\qquad K=-\partial_\alpha H .
$$
The speed $v(a)=(1/\sqrt{1+a^2}+1/\sqrt{1+4a^2})/a$ is the derivative of the central free energy with respect to $q$ at $q=P$. Choose $u=v(1)$ or $u=v(a)$ before the run. The periodic contact is

```math
 b_w(\xi)=\frac{1+\cos(\pi\xi/w)}{2w}\ \ (|\xi|<w),\qquad
 b_w=0\ \ (w\le|\xi|\le1/2),\qquad w=1/64.
```

It has integral one. For fixed $u$ there is no external time control or metric-dependent contact strength. For the second choice the geometry changes the strength and this contributes to the pressure. The rule prices the potential itself. It assumes a fixed comoving range and a particular coherent coupling between the two particles and the pointer.

Prepare both qubits in $|+\rangle=(1,1)/\sqrt2$. Set $d=w/2$ and use

```math
 \psi_0=e^{iP\xi}g(\xi)|++\rangle,\qquad
 g(\xi)=\sqrt{8/(5d)}\cos^3(\pi\xi/(2d))\,\mathbf1_{|\xi|\le d}.
```

This is a periodic $H^2$ packet because it vanishes near the seam of the chosen chart. The modulation $P$ need not itself be an eigenvalue. The two momenta on each Fourier component are opposite. The packet is normalized, $`\|g'\|=3\pi/(2d\sqrt5)`$ and $`\|g''\|\le9\pi^2/(4d^2)`$. It meets the source bounds. We count the pointer projection on $|-\rangle=(1,-1)/\sqrt2$ after tracing over motion and the code.

## 2. A transport comparison that keeps the interaction

For the actual self-consistent metric history, expand the free energy at central momentum $P$ and masses $P,2P$. Keep its scalar part, the translation $v(a)(q-P)$ and the drift $`5(a/f-2a/g_*)Z`$, where $f=\sqrt{1+a^2}$ and $`g_*=\sqrt{1+4a^2}`$. Keep the entire interaction. Set

```math
 x=\int_0^s v(a(r))\,dr,\quad y=x+z,\quad
 \kappa(\alpha)=\frac{5(a/f-2a/g_*)}{v(a)}
             =\frac{-15a^2}{(2f+g_*)(f+g_*)},\quad \gamma=u/v .
```

For a packet component launched at $z\in[-d,d]$ the internal equation after removing a common phase is

```math
 i\partial_x U_z=\left[\kappa Z+\gamma b_w(x+z)\,\pi S/2\right]U_z .
```

The comparison wave is a periodic translate of the initial envelope times this local unitary. For $0.91\le s\le1$, all components have passed the contact at $y=1$ and none has reached the next. After a component exits, its further comparison drift acts on the code only. Thus that pointer can be evaluated at $y=1+w$ even though different components exit at different times.

This comparison includes the early half pulse. Initially $S|++\rangle=|++\rangle$ so the contact alone contributes a common phase. The free drift need not commute with it. With equal branch energies at every momentum the qubits stay in that common eigenstate exactly, including any orbital motion or spreading.

### Full kinetic error

The Hessian norm of $h(m,q)$ in $(m,q)$ is bounded by $1/m$ for $a\ge1$. The free remainder as a Fourier multiplier is bounded by $((q-P)^2+25)/P$ globally. Differentiating the internal propagator in $z$ and using unitarity bounds its first and second derivative norms by $T_1,T_2+T_1^2$, where

```math
 T_1=1.02\,\frac{\pi}{2}\frac4w,\qquad
 T_2=1.02\,\frac{\pi}{2}\frac{4\pi}{w^2}.
```

These bound the integrated norms of the first and second contact derivatives over two passages. The cutoff cosine has continuous first derivative, so its weak second derivative has no point mass. The product rule and the integrated Schrödinger residual now give

```math
 \|\psi-\psi_{\rm tr}\|
 \le \frac{\|g''\|+2T_1\|g'\|+T_1^2+T_2+25}{P}
 <4.866\times10^{-5}.
```

This also bounds errors in any projector probability for normalized pure states, by the pure-state trace distance. We used the actual metric in the comparison, so there is no second correction for gravitational feedback.

## 3. A reproducible enclosure of the finite gate

[The source bounds](../Stress/README.md) give $0\le\alpha\le0.01$, $`0.0083<A,B<0.009`$ for the two log-scale rates, and $0.00010<(\rho+p)/2<0.00023$. Let $\ell=-\partial_\alpha\log v$. Then
$$
 \frac{d^2\alpha}{dx^2}=\frac{-A(A+2B)+(\rho+p)/2+\ell A^2}{v^2}.
$$
Its magnitude is below 0.00013. Set $c_0=H_0/v(1)$ with $H_0=\sqrt{2^{-14}(\sqrt2+\sqrt5)/3}$. The actual initial rate differs by less than $10^{-6}$. On the path through $x_f=1+w+d$ compare $\alpha(x)$ with $c_0\max(0,y_{\rm mid})$ for each integration cell. With 512 cells in the free region and 1,024 per full pulse the uniform error obeys
$$
 \Delta\le10^{-6}x_f/v(1)+0.00013 x_f^2/2+c_0(d+1/1024)<0.00014 .
$$
Direct interval bounds give $|\kappa|<0.84$, $|\partial_\alpha\kappa|<0.60$, $\gamma<1.02$, $|\partial_\alpha\gamma|<1.70$ for the fixed coupling and zero derivative for the speed-weighted one. Hence the drift allowance is $0.60\Delta x_f$ and the additional fixed-strength allowance is $1.70\Delta\pi$.

Within each contact cell of width $h_c=2w/1024$, freeze those coefficients and apply half the drift, the analytically integrated swap, then half the drift. To bound the splitting error, rotate out the swap. The continuous and concentrated rotations agree at the cell endpoints. At any intermediate point their angle difference is at most the full angle $\theta$ of the cell, so their conjugated drifts differ in norm by at most $2(0.84)\theta$. Integrate over the cell and sum the angles to bound the error by $2(0.84)h_c\pi(1.02)$.

For the launch quadrature use the exact probability in each bin and its left endpoint as the initial position. In the common reference path a shift of that endpoint by at most $h_c$ adds an initial segment with the same swap eigenvector. Up to a physically irrelevant phase only the drift can change it, by at most $0.84h_c$. The metric replacement already allows for all possible launch offsets. Right multiplication of successive matrices in reverse order reuses the trajectory for all launch positions. [The script](check.py) evaluates the rotations and weights using real and complex ball arithmetic. [The transcript](results.txt) separates the contributions.

## 4. What is and is not conserved

The potential depends on separation and preserves total spatial momentum. It can exchange orbital energy with the excitation. At fixed geometry it is the **full interacting Hamiltonian** that generates the motion. The free energy need not be conserved at each point of the pulse. In expansion, the energy change obeys the pressure work equation. Thus [the stationary free-energy obstruction](../Spectrum/README.md) and this successful finite contact address different physical requirements.

The equations concern an ideal homogeneous source with a periodic relative wave and a chosen Hamiltonian. The interaction has finite spatial support and the wave can have small tails elsewhere. The construction uses no strict relativistic signal front across that support. A microscopic field theory of the apparatus, the stress of a spatially resolved interaction and an actual laboratory result remain open.

[Lean](Contact.lean) verifies the kinematics, acceleration and work identities and the arithmetic combining the probability bounds. The operator estimates are written proofs. [The independent simulation](../Replay/README.md) tests this conclusion by evolving Fourier modes directly.
