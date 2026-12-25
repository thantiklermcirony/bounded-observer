# Which conserved quantity balances the apparatus?

**R173 · Interacting classical fields** · [R174 guide](README.md) · [Gauge extension](Gauge.md)

Sections 1 through 4 of the earlier Bulk paper are included here as a dependency of the gauge argument. The source edition contains its own examples and replays.

A box can stay put after every closed motion because a mass balances it. That mass need have no simple relation to energy. Even interacting signals with two different speeds can pass such a test.

There is a stronger result in a scalar field class reached by the earlier exchange argument. Allow the apparatus to weigh a **completely unknown local density**. Test its balance only on compact preparations with zero total momentum. If the test works and the fields genuinely mix in the sense below, the equations force one spatial quadratic form for every field and fix its energy current in terms of momentum. This conclusion needs neither an assumed Lorentz transformation nor a prescribed formula for the local density. The ability to measure such a balance is a substantive hypothesis.

## 1. What is tested

Use spatial coordinates on a translation patch, with volume element fixed. For smooth compact perturbations $z$ of one constant vacuum let

$$
 P_i=\int j_i,\qquad
 C^i[z]=\int x^i \rho(\phi,q,k),\qquad D=\partial_t\rho .
$$

The vacuum value of $\rho$ is subtracted. Here $\phi$ lists real scalar fields, $q$ their canonical momentum densities, and $k_i=-\partial_i\phi$. This choice of sign gives $j_i=q^T k_i$ with the standard canonical action. Reversing both scalar momentum-flow conventions leaves the final relation unchanged. We assume a smooth first-order scalar density with no explicit position or time dependence. Its integral is **not** assumed conserved. We neither specify a spatial dot product nor identify $\rho$ with the Hamiltonian.

One operational route to the test has three independently checkable parts.

1. During a short free hold of a zero-total-momentum preparation the platform is uncoupled and remains at rest. The perturbation stays inside the test region.
2. The platform can restore each resulting preparation, including its own internal state. Its measured displacement in the return stage, relative to a zero-duration run, equals a nonzero common scalar factor times $C[z(t)]-C[z(0)]$ up to $o(t)$. The factor can depend on the initial load. This is an endpoint calibration. It can be challenged separately by comparing reloads of spatially translated packets, disjoint pairs and packets with different gradients, using the same density. It uses the actual displacement of the support against an isolated reference.
3. The complete zero-momentum cycle leaves $o(t)$ net displacement. Test this after including the converters, timing device, supports and outgoing radiation.

These conditions imply just the following input to the proof, which can also be tested directly by two short-time balance readings.

$$
 \boxed{\int x^iD=0\quad\text{whenever}\quad P=0.} \tag{1}
$$

A vanishing drift on closed cycles by itself leaves the return stage undetermined. If the service can use an arbitrary history-dependent position correction, step 2 is unjustified. Path independence under reversible cycles would give a function of the whole state. Representability by this first moment of a local density is extra information. The familiar relativistic centre of energy already has a motion law under Poincaré symmetry. [Boyer reviews that direction of implication](https://arxiv.org/abs/physics/0501134). Here the choice of density and the common wave law are questions.

## 2. What a rest reading buys

Assume access to compact data, separated unions, translated packets and momentum compensators in an open range. Only finite disjoint regions are needed. The local time derivative $D$ follows from the isolated field equations. At an instant its integral and first moment add on separated supports. Pair any packet with one of opposite total momentum. Translate just the first packet by a small vector $a$ without touching the other. The difference of (1) gives

$$
 a^i\int D=0 .
$$

Hence **each** packet conserves the integral of $\rho$, including packets with nonzero momentum. Next compare any two packets with the same $P$ using the same compensator. Their first-moment rates agree. Disjoint unions now give an additive law in $P$. Continuity at the origin follows from taking a fixed family of small reference packets varying continuously with $P$. For instance choose a compact scalar bump whose coordinate derivatives are linearly independent as functions. Vary $q$ in their span. Its integrals against $k_i$ realize a neighborhood by inversion of their Gram matrix. The positions of these reference packets have no effect since $\int D=0$.

Local additivity and continuity imply linearity by rational subdivision and passage to limits. In the tested neighborhood a fixed linear map $B$ from spatial covectors to vectors satisfies

$$
 \int D=0,\qquad\int x^i D=B^{ij}\int q^T k_j . \tag{2}
$$

The argument requires compensators and unions inside the measured region and load range. Allow enough slack for arbitrary small local changes of the packets. Plateau values in an interior chart and the first and second spatial derivatives there must be independently accessible subject to gradient compatibility. Outside this range there is no inference.

## 3. Field theorem

Consider the local scalar Hamiltonian density

$$
 H=\tfrac12 q^Tg(\phi)^{-1}q+U(\phi,k),\qquad V(\phi)=U(\phi,0).
$$

The positive matrix $g$ is a metric on **field values**, independent of spatial directions. The gradient energy $U$ is initially an arbitrary smooth function. At $k=0$ require positive directional stiffness

$$
 C(\nu)=\nu_i\nu_j U_{k_i k_j}(\phi,0)>0
$$

for every nonzero spatial covector $\nu$. Use a small contractible chart of field values and a neighborhood of zero loads. Assume smooth local solutions on the free hold and a stationary constant vacuum. Require only that the part of the measured density even under $q\mapsto-q$ be nonconstant. This holds for any nontrivial local density everywhere nonnegative after the vacuum subtraction. Its overall normalization is free.

This kinetic form has a conditional route from R171. Suppose one already has the three-copy exchange, two independent output variations, active affine response and integrated energy equality for compact data as in the packet argument. The equality can be obtained by pairing opposite preparations if the gate commutes with reversal and the energy is even in $q$. To be precise, pair $z$ with $(-q,k)$, assume the combined momentum is preserved and the inverse test is accessible. With no other momentum channels, the bounded-work test in both directions gives zero combined energy change. Reversal makes the two changes identical. For an active variation of the compact data the pure momentum variations are free and longitudinal gradient variations are produced by a potential $\chi\sin(m\nu\cdot x)/m$ with a compact cutoff $\chi$. Differentiating twice at zero amplitude and averaging as $m$ grows tests the active energy Hessian pointwise on the support, by varying $\chi$.

In more detail, let $P_r$ denote the active energy Hessian at input port $r$ and $A$ the active derivative of the gate, constant on the active slice. With passive outputs fixed, $(A^{-1})^T\mathrm{diag}(P_r)A^{-1}$ equals the block diagonal output Hessian. Compare two inputs changing only active entries of port $r$. An off-diagonal block gives

```math
 (A^{-1}_{ri})^T\Delta P_r A^{-1}_{rj}=0\qquad(i\ne j).
```

The two indicated inverse blocks are invertible near an all-nonzero three-port mixing. Thus $P_r$ is constant on that slice. In particular $H_{qq}$ is independent of $q$ and of each $k_i$ by testing the coordinate directions. Evenness removes the linear term in $q$. This argument uses no energy-current identity. Reversal covariance, packet access and a gate acting on the frozen derivative data remain hypotheses. The theorem can instead simply take the displayed kinetic form as input.

**Result.** Equations (1)–(2) imply a positive symmetric spatial matrix $B$ after choosing the overall sign, and a positive self-adjoint endomorphism $L$ on the tangent spaces of field values, parallel for the metric $g$. Up to a spatial divergence one has

```math
 U=V+\tfrac12 B^{ij} k_i^T g L^{-1}k_j,\qquad
 [L,\mathrm{Hess}_g V]=0. \tag{3}
```

Here the Hessian is raised on one index by $g^{-1}$. Suppose the only parallel self-adjoint endomorphisms commuting with this Hessian at every point are scalar multiples of identity. Then $L=\ell I$ with **one constant** $\ell>0$. This is an explicit mixing condition on the field metric and potential. It gives

$$
 \boxed{G^{ij}=B^{ij}/\ell,\qquad
 S^i=H_q^T H_{k_i}=G^{ij} j_j,\qquad
 \omega^2=G^{ij}\nu_i\nu_j\quad\text{in the principal part}.}
$$

The current uses the representative (3). It is the scalar flux identity needed in R171 in coordinates that normalize $G$. Every principal mode has the same quadratic form, including on nonzero backgrounds. A potential can still affect finite-frequency propagation. No Abelian gauge, fermionic or gravitational extension has been assumed proved.

## 4. Proof by varying the momentum of one small part

At each field value choose coordinates on the field chart with $g=I$ and $\partial_\phi g=0$ at that value. These are ordinary metric normal coordinates in the space of scalar labels. The momentum covector $q$ is transformed canonically so $q^T k_i$ is unchanged. All the following local equations are evaluated at the chosen point. The equations before specializing are

$$
 \dot\phi=H_q,\qquad
 \dot q=-H_\phi-\partial_i H_{k_i},\qquad
 \dot k_i=-\partial_i H_q.
$$

Call the variational derivative in $q$ of a local expression $D$ by the name $\mathcal E_q D=D_q-\partial_i D_{\partial_i q}$, with other jets held independent subject to gradient compatibility. Integrating by parts after an arbitrary compact change of $q$ in (2) gives
$$
 \mathcal E_qD=0,\qquad
 \mathcal E_q(x^iD)=x^i\mathcal E_qD-D_{\partial_i q}=B^{ij}k_j.
$$

The first subtraction is essential. It handles the possibility that $D$ is a local divergence without guessing its current. The only spatial derivative of $q$ in $D$ comes from $\dot k_i$. In general coordinates $-D_{\partial_i q}=g^{-1}\rho_{k_i}$. Thus

$$
 \rho_{k_i}=B^{ij}g k_j,\qquad
 \rho=\tfrac12 B^{ij}k_i^Tg k_j+f(\phi,q).
$$

Equality of mixed derivatives makes $B$ symmetric. At the normal point the first equation of variation becomes

$$
 0=\partial_q(f_\phi^T q)
   - f_{qq}(U_\phi+\partial_i U_{k_i}) + B^{ij}\partial_i k_j . \tag{4}
$$

To check this, the term $\rho_\phi^T H_q$ reduces to $f_\phi^T q$. The derivative of the kinetic metric vanishes at the point. The potential force is independent of $q$, and the spatial derivative of $\rho_{k_i}$ contributes $B^{ij}\partial_i k_j$. One must take the spatial derivative before dropping the field dependence of the coefficients.

Vary the symmetric second spatial derivatives so that the variation of $\partial_i k_j$ is $\nu_i\nu_j w$, with arbitrary tangent vector $w$. Equation (4) gives, at **every** tested $k$ and $q$,

$$
 f_{qq}\big(\nu_i\nu_j U_{k_i k_j}(\phi,k)\big)
 =b(\nu)I,\qquad b(\nu)=\nu_i\nu_j B^{ij}. \tag{5}
$$

If $B=0$, positive stiffness at $k=0$ implies $f_{qq}=0$ and $\rho=a(\phi)^T q+W(\phi)$. Evaluating (4) at $q=0$ gives $W_\phi=0$, contrary to the nonconstant even part. So choose one $\nu$ with $b(\nu)\ne0$. At $k=0$ this determines $f_{qq}=b(\nu) C(\nu)^{-1}$ independent of $q$. Choose the sign making it positive. Equation (5) then gives $b(\nu)>0$ in every nonzero direction. In normal coordinates write $L=f_{qq}$. In arbitrary coordinates $L=f_{qq}g$ and $f=\frac12 q^T Lg^{-1}q+a(\phi)^Tq+W(\phi)$. The term $a^Tq$ is allowed in this derivation. We do not infer that the entire measured density equals the energy.

At zero gradients and second spatial derivatives, put $q=0$ in (4). One obtains $\nabla_g W=L\nabla_g V$. With $q=0$ and arbitrary spatial jets the same equation reduces to

$$
 U_\phi+\partial_i U_{k_i}=V_\phi+B^{ij}L^{-1}\partial_i k_j \tag{6}
$$

in the normal chart. In particular the part without second spatial derivatives has to be $V_\phi$ for every $k$.

To see why $L$ cannot turn freely with $\phi$, keep $\nu$ fixed and call $C_{ab}$ the field components of $C(\nu)$. Put $k_i=\lambda\nu_i w$ with $\partial_i k_j=0$. The coefficient of $\lambda^2$ in component $a$ of (6) is

$$
 \left(\tfrac12\partial_a C_{bc}-\partial_b C_{ac}\right)w^bw^c=0.
$$

Here $\partial_a$ differentiates a field coordinate. The sign comes from $\partial_i\phi=-k_i$. Polarization gives $\partial_a C_{bc}=\partial_b C_{ac}+\partial_c C_{ab}$. Add the version with $a,b$ interchanged. Symmetry gives $\partial_c C_{ab}=0$. Since the chart is normal and the point arbitrary, $C(\nu)$ is parallel for $g$. By (5), $C(\nu)=b(\nu)g L^{-1}$, so $L$ too is parallel. Differentiating $\nabla_g W=L\nabla_g V$ and using symmetry of the Hessians now yields the commutator in (3).

The displayed quadratic representative of (3) has exactly the variational derivative (6), as is seen at each normal point where the first field derivatives of $g L^{-1}$ vanish. The difference from $U$ has zero variational derivative. Locally this gives a spatial divergence directly. In a fixed chart subtract a constant field $\phi_0$, set $\xi=\phi-\phi_0$, and evaluate the difference $R$ along $\phi_s=\phi_0+s\xi$, $k_s=s k$. Then
$$
 dR/ds=\xi^T(R_\phi+\partial_iR_{k_i})-\partial_i(\xi^TR_{k_i}).
$$
The first term vanishes and $R(\phi_0,0)=0$. Integrate over $s$ in the small chart. This proves (3) without assuming the absence of null gradient interactions.

If the mixing condition holds, parallel transport makes $\ell$ constant. Substituting (3) gives the stated energy current from local energy conservation. Keeping only the highest derivatives in the field equations gives $\ddot\phi=G^{ij}\partial_i\partial_j\phi$ at principal order. Conversely the common representative admits the balance density $H$ itself with $B=G$. This establishes a conditional equivalence for the field test, without constructing the reload apparatus.
