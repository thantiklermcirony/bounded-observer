[All studies](../../ORDER.md) · [Original source](../../collection/Quantum-Slice/Mesh.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Gravity and four material fields before solving for time

**Bounded Observer · An exact finite identity and a smooth limit · 21 December 2026**  
[Guide](README.md) · [Calculation](../../collection/Quantum-Slice/mesh.py) · [Output](../../collection/Quantum-Slice/mesh.txt) · [After solving](Reduction.md) · [Limits of smoothness](Edges.md)

A proposed quantum gravity calculation can fail in at least two independent places. Replacing derivatives by differences changes the classical identities. Quantizing the resulting functions can change their brackets again. In the unreduced class below the second change is exactly zero.

## 1. An identity at fixed spacing

Take finite canonical sites with independent real coordinates in an open set and conjugate momenta. Include positive definite metrics and the material fields. Suppose
$$
C_N=\sum_x N_x(K_x(q_x,p_x)+V_x(q)),\qquad
K_x=A_x^{ij}(q_x)p_{x,i}p_{x,j}+B_x^i(q_x)p_{x,i}.
$$
The kinetic coefficients use their own site only. A smooth multiplication potential can use arbitrary configuration samples. Smearings are fixed. Work with Weyl ordering and the canonical coordinate measure on smooth compactly supported functions in the interior. Then

```math
\boxed{[\widehat C_N,\widehat C_M]/(i\hbar)
 =\mathrm{Op}_{\rm W}(\{C_N,C_M\}_{\rm mesh}).}
```

Kinetics commute across sites, and at each site the two kinetic terms are proportional. The potentials commute. In a kinetic-potential pair every contraction in the Weyl product differentiates the kinetic term in momentum. Only the single contraction can contribute to the odd part because three momentum derivatives vanish. Equivalently one can apply the product rule to the second-order differential operator. A fixed-shift generator $\sum_x p_x\mathcal L_S^a q_x$ with ordinary linear discrete Lie derivatives is quadratic in the full set of canonical variables, so its brackets with either generator are also exact. This is a special pairwise identity. [Background on the general limitation](Context.md).

This identity does **not** equate the discrete Poisson bracket with a discrete spatial transformation. It also does not assign an operator product ordering to a field-dependent shift. The target below is the Weyl quantization of the complete classical symbol. The domain statement is local and leaves self-adjointness and physical states open.

## 2. A three-dimensional challenge

Use the [classical gravitational representative](../Record-Law/Selection.md) with $\gamma=1$ and a trial change $\alpha$. Let $v=\sqrt{\det h}$, $X^{ij}=\pi^{ij}/v$, $Y=hX$ in matrix notation, and $q_A=P_A/v$ for four scalar fields. Use
$$
C=v\left[\mathrm{tr}(Y^2)+(-1/2+\alpha)(\mathrm{tr}Y)^2-R-8+
\tfrac12\sum_A(q_A^2+h^{ij}\partial_i\phi_A\partial_j\phi_A)\right].
$$
The constant $-8$ allows a regular clock solution in the displayed examples. It has no measured significance. Integrate with coordinate cell volume $a^3$. Cell momenta include that factor and the usual factor two for independent off-diagonal metric coordinates. Use centred differences on a torus in the Christoffel formula, and again in
$$
R=h^{ij}(\partial_k\Gamma^k_{ij}-\partial_j\Gamma^k_{ik}
 +\Gamma^k_{k\ell}\Gamma^\ell_{ij}-\Gamma^k_{j\ell}\Gamma^\ell_{ik}).
$$
The numerical trace derivative uses the transposed free indices in the second term, which gives the identical scalar by symmetry of $h^{ij}$. Write $`S=h^{-1}(N\,dM-M\,dN)`$. For a direct comparison compute
$$
D_S=\int(\pi^{ij}\mathcal L_S h_{ij}+\sum_A P_A S^i\partial_i\phi_A).
$$
Use the same centred differences and quadrature. On smooth positive data and smooth smears the commutator symbol must be
$$
D_S+4\alpha\int v S^i\partial_i\mathrm{tr}Y +O(a^2).
$$
The extra term follows by inserting $`2\alpha\,\mathrm{tr}Y\,h`$ in the [curvature variation](../Joint-Geometry/Curvature.md). Consistency follows directly by varying the potential rather than expanding the finite bracket in distributions. Denote the two configuration velocities by

```math
U_h=2hXh+(-1+2\alpha)\mathrm{tr}Y\,h,\qquad U_A=q_A.
```

The entire classical mesh bracket is $dV_N[M U]-dV_M[N U]$. Smooth translated differences approximate continuum derivatives at second order including in lower derivative norms. The same estimate holds on taking these variations, products, smooth inverses and periodic quadrature. Bounds require enough derivatives uniformly bounded and eigenvalues uniformly away from zero. The finite identity above carries this estimate to the Weyl symbol at fixed $\hbar$.

The [program](../../collection/Quantum-Slice/mesh.py) differentiates the potential via small imaginary perturbations on the analytic branch. It uses a non-diagonal inhomogeneous metric, all tensor components, a tilted trial clock off the constraints, and two runs with the loads solved. In the last two, use three unit winding rods with gradients $\partial_i\phi^j=\delta_i^j$ and constant initial clock. Solve the spatial relation with the discrete adjoint
$$
P_i=2\delta_j(h_{ik}\pi^{jk})-\pi^{jk}\delta_i h_{jk},
$$
then solve $C=0$ on the positive clock branch. This makes the tested spatial generator vanish to rounding accuracy. Per unit coordinate volume the resulting brackets are

| Points per axis | Einstein coefficient | Changed coefficient $\alpha=0.1$ | Independently calculated extra term |
|---:|---:|---:|---:|
| 8 | 0.00093378 | 0.02059804 | 0.01959315 |
| 16 | 0.00034234 | 0.02327242 | 0.02290718 |
| 32 | 0.00009381 | 0.02390043 | 0.02380053 |

These are manufactured initial data and discrete symbol evaluations. A zero of classical constraints in phase space does not define a quantum state solving operator constraints.

## 3. What can be said about states?

Both the bracket and the comparison symbol are linear in momenta. For a real vector field $Z$ the corresponding Weyl expression is $`-i\hbar(Z\cdot\partial+\tfrac12\mathrm{div}\,Z)`$. For a real compactly supported smooth amplitude $u$ and real phase $S$ its expectation on $u e^{iS/\hbar}$ is **exactly** $\int u^2 Z\cdot dS$ by parts. Hence the same estimate applies to normalized packets whose configuration support and momentum densities from the phase gradient obey the uniform smooth family conditions. This is a nonempty mathematical test class. For example take a linear phase from a fixed smooth momentum density, and support within $e^{-1/a}$ per site of sampled smooth configurations. A scaled bump at each mesh point can extend the individual deviations with every fixed derivative uniformly bounded. Such narrow amplitudes can cost unbounded kinetic energy. No uniform physical preparation budget follows.

## 4. A counterexample with bounded excitation energy

Restrict to one scalar on a fixed periodic line, even $n$ sites with $a=2\pi/n$. Use the same centred difference $\delta$, the smears $\cos x,\sin x$ and

```math
\phi=\sin(kx),\qquad p=\cos(kx),\qquad k\in\{1,n/2-1\}.
```

For $n\ge8$ put $d=\sin a/a$. Both waves give $\delta\phi=d\cos(kx)$ and energy density $(1+d^2)/4$. The discrete spatial target per length is $d^2/2$, whereas the actual bracket is $d^2\cos(ka)/2$. Indeed $N\delta(Mp)-M\delta(Np)=d(p_++p_-)/2$. The high wave reverses the sign. Its discrepancy tends to $-1$. The same differences of means hold in coherent displacements of the nonzero modes because the observables are quadratic with symmetrized mixed terms. The two zero-frequency modes of this centred massless lattice can be kept in identical centred free packets. Excess over the same undisplaced state is bounded.

The [edge construction](Edges.md) avoids this particular failure and reveals a separate one. The [solved clock](Tilt.md) has its own quantum correction because elimination of material momenta changes the kinetic structure.
