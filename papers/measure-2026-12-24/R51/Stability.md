# A shear obstruction and an elastic repair

**R51 · Linearized, empty-line, pre-reflection regime**  
[Fluid diagnostic](Shear/README.md) · [Action](Action.md) · [Check the principal matrices](principal.py) · [Output](principal.txt)

The pressure-only material has a serious weakness. Short waves in a [frozen shear calculation](Shear/README.md) have growth rates increasing like the two-thirds power of wave number. Simply paying the energy bill is insufficient to show that a measuring device is robust. Here is a modification of the matter law that leaves both exact background solutions unchanged. It gives a wavelength-independent energy estimate for the smooth linearized equations with blank incident lines. The estimate permits finite growth and does not give a small error after amplification.

## 1. A constitutive change with no background force

Define the three-by-three matrix $H^{ij}=g^{\mu\nu}\partial_\mu Y^i\partial_\nu Y^j$ and $M=H/(\det H)^{1/3}$. The material labels have a fixed Euclidean reference metric for this isotropic solid. This is extra physical structure. Add the following rest-energy density, with a minus sign in the Lagrangian and the metric volume factor,
$$
 \rho_{\rm el}=\frac{\mu(n)}4\mathrm{tr}[(M-I)^2],\quad
 W_0=12K_gH_0^2(z+z^2),\qquad \mu=W_0/5 .
$$
Here $W_0$ is the base fluid enthalpy before line and additional clock energy. For isotropic deformation $M=I$ the new term and its first derivatives vanish. Thus it leaves all the matched solutions, stored energies and readout identities unchanged. The choice $1/5$ is an example, not an inferred constant of nature.

In a local orthonormal frame comoving with the background, use the physical material displacement $\xi$ and $v=\partial_t\xi$ up to lower-order and metric terms. The variation of $M$ from displacement is $`-2\mathrm{dev}\,\mathrm{sym}\,\nabla\xi`$. Expansion rates multiply undifferentiated variables. The quadratic elastic energy is $`\mu|\mathrm{dev}\,\mathrm{sym}\,\nabla\xi|^2`$. Variation gives the force $\mu\Delta\xi+(\mu/3)\nabla\nabla\cdot\xi$ at principal order.


Let $W$ be total material enthalpy including line energy, and $\mathcal B=n\partial_n p$ at fixed clock momentum and fixed internal state. In [the gated model](Writes.md), $\mathcal B=12 K_g H_0^2 z^2$. In [the continuous version](Stream/README.md) add $4\rho_\chi/9$ to $\mathcal B$ and $4\rho_\chi/3$ to the base enthalpy, where $\rho_\chi=H_0 n z^{1/3}C^2/2$. The stored lines contribute only to $W$. Thus for $`0<z\le1`$,
$$
 W\ge W_0>0,\quad 0<\mathcal B/W\le 1/2,\quad
 c_T^2=\mu/W\le1/5,\qquad c_L^2=(\mathcal B+4\mu/3)/W\le23/30 .
$$

## 2. Reduction before any return wave

Consider perturbations of the specified expanding solutions. Work in their background orthonormal frame with a generalized harmonic gauge using prescribed smooth sources admitting the chosen background coordinates. Only first metric derivatives enter through variations of density and strain in the force. Assume $Q$ and the $K_j$ have positive $C^2$ and $C^1$ extensions respectively to a neighborhood of their sampled intervals for small clock offsets. A launch front is timed by elapsed proper time even with such an offset. The internal lines start blank and no incident wave comes from the far end. Along each material worldline one may use elapsed proper time in units of $H_0^{-1}$ for the line equation. In the gated model $D\sigma=H_0$ remains exact on the open clock branch. Each $K_j$ moves on a characteristic even with a material-dependent initial clock offset. In the continuous version $K$ is constant. Consequently the outgoing solution eliminates the internal line exactly up to its boundary momentum and stored energy, before any return. Their rates along the flow are algebraic functions of the local field, clock, metric and **first** label derivatives. The internal energy per particle is an integral of those local inputs. It is an advected variable with an algebraic source. This reduction does not cover arbitrary incoming line excitations.

Use first-order variables for the metric and its first derivatives in a hyperbolic harmonic gauge, for displacement and its first derivatives, and for the field strengths. Let $r$ collect boundary momenta, stored energy per particle and clock variables. Derivatives of $r$ along the material flow have no derivatives of these first-order variables on the right. The source of the clock momentum contains $F^2$ and the string kinetic invariant. The latter vanishes on outgoing waves. On this background $r_t$ therefore has only lower-order terms in the linearization.


Three possible derivative couplings deserve attention.

1. **Electromagnetic current.** The boundary coupling for each $P_i$ is proportional to $P_i F\wedge dY^j\wedge dY^k$ with cyclic indices. Varying the potential yields a current built from $dP_i\wedge dY^j\wedge dY^k$. Antisymmetry cancels second label derivatives. At rest, derivatives of the perturbed $P_i$ enter the spatial current only through $\partial_t\delta P_i$, already algebraic. The charge contains spatial derivatives of $\delta P_i$. It appears in Gauss's constraint and in the material force.
2. **Spatially varying electromagnetic coefficient.** At principal order the perturbed Ampère equation contains $`-\nabla\times(\delta B+\bar B\,\delta Q/\bar Q)`$. Use the expression in parentheses as the magnetic variable. Its derivative is $\nabla\times\delta E$ plus lower-order terms since $\delta Q_t$ is algebraic. Bars denote background values. The change is invertible while $\bar Q>0$.
3. **Matter force.** Project total stress conservation orthogonally to the flow and eliminate the electromagnetic divergence using Maxwell's equations. In the conventions of [the action](Action.md), for each field that divergence has components $F_{\nu\lambda}j^\lambda-\tfrac14 F^2\partial_\nu Q$, where $j^\lambda=\nabla_\mu(Q F^{\mu\lambda})$. No spatial derivative of a field strength remains in that force. At linear order the differentiated boundary charge contributes a linear combination of $\partial_i r$. The gradient of clock-dependent pressure also has this form. The $F^2$ background vanishes. Metric derivatives are first-order variables, hence lower order here. Conversely the stress source in the metric equation is algebraic in the first-order unknowns.

Thus the principal effect of charge and clock gradients on the material velocity can be expressed as $\mathrm{div}(D r)$ for some bounded background array $D$. Differentiating its coefficients produces only lower-order terms.


## 3. Energy estimate

Write $Z_{ij}=\partial_j\xi_i$ in the orthonormal frame. On displacement gradients the divergence of the elastic stress plus pressure is the divergence of
$$
 A Z=\mu Z+(\mathcal B+\mu/3)\mathrm{tr}(Z)I .
$$
In fact the divergence of $Z^T$ equals the gradient of its trace by commutation. Away from a constant frame the resulting commutators and derivatives of coefficients have lower order. This choice of extension off the gradient constraint makes $A$ symmetric and strictly positive on all nine components. To principal order the reduced material equations are
$$
 Z_t=\nabla v,\qquad W v_t=\mathrm{div}(A Z+D r),\qquad r_t=0 .
$$
Here $t$ denotes physical time in the local rest frame. Set $\Sigma=AZ+Dr$. The transformation is invertible. At principal order $\Sigma_t=A\nabla v$. Thus

```math
 {\cal E}_{m}=W|v|^2+\Sigma:A^{-1}\Sigma+|r|^2
```

has energy flux of magnitude $|2v\cdot\Sigma \nu|$ in a unit direction $\nu$. Cauchy–Schwarz in the $A$ metric gives
$$
 (v\otimes\nu):A(v\otimes\nu)
 =\mu|v|^2+(\mathcal B+\mu/3)(v\cdot\nu)^2
 \le (23/30) W|v|^2,
$$
so the flux is at most $`\sqrt{23/30}\,{\cal E}_m`$. Transverse and longitudinal squared characteristic speeds are the ones above. Coefficient variation in the shift gives lower-order terms only. A displacement variable itself can be assigned a positive square with zero principal flux.


Ordinary Maxwell energy in the shifted variables, and sums of positive scalar wave energies for the reduced metric components, have flux bounded by their respective energies. For the latter, pair each time derivative with its spatial gradient as in the scalar wave equation, and include the square of each undifferentiated component. Summing the blocks yields a uniformly positive first-order energy on each of the stated compact expanding intervals. For smooth constrained perturbations of the reduced system, integration by parts on the torus gives

```math
 \frac{d}{d\tau}\int {\cal E}\,dV \le C_* \int {\cal E}\,dV .
```

Here one bounds the lower-order bilinear terms by the energy, using the positive lower bounds on $W,\mu,Q$ and bounded first derivatives of the coefficients. The varying volume density only adds a bounded multiplier. The same calculation on a shrinking past light cone gives uniqueness there for identical initial data, since the boundary term has the favorable sign. For the general symmetric hyperbolic energy argument see [Bär, §5](https://arxiv.org/abs/1310.0738).

The resulting exponential bound on the spatial $L^2$ norm is independent of the wavelength. It does not imply a pointwise bound for a single receiver. The uniqueness argument compares perturbations of the same background. This is an estimate for the linearized, outgoing, reduced variables. It controls integrated energy and momenta of the lines in that system. It does not estimate derivatives through the moving launch front of each unreduced string. A small positive modulus can still leave a positive rate in the [frozen calculation](Shear/README.md). Even for the displayed choice there is no bound here on the size of $`C_*`$ useful for a specific readout error. Nonlinear robustness, arbitrary incident waves, global extension, gauge and constraint propagation for a new initial-value formulation, and a material realization of the assumed elasticity remain open.
