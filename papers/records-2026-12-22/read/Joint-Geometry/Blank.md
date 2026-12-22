[All studies](../../ORDER.md) · [Original source](../../collection/Joint-Geometry/Blank.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Which extra preparation makes a running clock constrain its own matter?

**[D] Conditional argument for review · 21 December 2026**  
[Guide](README.md) · [Gravity](Curvature.md) · [Lean transport argument](../../collection/Joint-Geometry/Transport.lean) · [Tests](../../collection/Joint-Geometry/transport.py)

A functioning coordinate system usually requires the three rods to point in independent directions. Keeping them independent can conceal a failure in the equations. One way to expose it is to turn off a mark. Another is to keep all rods independent and know one loaded calibration.

## 1. What survived the gravity calculation

Use the translated representative from [the curvature theorem](Curvature.md). In an orthonormal spatial frame write

```math
F=(\beta/\gamma)Q(X)-\gamma R+c,\qquad
Q(X)=\mathrm{tr}(X^2)-\tfrac12(\mathrm{tr}\,X)^2.
```

Here $\gamma\ne0$ and $\beta>0$. The momentum constraint is unchanged. The gravitational bracket flux is $`-2\beta\mathrm{div}\, X`$. For each scalar with shift-invariant Hamiltonian $h(q,W)$, $W=|\nabla\phi|^2/2$, define the residual
$$E(q,W)=h_q h_W-\beta q.$$
On admissible data the entire bracket flux now reduces to $\mathcal L=\sum E(q_i,W_i)\nabla\phi_i$. The clock is included. Preservation of the scalar constraint with a running lapse gives $\mathrm{div}(N^2\mathcal L)=0$.

**[F] Nonzero lapse on patches of independent rods forces every residual to vanish.** Set $\beta=1$, use an ordinary scalar clock with $h_0=q^2/2+W$, and three rods with
$$h_r=\tfrac12(q+aW)^2+W,\qquad a>0.$$
They are regular near zero, with the required weak response. But $E_r=a[W+(q+aW)^2]>0$ at every nonzero gradient. With three independent rods their weighted vector sum cannot be zero. A smooth positive local lapse then exists by solving $`\mathcal L(\log N)=-\mathrm{div}\,\mathcal L/2`$ along integral curves. This satisfies the local first-order running test on every such patch without yielding the usual bracket law. It is no assertion of global time evolution for this counterexample.

## 2. How to test the residual on one spatial line

The following is a test of data access. Use only preparations for which the gravity result applies throughout a local patch. If the prior gravitational domain does not contain these additional data or the matter couplings change there, the conclusion concerns only the accessible connected part.

Take $h=dx^2+b(x)^2(dy^2+dz^2)$ with $b>0$ and the translated $X=t(x)I$ in mixed indices. Put the active field gradient equal to $`g(x)\,dx`$, its momentum per volume equal to $q(x)$ and leave other field gradients zero. Their momentum values, including any background energy, may be constant. The momentum and scalar constraints are ordinary differential equations
$$t'=\tfrac12 qg,\qquad
b''=\frac{b}{4\gamma}\left[\frac{3\beta}{2\gamma}t^2-c-\sum h_i-2\gamma(b'/b)^2\right].$$
Indeed $R=-4b''/b-2(b'/b)^2$ and $Q(tI)=-3t^2/2$. At any chosen point the regular system admits local smooth data for prescribed smooth $q,g$, given appropriate initial $b,b',t$. This is a local construction, with no assumption that a cosmological trajectory visits it.

Only $\mathcal L^x=gE(q,g^2/2)$ remains. Consequently

```math
\boxed{\partial_x\{b^2 N^2 g E(q,g^2/2)\}=0.}
```

Even if $N$ varies transversely, it is nonzero near the marked point. A zero of $gE$ forces $gE$ to be zero along a neighbourhood of the line. Take a path in load space from $g=0$ to the desired gradient. For each point of the path use its local segment as prescribed data. These local realizations may use different metrics and lapses. The zero set of $gE$ along the path is open by this transport argument and closed by continuity. It contains the starting point. Hence it contains the whole connected path. At $g\ne0$ divide by $g$ and at zero take limits. The [formal argument](../../collection/Joint-Geometry/Transport.lean) verifies propagation using only continuity and locally positive weights that can be different on each patch.

Thus **allowing blank gradients and the specified local preparations forces the scalar flux law**, for the rods and clock separately. For a clock test keep its momentum on a regular branch so it is still a clock. When testing a rod, the clock field can be spatially constant with nonzero time rate. For the counterexample in section 1 one can set $q=0$, $g=x$ so the axial flux has a zero and nearby nonzero values. Preservation would require a singular or stopped clock.

## 3. Keep the rods independent

There is a less drastic alternative. Assume **one accessible calibration** $(q_s,W_s)$ with $W_s>0$ and $E_r(q_s,W_s)=0$. For example, a rod even in momentum has such a calibration at $q_s=0$. This is substantive. The counterexample in section 1 has no such point.

Now take $h=dx^2+B_{AB}(x)dy^A dy^B$ for $A,B=2,3$ and $B$ positive definite. The active rod has gradient $g(x)dx$ with $g>0$. Give the other two rods momenta $q_s$ and fields

```math
\phi_A=\delta y^A+f_A(x),\qquad
f'_A=\sqrt{2W_s-\delta^2(B^{-1})^{AA}}
```

with no sum over $A$ and small fixed $\delta>0$. Their gradient norms stay at the calibrated value. All three gradients remain independent. Their momentum currents enter the initial constraints but the extra rods contribute no residual. The clock gradient is zero. With $b^2$ replaced by $\sqrt{\det B}$ the same transport proof along a path from the calibration to a target $(q,g>0)$ forces $E_r=0$. Reaching all positive gradients requires a connected accessible set. For a clock test keep all three rods at the calibration, the first gradient equal to $`\sqrt{2W_s}\,dx`$. Vary the clock gradient from zero and obtain $E_0=0$ wherever accessible.

**Local existence detail.** For these preparations prescribe the three functions $X^{AB}$ freely. The equations of momentum constraint solve for $\partial_x X^{xj}$ with unit leading coefficient. All other terms involve only $X,B,B'$ and the matter fields and their momenta. Choose a smooth trace-free part of $B''$ relative to $B$. The scalar constraint fixes its trace because the principal part of $R$ is $-\mathrm{tr}(B^{-1}B'')$ and $\gamma\ne0$. This is a regular, locally solvable system for $B,B',X^{xj},f_A$. No derivative of a hidden free lapse enters this construction.

The initial $X$ need not be isotropic. At a point with $B=I$, choose the axial direction along an eigenvector of the desired spatial Einstein tensor $Y$. Then $Y_{xA}=0$ as required in this geometry. The formula $Y_{xx}=\det(B'/2)$ follows from the flat transverse leaves and is verified for example by the Christoffel symbols $`\Gamma^x_{AB}=-B'_{AB}/2`$, $\Gamma^A_{xB}=(B^{-1}B')^A_B/2$. Thus $B'$ realizes any axial entry. With $L=B''/2$, the part of $Y_{AB}$ linear in $L$ is $\mathrm{tr}(L)I-L$. The free trace-free part supplies the remaining anisotropy. The trace must already satisfy the energy equation. Access to a sequence of such patches is an input. Blank gradients or vanishing probes may be outside a particular physical observer's accessible region.

## 4. Optional additional sectors and exactly what closes

A separately additive source-free vector probe of energy $U(D^2/2,B_m^2/2,D\cdot B_m)$ has residual

```math
(U_1 U_2-U_3^2-\beta)\,D\times B_m.
```

Here $D$ and $B_m$ denote electric displacement and magnetic induction per volume. We use $D$ equal to the canonical momentum density divided by volume density and $B_m$ the magnetic curl per volume. Take both transverse to the axis, varying only with $x$ in an orthonormal transverse frame. Both satisfy the spatial divergence constraints since their axial components vanish. Every nonparallel Gram pair can be represented in that plane, and the cross product is axial. A path from zero field, with either blank or calibrated references, forces the displayed coefficient to vanish by the same argument whenever that path of initial data is admitted and the gravitational representative is unchanged. A sector with arbitrary direct couplings to curvature is outside this extension.

Once the residuals vanish as functions on the indicated ranges, the lapse bracket before imposing the constraints is the ordinary spatial momentum constraint smeared by $\beta(N\nabla M-M\nabla N)$, modulo Gauss for a vector field. The other brackets are the usual spatial and gauge ones under the stated transformation laws. In that classical local sense, full freedom of lapse in the constraint algebra follows from a weaker requirement plus the stated access. A proof of long-time well-posed solutions, of quantum constraint closure or of preferred physical measurement protocols requires more.

A common flux law does not imply that waves in every loaded material must propagate at the weak-rod speed. [Rod calculations](Rods.md) and the [nonlinear electromagnetic example](../Clock-Sky/Light.md) supply counterexamples. The speed-one normalization in [Ruler](Ruler.md) uses the empty mark.
