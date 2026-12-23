# Where the mean term goes in the action

**R53 · Reduction at quadratic order**  
[Field equations and conventions](README.md) · [Quantum sources](Quantum.md) · [Pointwise Lean checks](Response.lean)

The term responsible for the distant bit can be followed through the action itself. A local source square survives. Its product of spatial means is exactly the global-clock contribution. Its product of fluctuations cancels that term for disjoint sources. The remaining interaction has a wave equation.

We use the [ADM formulation of gravity](https://arxiv.org/abs/gr-qc/0405109) and the energy-density description of a fluid with conserved material labels, as in [Brown's relativistic fluid actions](https://arxiv.org/abs/gr-qc/9304026). The free scalar coefficient below agrees with [De Felice, Gérard and Suyama, equations 11–12](https://arxiv.org/pdf/0908.3439), after the choice of units and $w/(2c_s^2h^2)=1$. These are established inputs. The following calculation specializes the reduction to this background and prescribed constitutive change.

## 1. Input action and conventions

Retain the [field notation](README.md). Spatial brackets mean an average over the initial coordinate torus. For a material element the proper energy density is $\rho(Y)+R(Y,\mathbf x)$ and the conserved number determines its log-volume $Y$. Equivalently use a pullback number current built from three material labels. In comoving coordinates the conserved number per coordinate volume is fixed. With normal flow $n\propto(\det\gamma)^{-1/2}$. The additional dependence on the labels through $R$ is advected. There is no prescribed external function of coordinate time. Here $R$ is small, the label profile is fixed for each branch and the unperturbed energy is $\rho=h^2$. The formulae assume no intrinsic term of second order in the source-dependent constitutive law.

Take lapse $N=1+\phi$, spatial metric $\gamma=b^2\exp(2M)$ with $M_{ij}=\zeta\delta_{ij}+\partial_i\partial_j E$ and $q=\mathrm{tr}(M)/3$. Then $\sqrt{\det\gamma}=ve^{3q}$ and $Y=y+q$.
Vary the shift before setting it to zero, retaining the momentum constraint $\dot\zeta=h\phi$ on nonconstant modes. At zero shift, with $\Theta=\gamma^{-1}\dot\gamma/(2N)$, the action for the remaining terms is
$$
 \mathcal A\int dt\left\langle N\sqrt{\det\gamma}
 \left[\frac{{}^{(3)}\mathcal R+\mathrm{tr}(\Theta^2)-(\mathrm{tr}\Theta)^2}{6}
 -\rho(Y)-R(Y,\mathbf x)\right]\right\rangle .
$$
Curvatures and rates here use the dimensionless units of the field calculation. The normalization uses $\mathcal A=6K_g H_0 V_i$ with $V_i$ the physical initial volume. Time surface terms are omitted under the stated variational convention. For driven phases take sources vanishing together with first derivatives at both endpoints and use the same field convention there.

## 2. Expansion and checks

The term that is linear in the new source and independent of metric perturbations is $`-\mathcal A\int dt\,v\langle R\rangle`$. For the antisymmetric pulse it integrates to zero since $dz=vh^2dt$. The quadratic integrand after removing $\mathcal A v$ and averaging is
$$
 \left\langle
 \dot\zeta^2-2\dot\zeta\dot q-h^2\phi^2
 +2h\phi(\dot q+Kq)-K^2q^2
 +\frac{|\nabla\zeta|^2-2\phi\Delta\zeta}{3b^2}
 -\phi R+3qP
 \right\rangle .
$$

- The kinetic piece before multiplication by $e^{3q}/N$ starts at $-h^2-2h\dot q$. Its averaged quadratic derivative piece is $\dot\zeta^2-2\dot\zeta\dot q$, using equality of the torus integrals of the squared Hessian and squared Laplacian of $\dot E$. The matrix commutator from differentiating the exponential has zero trace.
- Combining the volume and density terms uses $\rho_y=-2hK$ and $\rho_{yy}=2K^2+6hK$. The term $-6h q\dot q$ contributes $3(3h^2-hK)q^2$ after integration by parts. Together these leave $-K^2q^2$. The source enters through $3P=-3R-R_y$.
- For the spatial curvature, the longitudinal metric at first order is a spatial coordinate variation. The first variation of the integrated three-curvature about flat space vanishes on the torus, so this variation is null in the integrated Hessian. The conformal metric alone gives $b^{-2}e^{-2\zeta}(-4\Delta\zeta-2|\nabla\zeta|^2)$, yielding the displayed terms including the lapse cross term.

## 3. Separate the spatial mean before eliminating variables

For a nonconstant harmonic, $q$ and $\zeta$ are independent. The momentum constraint eliminates $\phi$ in favor of $\dot\zeta/h$. Equivalently the $q$ equation gives
$$
 (\partial_t+3h)(\dot\zeta-h\phi)
 =-hK\phi+K^2q-3P/2 .
$$
The right side vanishes by the material Euler equation. The momentum constraint sets the integration constant to zero. The lapse equation is the Hamiltonian constraint checked in the [field reconstruction](README.md).

With $\phi=\dot\zeta/h$, integrate the spatial cross term by parts using $\partial_t(b/h)=b(1+K/h)$. The net gradient term becomes $-a^2|\nabla\zeta|^2$ for $a=c_s/b$. Write $F=R/(2hK)$, $Q=q-F$, $\chi=\zeta-F$. Then $3P=2K(KF-\dot F)$. Since $vK=6$, the remaining integrand after omitting $-vK\partial_t F^2$ from the action is
$$
 2K Q\dot\chi-K^2Q^2+K^2F^2-a^2|\nabla(\chi+F)|^2 .
$$
Elimination gives $Q=\dot\chi/K$. The two reduced first-order equations reconstruct all the original scalar equations, which checks that this use of the constraint has neither added nor discarded a source response.

For the **constant** harmonic $q_0=\zeta_0$. Its lapse equation gives $h\phi_0=\dot q_0+K Q_0$. Substitution leaves $vK\partial_t(Q_0^2-F_0^2)+vK^2 F_0^2$ including the volume factor. Fix the homogeneous time convention $q_0=F_0$. There is no independent homogeneous oscillator. The $K^2 F_0^2$ term stays.

Adding the pieces, the field $\chi$ has zero spatial mean while the external profile $F$ keeps its full mean. The result is

```math
 \boxed{S_2=\mathcal A\int dt\,v
 \left\langle\dot\chi^2-a^2|\nabla(\chi+F)|^2+K^2 F^2\right\rangle .}
```

The kinetic term is positive. The time-dependent source is an assigned change of the material equation of state. Boundedness of the Hamiltonian for a prescribed bounded source does not by itself build such a device.

## 4. What a material probe reads

Take the partial variation of the source in direction $F_A$ at fixed dynamical field, then evaluate it on the retarded solution from $F_B$. After spatial integration by parts the result is

```math
 2\mathcal A\int dt\,v\langle F_A(K^2F_B+a^2\Delta\zeta_B)\rangle
 =\mathcal A\int dt\,v\left\langle R_A\frac{L_B}{h}\right\rangle ,
```

where $L_B=KF_B+\Delta\zeta_B/(3hb^2)$. This is the same proper-time response found from the clock directly. One can also vary the original source term to obtain $\mathcal A\int v\langle -\phi_B R_A+3q_B P_A\rangle dt$. Use $3P_A=-3R_A-\dot R_A/h$ and integrate by parts to get exactly the same answer.
This is a local variation evaluated after solving for a specified past. Differentiating a retarded on-shell action without accounting for its final boundary variation could give a wrong time ordering.

For comparison the shared root has generator $2\mathcal A v\sqrt{h^2+\overline R}$. With evolution phase $`-\int G\,dy`$, its quadratic phase is

```math
 +\mathcal A\int dt\,v\,\frac{\overline R^2}{4h^2}
 =\mathcal A\int dt\,v K^2\overline F^2 .
```

This is precisely the mean contact above. With $\overline R_i=s_i\epsilon_i h^2 f/2$ the phase term proportional to both signs is $s_A s_B\mathcal A\epsilon_A\epsilon_B m/8$. The relative phase between the two receiver signs doubles it. For disjoint supports the full contact has no cross term at all, because
$$
 \langle F_A F_B\rangle=
 \overline F_A\overline F_B+\langle(F_A-\overline F_A)(F_B-\overline F_B)\rangle=0.
$$
The gradient contact also vanishes for separated supports. The rest of the response propagates with the scalar wave speed. For a sender outside the receiver's acoustic past this term vanishes too.

## Scope of the reduction

We have matched the leading interaction and its normalization with gravity and a compressible fluid at quadratic order. We have not solved the nonlinear constraints for an arbitrary material label. At higher order an orthogonal comoving slicing can fail when gradients of density and pressure are misaligned. The fluid, clock, source and perturbation sector are choices. The next step of [quantizing this reduced response](Quantum.md) specifies a quantum model at that order only.
