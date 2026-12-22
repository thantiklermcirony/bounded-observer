[All studies](../../ORDER.md) · [Original source](../../collection/Quantum-Slice/Relative.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# How well can two physical reference systems agree?

**Bounded Observer · A relational calculation at linear order · 21 December 2026**  
[Guide](README.md) · [One reference frame](Common.md) · [Quantum noise and distances](Resolution.md) · [Lean algebra](../../collection/Quantum-Slice/Relative.lean) · [Reproduction](../../collection/Quantum-Slice/resolution.txt)

**Main result.** Let two independent sets of free scalar clocks and rods occupy the same expanding patch. Compare their calibrated readings directly on a common material slice. At first order the difference is invariant under spacetime coordinate changes. Its dynamics follow from the reduced gravitational Hamiltonian. The quantum noise and expansion calculation then limits how well the two systems can agree. It applies even if the two systems are entangled.

With equal error tolerances and the assumptions of [the distance calculation](Resolution.md), two complete frames require a Gaussian sampling width of at least **108.4 micrometres** if their root mean square differences must all be at most the width. The example uses $r_d=147$ Mpc. At a width of one millimetre at least one of the required errors must be at least **11.75 micrometres**, with time converted to length. This is a conditional consistency limit. The universe has not been shown to contain these reference systems.

## 1. Which fluctuations are physical?

Take $m\ge2$ copies of the four canonically normalized massless scalars in [Common](Common.md), with separate kinetic energies, coupled only by the metric. The states need not factor. The means in each copy $i$ have proper clock slope $t_i/A^3$ and spatial gradients $b_i/A$ along the same orthogonal axes, with positive $t_i,b_i$ after orientation is fixed. Align additive offsets. Assume the classical geometry and combined first-class constraints in that paper. Extra sectors may supply background energy with the restrictions of [Resolution](Resolution.md). Define
$$
S_T=\sum_i t_i^2,\qquad S_R=\sum_i b_i^2 .
$$
Use the unit vector $t/\sqrt{S_T}$ in species space to combine clocks into a common clock and $m-1$ orthogonal residual fields. Do the same with $b/\sqrt{S_R}$ for each rod axis. This constant orthogonal canonical transformation keeps every free scalar term diagonal. The four common fields carry **all** mean gradients, with slopes $\sqrt{S_T},\sqrt{S_R}$ today. Every residual field has zero background gradient and can have zero background value. The total mean density is $(S_T/A^6+3 S_R/A^2)/2$.

For clocks $i,j$ form $Y_{ij}=\delta T_i/t_i-\delta T_j/t_j$. For one spatial axis form $Z_{ij}=\delta R_i/b_i-\delta R_j/b_j$. An infinitesimal change of coordinates adds the same time shift divided by $A^3$ to both terms of $Y$ and the same spatial shift to both terms of $Z$, up to the common sign convention. They cancel. In species space the vector $e_i/t_i-e_j/t_j$ is orthogonal to $t$, with squared norm $t_i^{-2}+t_j^{-2}$. Thus $Y_{ij}$ is a canonically normalized residual field times that norm's square root. The rod statement follows by replacing $t$ with $b$.

This is the relative displacement to first order. The clock difference in proper time is $A^3Y_{ij}$ and the spatial displacement in proper length is $A Z_{ij}$. Convert the label differences by their **background** slopes. A change of slope or of metric multiplying an already first-order difference contributes only at second order.

## 2. Check the dynamics after solving for the common clock

The residual fields have vanishing background derivatives. Their quadratic action is just the free scalar action on the background. A metric perturbation multiplying two residual factors enters at cubic order. In particular no fluctuating geometry sources the linear equation through a background residual derivative. This is related to decomposing several fields into perturbations along and orthogonal to a background trajectory, as in [Gordon and collaborators](https://arxiv.org/abs/astro-ph/0009131). The simplification here follows directly from the free action and zero gradients of the orthogonal combinations, including spatial marks.

One can also check this **inside the solved model**. Use the four common fields as time and spatial labels. On a homogeneous slice the background $\tau$ and $D_i$ in [Common](Common.md) vanish, and $P_0^{(0)}>0$. With $D_i$ the momentum density of the remaining sectors, a residual scalar $\psi$ contributes $\Pi_\psi\partial_i\psi$ to it, already quadratic. Therefore $|D|^2/(2v)$ has no quadratic residual contribution around this solution. The only such addition to $U$ is

```math
E_\psi=\Pi_\psi^2/(2v)+v h^{ij}\partial_i\psi\,\partial_j\psi/2 .
```

Expand the future generator $H=-\sqrt{-2vU}$. The quadratic term is $v E_\psi/P_0^{(0)}$. The common clock advances at $P_0^{(0)}/v$ per unit proper time, exactly cancelling this factor. The reduced proper-time generator of $\psi$ is therefore $E_\psi$ at this order, with the canonical symplectic form unchanged because the common readings were prescribed. Under the usual linear field quantization the rescaled perturbation $A\psi$ has precisely the commutator in [Resolution, section 3](Resolution.md). This derives a sector where the classical reduction and the field fluctuation calculation agree. It uses quantization of the quadratic perturbation, and does not establish commutation of nonlinear reduction, quantization and removal of the mesh.

Specify the Gaussian in the common rod coordinates using $x=R_{\rm common}/\sqrt{S_R}$. Choose the common clock readings along the background corresponding to the 16 conformal times. Adjusting the slice, centre or normalized weight by a first-order perturbation changes a reading of a zero-background difference only at second order. This gives a relational definition through linear order. Actually collecting a spatial average with a finite apparatus is a further assumption.

## 3. Agreement has an energy price

Demand that every pair's root mean square relative timing error at each sample be at most $\eta_T\ell$, and every pair's error in each spatial direction at most $\eta_R\ell$. These are unconditioned spreads, with the same preparation and sampling convention as [the single frame](Resolution.md). For each pair the commutator test requires
$$
\eta_T^2\ell^4\ge \hbar\nu(t_i^{-2}+t_j^{-2}),\qquad
\eta_R^2\ell^4\ge \hbar\nu(b_i^{-2}+b_j^{-2}).
$$
This avoids treating the noise of two correlated systems as independent. It uses the commutator of the difference itself. Correlations can redistribute noise across readings within these restrictions.

Choose the two smallest squared clock slopes $x,y$. Their sum is at most twice the mean, $2S_T/m$. Since $(x+y)(1/x+1/y)\ge4$, this pair gives the first bound below. The weakest pair of rods can be different.
$$
S_T\ge \frac{2m\hbar\nu}{\eta_T^2\ell^4},\qquad
S_R\ge \frac{2m\hbar\nu}{\eta_R^2\ell^4}.
$$
Equal squared slopes attain the algebraic allocation optimum. This does not assert simultaneous saturation by a quantum state. Inserting these expressions in the same expansion inequality gives

```math
\boxed{
\ell^4 \ge 2m\,(\ell_P r_d)^2\,\frac{4\pi\nu}{3D_{ij}}
 \left(\frac{\Delta_6}{\eta_T^2}+\frac{3\Delta_2}{\eta_R^2}\right).
}
```

Here $i,j$ in $D_{ij}$ index sky bins. For common tolerance $\sigma=\eta\ell$ the product floor $\ell\sigma$ grows as $\sqrt{2m}$ relative to the externally calibrated single frame. Equivalently, at fixed relative tolerances the width floor grows as $(2m)^{1/4}$.

| Physical reference sets | Late distance bound for unit relative tolerance | Separate pre-drag example |
|---:|---:|---:|
| 2 | 108.41 µm | 8.14 mm |
| 4 | 128.93 µm | 9.67 mm |
| 10 | 162.12 µm | 12.17 mm |
| 100 | 288.29 µm | 21.63 mm |

The late numbers use the same conservative simultaneous intervals, field assumptions and illustrative ruler as [Resolution](Resolution.md). The last column assumes the clock loads already existed during formation of the entire assumed ruler at $x_d=1000$ with speed bounded by one. It substitutes $\sqrt{S_T}$ for $t$ in that paper's separate early inequality. Those stronger inputs are independent of the six late distance measurements. Values in the table are rounded for display.

## 4. What this changes

Multiple users consulting the **same** physical frame are not multiple free field sets. No limit on the number of people, clocks manufactured locally or copies of a message follows. The cost arises when separately energized, universe-filling coordinate systems are required to agree pairwise at a specified resolution. The result motivates looking for shared physical standards when resources are limited. It does not establish that observers must share them.

The theorem is valid in a linear perturbation model. A faithful physical interpretation also needs a regular material chart, sufficiently small disturbances, control of the stress of fluctuations and a causal comparison protocol. Large changes of the coordinate map, high gradients of the noise and near-zero slopes can invalidate a linear interpretation of a field difference as a distance. Observing an error below the bound in a genuine implementation would challenge the joint assumptions. No such implementation is claimed.
