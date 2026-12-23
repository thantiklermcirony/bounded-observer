# Can the switch hide a negative-energy input?

**R53 · What is paid for, and what is still assumed**  
[Experiment](Switch.md) · [Exact arithmetic](check.py) · [Bounds](results.txt)

Here we check the scalar energy assigned to each region and the pressure obtained by varying its volume. The construction counts the controlled preparation, middle interaction and final writing in the same matter energy. We test a deliberately stronger property than positivity of the total spatial average. In each control eigensector, the assigned density and pressure satisfy $\rho>p>0$ and $`0<dp/d\rho<1`$ throughout the operation. The assignment applies to the material above the already prescribed vacuum, dust and stiff background.

These are checks on scalar constitutive curves. In a conventional single barotropic perfect fluid the slope would give the squared sound speed in units with $c=1$. A qubit coupled to a block volume has no derived sound modes here. We do not infer a causal system of local field equations from this test.

## Volume variation

In units of $6K_g H_0^2$, an energy $E$ in a fixed comoving fraction $\nu$ contributes $\rho=E/(\nu\mathcal A v)$ there. Use a homogeneous volume variation at fixed internal state. Then, with primes denoting $v$ derivatives,
$$
 p=-(v\rho)'=-\rho-v\rho',\qquad p'=-2\rho'-v\rho'' .
$$
This includes the explicit work term. Within each window the Hamiltonian has fixed spectral projectors and the density matrix weights on those projectors are constant. The energy expectation obeys the same work law. At the joins both perturbations and their first two derivatives vanish, even when the next projector does not commute with the last. The unperturbed densities everywhere are

```math
 \rho_*=2/v+3/v^2,\qquad p_*=3/v^2,\qquad
 p_*'=-6/v^3,\quad \rho_*'-p_*'=-2/v^2 .
```

Write $B(v)=(1+2/v)^2$. The middle perturbation in one of the two cubes is $\delta\rho=\pm B\eta f(z-1)/(2\nu)$. A control perturbs the active cube by zero or

```math
 \delta\rho=B\,\left(\frac{\pi q}{\mathcal A}+\frac{\pi^2 q^2}{4\mathcal A^2}\right)/\nu .
```

The common matter term is assumed spatially uniform before adding these changes. The local sign is never multiplied by the remote sign in this energy prescription. If the input bit is stored in degenerate states there is no initial energetic indication of its value. The writing costs reflect switching work, not a thermodynamic cycle. No resetting or heat sink has been modeled.

## Uniform estimates at the nominal design

A perturbation has the form $BU(z)$ with a window offset implicit. Given bounds $B_i,U_i$ on absolute derivatives of order $i=0,1,2$ in their own variables, $|z'|\le a$, $|z''|\le b$, and $v\le V$, use

```math
\begin{aligned}
 R_0 &= B_0 U_0,\\
 R_1 &= B_1 U_0+B_0 U_1 a,\\
 R_2 &= B_2 U_0+2 B_1 U_1 a+B_0(U_2a^2+U_1 b),\\
 P_0 &= R_0+V R_1,\qquad P_1=2R_1+V R_2 .
\end{aligned}
```

Here $R_i$ bounds $|\delta\rho^{(i)}|$ and $P_i$ bounds $|\delta p^{(i)}|$.

- **Middle.** Since $1\le z\le2$, $`2<v<5`$. Take $(B_0,B_1,B_2)=(4,2,3)$ and $(a,b)=(2/3,1/6)$. The first two derivatives of $f$ in $s$ are $2(1-u^2)^2(1-7u^2)$ and $-8u(1-u^2)(9-21u^2)$. Use $(1,14,96)\eta/(2\nu)$ for $U_i$.
- **Controls.** Throughout $0\le z\le3$ one has $1\le v<7$. Take $(9,12,32)$ and $(1,2/3)$. Product differentiation gives bounds $(140,840,4200)$ on $q,q',q''$ in $s$. For instance $q''/140=6s(1-s)^3-18s^2(1-s)^2+6s^3(1-s)$. The [calculation](check.py) bounds the square term too, using $3<\pi<22/7$.

| Window | $R_0$ | $R_1$ | $R_2$ | $P_0$ | $P_1$ |
|---|---:|---:|---:|---:|---:|
| Middle | 0.000103 | 0.00101 | 0.00565 | 0.00514 | 0.03022 |
| Controls | $8\times10^{-11}$ | $6\times10^{-10}$ | $5\times10^{-9}$ | $5\times10^{-9}$ | $3\times10^{-8}$ |

In each row $P_0<3/V^2$, $P_0+R_0<2/V$, $P_1<6/V^3$ and $P_1+R_1<2/V^2$. Therefore $\rho>p>0$ and $`\rho'<p'<0`$ (see [the last Lean theorem](Gate.lean)). Convex mixtures obey the same bounds. The matter Hamiltonian is positive at every scale. The differences vanish throughout the idle era.

A spatially varying pressure would in general excite motion and metric perturbations. There is no interface dynamics in a one-coordinate model. The bounds cannot certify that an expanding body with these localized stresses and clocks actually exists. Precisely this missing local response motivates testing the shared scale.
