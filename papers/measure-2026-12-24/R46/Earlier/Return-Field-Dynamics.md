Earlier programme note · Return-Field/Dynamics.md · Links to omitted assets shown as archive paths.

# From a finite return to a coupled field equation

Guide (archive file `README.md`) · Composition theorem (archive file `Composition.md`) · Which dimension? (archive file `Frame.md`) · Cosmological test (archive file `Sky.md`)

**Scope.** This conditional derivation links three questions. What is the energy of a return? Can its own degrees of freedom serve as local coordinates? What happens if different local choices of time advance must preserve the constraints? It derives an Einstein and principal chiral field system within the class below. The class itself requires physical assumptions.

## 1. The extra step after the return theorem

The [project's return theorem](https://github.com/thantiklermcirony/bounded-observer/blob/main/papers/one-law-2026-12-17/formal/InsideKernel/Law.lean) gives finite matrix representations under composition, reversal and positivity tests including exchange. Operations whose undoing is their adjoint give unitary matrices. These can form just a subgroup, possibly finite or trivial.

**Additional matter premise.** A physical setting at each point is a continuously variable comparison $U$ in the full group $U(d)$. Constant changes of input and output calibration $U\mapsto LUR^\dagger$ do not change the energy. We assume a common comparison of neighbouring frames. A position-dependent independent basis choice at each point would require a connection.

Use the Hermitian coframe $\theta=-iU^\dagger dU$ with three spatial currents $A_i=\theta(\partial_i)$. Identify cotangents by the nondegenerate pairing $`\tau(P\,\theta)`$ where $\tau=\mathrm{Tr}/d$ and $P$ is the body momentum per proper volume. This is a coordinate choice for the dual. Compute Poisson brackets in canonical coordinates. The momentum flux covector is $j_i=\tau(PA_i)$. The $A_i$ need not commute. Every tuple occurs at a point, although derivatives of the tuple are constrained.

At fixed gravitational variables, postulate that the energy increment over zero material load obeys Composition (archive file `Composition.md`) for $(P,A_1,A_2,A_3)$. In particular the body momentum is taken to compose by the same tensor sum as the currents. This is a rule on the energy of tuples in the larger matrix space. It does not assert that the tensor product of two settings embeds two independent central phase pairs symplectically. The pullback of a tensor sum of momenta includes cross pairings of the two mean phases. They vanish on traceless variations, and the separate central phases are not recoverable from a tensor product alone. Metric (archive file `Metric.md`) studies the extra resources needed to preserve them.

## 2. The gravitational class

Use three spatial dimensions, a smooth positive metric $h$, canonical momentum density $\pi$, $X=\pi/\sqrt{\det h}$ and spatial scalar curvature $R$. Use the ordinary spatial generator $`\mathcal D/\sqrt{\det h}=-2\mathrm{div}\,X+j`$ with indices moved by $h$. Take a smooth scalar constraint per proper volume depending on $X,R,U,P,A_i$. No momentum derivatives, higher spatial jets, additional constraints, fixed tensors or hidden matter. The broader directional-curvature analysis (archive file `../Common-Cone/Separation.md`) has its own regularity and access hypotheses.

At fixed $X,R$ the constant calibration premise removes dependence on the field value in this frame. Composition forces a quadratic trace form in the remaining material variables. No covariant vector can be built from a single symmetric $X$, the metric and $R$. In a diagonal frame the proper rotations flipping any two axes preserve $X$ and leave no nonzero vector invariant. Thus momentum-gradient terms vanish. Assume a positive definite material form. Divide the entire constraint by the positive coefficient multiplying $z=\tau(P^2)/2$. We obtain a representative
$$
 F=z+f(X,R)+D^{ij}(X,R)Y_{ij},\qquad Y_{ij}=\tfrac12\tau(A_i A_j). \tag{1}
$$
Here $D$ may be anisotropic and dependent on the gravitational load. A regular change of multiplier redefines the lapse. On the constraint surface it preserves the requirement of vanishing smeared brackets since terms differentiating the multiplier are proportional to constraints.

## 3. Actual local tests using the same field

Require arbitrary local time advances to preserve the joint constraints. With $`C[N]=\int N\sqrt{\det h}\,F`$, require $`\{C[N],C[M]\}=0`$ for every smooth local solution of the joint constraints, with smearings compactly supported in its patch. These local solutions must be admissible tests. Global gluing is not proved. This is a dynamical premise stronger than the existence of clocks.

Define $T=F_R$, $A=F_X$ by symmetric tensor contraction and $B=A-\mathrm{tr}(A)I$ in an orthonormal frame. The symmetric matrix $A$ here is distinct from the currents $A_i$. The local bracket coefficient is
$$
 T\nabla_i B^{ij}-B^{ij}\nabla_i T+D^{jk}j_k=0. \tag{2}
$$
For the derivation the differentiated metric variation contains $(\nabla^i\nabla^j-h^{ij}\nabla^2)(NT)$ paired with $M A_{ij}$. Antisymmetrize and integrate once by parts. The product of the two lapse gradients cancels by symmetry. The matter term with a derivative of a lapse comes from the pairing of $P$ and $D^{jk}A_k$ in canonical coordinates. Terms differentiating the coframe carry no lapse derivative and cancel. The remaining integral is (2) against $N\nabla_j M-M\nabla_j N$. Integrate once more. Where $N=0$ its gradient is arbitrary, so the coefficient vanishes pointwise. See also Clock-Sky §3 (archive file `../Clock-Sky/Local.md`).

To produce actual solutions work where $Y>0$, $z=-f-D:Y>0$ and $d^2\ge4$. Initially choose $`\mathrm{div}\,X=0`$ at one point and any prescribed $X,R,Y$ in this open region.

* In normal coordinates $h=e^{2u}\delta$ with $u=du=0$ gives $R=-4\Delta u$ and $\partial R=-4\partial\Delta u$ at the point. Quadratic and cubic jets realize independent curvature and first derivatives. Choose any first derivatives of $X$ near the chosen divergence-free jet.
* Use target normal coordinates at the field value and vectors $v_i=\partial_i U$ with Gram matrix $2Y$. For $H_{ij}=\partial_i\partial_j U$ assign
$$
 \langle H_{ij},v_k\rangle=\partial_iY_{jk}+\partial_jY_{ik}-\partial_kY_{ij}.
$$
This gives the requested derivatives with $H_{ij}=H_{ji}$ since the $v_k$ are independent. Use local polynomial maps in the chart. No independent variation of antisymmetric body derivatives was used.
* In a neighbourhood prescribe $`j=2\mathrm{div}\,X`$. Inverting $2Y$ fixes the component of $P$ along the $A_i$, of squared norm $j^\top(2Y)^{-1}j$. Give the remaining component magnitude $\sqrt{2z-j^\top(2Y)^{-1}j}$ along a smooth local orthogonal unit direction, available since $d^2\ge4$. The root stays regular for small jet variations, shrinking the neighbourhood as necessary. Both constraints hold everywhere on the patch.

Consequently the values $X,R,Y$ and all their first derivatives vary over an open set. Derivatives of $P$ need never be independently prescribed.

## 4. Integrate the consistency test

Use $`j=2\mathrm{div}\,X`$ and vary one spatial derivative at a time in (2). At fixed metric this gives

```math
 T\,dB^{ij}-B^{ij}\,dT=-2D^{jk}dX^i{}_k . \tag{3}
```

The left side is symmetric. Thus $D$ commutes with every symmetric increment, forcing $D=bI$. Test diagonal increments first and then elementary symmetric off-diagonal increments.

On a connected open part with $T\ne0$ we get

```math
 d(B/T)=-2(b/T^2)\,dX .
```

Every independent slot yields $d(b/T^2)\wedge dX^{ij}=0$. Two independent slots make $b/T^2$ constant, say $\rho>0$. Integration gives $B/T=-2\rho X+\lambda I$ with constant $\lambda$ by covariance. The sign-fixed $`T=f_R+b_R\mathrm{tr}\,Y`$ has square $b/\rho$ independent of $Y$, so $b_R=0$. Also $B$ is independent of $Y$. Hence $b_X-\mathrm{tr}(b_X)I=0$ and taking a trace gives $b_X=0$. Both $b$ and $T$ are constants. There is no open part where $T$ vanishes identically by (3) and $D>0$. Each nonzero component with constant $T$ is relatively closed by continuity. This proves the result on the connected accessible domain.

Invert the trace subtraction and integrate. With $`Q(X)=\mathrm{tr}(X^2)-(\mathrm{tr}\,X)^2/2`$ one obtains

```math
 f=T R-\frac bT Q(X)-\frac{\lambda T}{2}\mathrm{tr}\,X+\mathrm{constant}.
```

The linear term is absorbed by $X'=X+\mu I$ for a constant $\mu$, since $`Q(X+\mu I)=Q(X)-\mu\mathrm{tr}\,X-3\mu^2/2`$. This shift of the momentum density is generated by a multiple of spatial volume and leaves its divergence unchanged.

Divide by $\sqrt b$, set $\kappa=\sqrt b$, $K=-T/\sqrt b$ and absorb the constant into $2K\Lambda$. Then
$$
 \boxed{\frac{C_{\rm can}}{\sqrt{\det h}}=
 \frac{Q(X')}{K}-K(R-2\Lambda)
 +\frac{1}{2\kappa}\tau(P^2)+\frac\kappa2 h^{ij}\tau(A_iA_j).} \tag{4}
$$
Substitution gives the bracket current $`-2\mathrm{div}\,X'+j`$. This proves sufficiency for the local bracket test. Choose $K>0$ for positive gravitational kinetic cost on trace-free perturbations. Its magnitude, $\kappa$ and $\Lambda$ remain free. A disconnected branch without such data has not been classified.

## 5. The candidate and its consequences

With signature $(-+++)$ the Legendre transform in the chosen lapse gives the usual Einstein action with principal chiral matter

```math
 I=\int\sqrt{-g}\left[K(\mathcal R-2\Lambda)
        -\frac\kappa2\,g^{\mu\nu}\tau(A_\mu A_\nu)\right]d^4x,\qquad
 A_\mu=-iU^\dagger\partial_\mu U .
```

Indeed $P=\kappa A_n$ along the unit normal, and $X'=K(k^{ij}-\mathrm{tr}(k)h^{ij})$ in the positive normal-derivative convention for the extrinsic curvature $k$. Terms from the momentum translation are time boundary terms. Varying $U$ on the right gives a derivative and a commutator. The commutator drops out of the trace by cyclicity and the symmetric metric contraction. The equations are

```math
 \nabla_\mu A^\mu=0,\qquad
 \partial_\mu A_\nu-\partial_\nu A_\mu=-i[A_\mu,A_\nu],\qquad
 \mathrm{Ric}_{\mu\nu}=\Lambda g_{\mu\nu}
       +\frac{\kappa}{2K}\tau(A_\mu A_\nu) . \tag{5}
```

The second equation is the consistency identity for a unitary field. It is the reason a trace-square law can describe nonlinear interactions. In canonical coordinates the second-order matter principal part is the metric wave operator times an invertible target metric. Its cone agrees with the Einstein wave-gauge cone here. The cone was not imposed in the energy classification.

**What this resolves.** The normalized trace law and consistency of local time changes now work in a common model, using the matter field itself to construct test data. In contrast with the earlier scalar argument (archive file `../Common-Cone/Scalars.md`) the matter classification comes from composition and erasure across finite dimensions. The shorter gravity argument uses only scalar spatial curvature. For classic context see [Hojman, Kuchař and Teitelboim](https://inspirehep.net/literature/113155). No priority claim is made.

**What this rejects.** The target of the previous record model (archive file `../Quantum-Write/Selection.md`) has regions of vanishing curvature and regions of nonzero curvature. The calibration symmetry acts transitively on the new target. Its scalar invariants cannot vary by point. Thus the extra assumptions exclude **both** the old example and its rivals. One cannot keep the engineered gates, call them deduced, and import their performance numbers. Rotor (archive file `Rotor.md`) instead asks what a quantum comparison can retain using the selected metric. Sky (archive file `Sky.md`) and Matter (archive file `Matter.md`) test the price of adopting this matter universally.

**What the assumptions cost.** Exact composition is a law for hypothetical controls of arbitrary finite size, not evidence about devices of all sizes. The centered product rule can be realized kinematically by restricting the second setting to $SU(e)$ and its cotangent to traceless representatives. Then both cross pairings vanish and the product pairing is the sum, locally modulo a discrete kernel. The flag embedding pulls the pairing back with the same dimension weights as the cost. Neither fact forces the energy to respect those operations. Applying the rule at fixed $X,R$ is a choice of an energy representative before the lapse rescaling. The derivation assumes a canonical spatial metric theory, a particular local derivative class and a preparation space. It does not classify higher derivatives, gauge connections, other field spaces or nonlocal dynamics. A single bounded observer is not assumed capable of testing every hypothetical composite.
