# Which conserved quantity balances the apparatus?

**R173 · Interacting classical fields** · [Guide](README.md) · [Exact calculations](bulk.py) · [Results](bulk.txt)

A box can stay put after every closed motion because a mass balances it. That mass need have no simple relation to energy. Even interacting signals with two different speeds can pass such a test. Section 7 gives an explicit example.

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

## 5. A finite way to try to break the law

For constant kinetic metric $I$, the same $L$ must commute with the potential Hessians at **all** loads. A non-scalar symmetric $L$ has orthogonal eigenspaces and all those Hessians must preserve them. Mixed derivatives between different eigenspaces then vanish identically and the potential separates on a product patch. With a curved field metric the same obstruction applies after parallel transport to one tangent space. A finite collection of transported Hessians whose common symmetric commutant consists of scalars suffices to certify mixing. Both the transport and the matrices would have to be known independently.

**Curvature alone can do it.** Take two scalar labels $(s,t)$ with field metric $ds^2+e^{2s}dt^2$ and constant potential. Write $u=\partial_s,\ v=\partial_t$ for the field-coordinate vectors. The metric connection has $\nabla_u u=0$, $\nabla_u v=\nabla_v u=v$, $\nabla_v v=-e^{2s}u$, by the Christoffel formula. Thus $[\nabla_u,\nabla_v]$ sends $u$ to $v$ and $v$ to $-e^{2s}u$. At $s=0$ this is a quarter-turn. A parallel $L$ must commute with the commutator because it commutes with both covariant derivatives. A real symmetric two-by-two matrix commuting with this turn is scalar, so $L$ is scalar throughout the patch. The target metric is hyperbolic, as the substitution $y=e^{-s}$ gives $(dy^2+dt^2)/y^2$. Its curvature mixes the two **field** directions sufficiently to force one spatial wave law under the rest test, even with no potential coupling. There is no inference here that physical space has negative curvature.

For example take two fields, $g=I$, and
$$
 V(x,y)=\tfrac12(x^2+3y^2+x^2y^2).
$$
At vacuum a diagonal $L$ is possible. At $(1,1)$ the Hessian has off-diagonal entry two, forcing both diagonal entries to agree. Any small nonzero $xy$ also works in exact arithmetic. Testing only the linear spectrum misses the obstruction. If the interaction $x^2y^2$ is removed, two genuinely different speeds pass the balance. For two independent wave energies $H_a$ with spatial forms $c_a^2G_0$, the density $\rho=\sum_a H_a/c_a^2$ has first-moment rate $G_0 P$ exactly. The ordinary energy current on counterflows can be nonzero.

There is a finite tolerance for this example. Suppose one measured directional stiffness $C=\mathrm{diag}(1,4)$ at $(1,1)$, normalized $b(\nu)=1$, and wrote $`D_*=V''(1,1)`$. Use spectral norm on these two calibrated field coordinates. If $R=LC-I$, $`\|R\|\le\varepsilon<1`$ and $`\|[L,D_*]\|\le\varepsilon`$, then

```math
 [R,D_*]=L[C,D_*]+[L,D_*]C,\qquad
 \|[C,D_*]\|\le
 \frac{\|C\|}{1-\varepsilon}\big(2\varepsilon\|D_*\|+\varepsilon\|C\|\big).
```

The left side is six and $`\|D_*\|\le6`$. Hence at least one residual is at least $3/35$. This is an algebraic residual bound in these units. It does not estimate second derivatives from noisy displacement records.

The [exact replay](bulk.py) solves the finite linear constraints for a symmetric two-field $L$ and a symmetric two-direction $B$. A one-dimensional kernel in the first two rows of the [results](bulk.txt) leaves an overall rescaling and admits a positive solution. Kernel dimension zero in the next rows excludes any nonzero balance of the required form. In the common example the two covectors $(1,1)$ and $(1,-1)$ give squared characteristic frequencies $11/3$ and $7/3$. Declaring the coordinate directions orthogonal would erase that distinction.

## 6. What the support and the energy convention can hide

For the canonical representative, direct differentiation gives both continuity equations with
$$
 S^i=H_q^TH_{k_i},\qquad
 \Pi_i{}^j=k_i^T H_{k_j}+\delta_i{}^j(q^TH_q-H).
$$
Specifically $\dot H+\partial_iS^i=0$ and $\dot j_i+\partial_j\Pi_i{}^j=0$. The symmetry $\partial_i k_j=\partial_j k_i$ is needed. In a moving region with outward conormal and boundary speed $u_n$, the outward currents per area are $n_iS^i-u_n H$ and $n_j\Pi_i{}^j-u_n j_i$. The stress includes the pressure term even where the local momentum is zero. The energy dipole rate in this region is the integrated current **minus** the first moment of the outward energy current. Excluding a moving support or missing the pressure impulse can invalidate the rest comparison. The proof above uses compact perturbations in a free patch during the hold. Every other part of the process is charged to the return test.

Changing a density by $\partial_i M^i$ shifts its first moment by $-\int M^i$ for compact data, and shifts the corresponding current by $-\partial_t M^i$ up to a divergence-free term. A complete cycle can miss this difference entirely. The calibration must specify the density used at the intermediate cuts. Equation (3) chooses a canonical bulk representative. The raw pointwise current of an arbitrary improved density need not have the displayed form. If the independently calibrated balance is even under $q\mapsto-q$, then $a=0$ and in the mixed case $\rho=\ell H+\mathrm{constant}$ for the chosen representative, by $\nabla_g W=\ell\nabla_g V$. A nonlocal internal dipole, a hidden material current or a higher spatial derivative in the balance falls outside the theorem.

## 7. A closed interacting counterexample without the kinetic restriction

Consider two real phases with $k_A=-\nabla\phi^A$, conjugate scalar deviations $q_A>-1$, and a material body at $X$ with translational momentum $p$ and mass $M>0$. For this example choose ordinary spatial components. Use the autonomous Hamiltonian

```math
 \frac{|p|^2}{2M}+\int\left[
 \frac12\sum_A(1+q_A)|k_A|^2+\frac12 q^T F q+
 h(x-X)(q_1+q_2)^2\right]dx,\qquad
 F=\frac1{25}\begin{pmatrix}52&36\\36&73\end{pmatrix}.
```

Here $h$ is smooth, compact, nonnegative and can couple the body to the fluid. The total is positive near vacuum and translation invariant. The cross entry in $F$ mixes the signals. Away from the body the two linear squared speeds are the eigenvalues of $F$, exactly one and four. This follows by differentiating $\dot\phi=Fq$ and $\dot q=-\partial_i k_i$ at zero load. Ordinary time reversal in this fluid convention reverses the phases and body momentum while leaving densities fixed.

The two integrals of $q_A$ are conserved because $\dot q_A=-\nabla\cdot((1+q_A)k_A)$. The total momentum $p+\int\sum_A q_A k_A$ is conserved. The explicit spatial force on the fields from $h$ is opposite the body's force. For compact phase perturbations $\int k_A=0$. Therefore
$$
 \frac{d}{dt}\left(MX+\int x(q_1+q_2)\right)
 =p+\int\sum_A(1+q_A)k_A=P_{\rm total}.
$$
An internal return up to translation by $\Delta$ changes the quantity in parentheses by $(M+\int(q_1+q_2))\Delta$. For nonzero total weight **every** such zero-momentum cycle must have $\Delta=0$. This argument concerns smooth solutions while the balances hold. It does not require an assertion about existence of arbitrary controllable returns.

Nevertheless the energy current can be nonzero even where momentum vanishes pointwise. Place a compact packet far from the initially resting body, let $k_1=\nabla u$, $k_2=-\nabla u$, and set $q_1=q_2=q=\partial_1u$ with $|q|<1$. The momentum and summed density current both vanish everywhere. The first component of the field energy current is
$$
 S^1=(F_{11}-F_{22})(1+q)q^2 .
$$
Its integral is strictly negative for a nontrivial packet. In one dimension $`u=(1-x^2)_+^3/8`$ gives exactly $-48/1375$ by polynomial integration. The bump is twice continuously differentiable, and smooth approximations retain the strict sign. The same argument with smooth compact $u$ works in three dimensions.

This model has a genuine conserved balance and coupling to a finite receiver. Its weight is **linear** in $q$, and the term $q_A|k_A|^2$ violates the natural kinetic class and the active quadratic conclusion of the earlier exchange test. It is a control for the stronger claim that material closure and interactions alone fix energy transport. It also explains why simply assuming the balanced quantity is energy would prejudge the question.

## 8. What remains to be earned

The result replaces a pointwise energy-current premise by a calibrated rest test for an unspecified local balance plus a kinetic class and a mixing test. The load-dependent metric, potential and spatial quadratic form remain physical choices. There is no derivation from bounded memory alone. The hardest experimental condition is the endpoint calibration for arbitrary compact perturbations. Measuring the return path dependence and checking the local density ansatz are independent tasks. A test limited to one direction, the vacuum Hessian or a single family of repeated shots cannot establish the theorem's hypotheses.

All general implications here are written proofs. The code checks finite algebraic examples, the derivative identity and the counterexample's integrated current. It does not simulate coupled field evolution or verify a physical apparatus.
