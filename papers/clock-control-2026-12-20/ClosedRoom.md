# Can the measuring room carry its own weight?

[Illustrated guide](A-Room-That-Measures.pdf) · [Receiver](MaterialRead.md) · [Earlier analytic patch](CoupledPatch.md) · [The required gravity tests](WorkAccess.md) · [Exact checks](ClosedRoom.py) · [Results](ClosedRoom.txt) · [Algebra in Lean](RoomRead.lean)

**21 December 2026.** A comparison of two local solutions leaves a difficult question. Can both fit into a finite space with identical exterior initial data once the apparatus is included? In the classical model below they can. Four charged fields defining position and time can also absorb the changes required by the constraints. The same four supply **all 36 independent changes in the stress gradient** allowed by fixed local force. This includes the 25 tests needed by the inverse calculation.

The [receiver paper](MaterialRead.md) uses ten complex fields in total and two real pointer fields in a version with repeated preparations. It gives a conditional test using field readings alone. This construction assumes the equations of motion, the field content and the preparation class. It is a consistency and accessibility result. It cannot derive Einstein's equations from finite observation.

## 1. A compact model

Use [the conventions of the coupled patch](CoupledPatch.md) with coupling one, zero cosmological term and positive unit rest energy and charge for each complex scalar. At the initial time the pointers are blank and their interaction vanishes in a neighbourhood. Work on a unit round three-sphere with reference metric $s$, identified with unit vectors $n$ in four real components. This choice makes the cost of a reference explicit. It is a trial background in three spatial dimensions and says nothing about the topology, curvature or size of the actual universe.

Use a future unit normal $N$. For a complex field $\psi$, write $\pi=D_N\psi$. Its contributions to energy, covariant normal-spatial stress and charge are

```math
 \rho=\tfrac12(|\pi|^2+\gamma^{ij}\mathrm{Re}[(D_i\psi)^*D_j\psi]+|\psi|^2),
 \qquad P_i=\mathrm{Re}(\pi^*D_i\psi),\qquad Q=-\mathrm{Im}(\psi^*\pi).
```

Here $\gamma$ is the positive spatial metric, and $D=d+iA$. The spacetime signature is $(+---)$. Use Gaussian time and temporal gauge at the initial event. The Einstein constraints prescribe total $\rho,P_i$ from the metric, its first time derivative and their spatial derivatives. The Maxwell constraint prescribes total $Q$ from the electric divergence. The magnetic identity is automatic with a potential.

At the unperturbed initial slice choose $\gamma=s$, zero extrinsic curvature and zero electromagnetic fields. Give four real initial values $\Phi=n$ to four complex fields. Take $\Pi=D_N\Phi=(4/5)n$. An anchor field $\eta$ has value 1 and velocity $3/5$. Five further complex fields start at zero. The reference gradients contribute three to the sum of squared spatial derivatives. The mass terms contribute two and normal derivatives one. The energy density is three, exactly half the scalar curvature of the spatial sphere. Both $P$ and $Q$ vanish. This is an instant of data, with no assumption of a static solution.

## 2. Solve all five constraints point by point

**[P]** In a neighbourhood of this initial slice prescribe smooth gravitational and electromagnetic data freely, including the metric velocity and electric field. Prescribe the anchor and five additional fields and their velocities. Prescribe the four initial values $\Phi$ as a real map whose three spatial derivatives are linearly independent. All perturbations can be supported in a specified small ball.

Subtract from the five required totals all contributions except the four fields $\Phi$. Call the remainders $\rho,P,Q$. Let $J_i=\partial_i\Phi$, $L_{ij}=J_i\cdot J_j$, and let $n_\perp$ be the unit normal of this three-frame in the four-dimensional **field component space**, with the sign continued from $n$. All dots here are the real inner product supplied by the kinetic terms. Solve

```math
 \begin{aligned}
 Y &=\sum_{ij}J_i(L^{-1})^{ij}(P_j+Q A_j),\\
 G &=\gamma^{ij}(L_{ij}+A_i A_j|\Phi|^2),\\
 B &= 2\rho-|Y|^2-Q^2/|\Phi|^2-G-|\Phi|^2,\\
 \Pi &= Y+\sqrt{B}\,n_\perp-i Q\Phi/|\Phi|^2 .
 \end{aligned}
```

Indeed $Y\cdot J_i=P_i+QA_i$. The imaginary part supplies precisely $Q$ and contributes $-QA_i$ to the stress. Orthogonality of the real components makes the remaining energy equation the displayed square. At the reference slice $B=16/25$. A uniform open neighbourhood on the compact slice has $B>0$ and $L$ invertible. No negative-energy bath or inverse elliptic solve has been introduced. Smoothness and support follow from the pointwise formulas. At a point with $|\Phi|=1$, [RoomRead](RoomRead.lean) checks the energy algebra and one sufficient margin. Different choices of normal momentum outside this positive branch are not classified.

**Why the boundary can agree exactly.** In a normal chart near the north pole specify any sufficiently small finite perturbation of the freely chosen data by a Taylor polynomial times a fixed smooth cutoff equal to one on a smaller ball. Make the coefficients small **after** choosing the cutoff, so its derivatives respect the uniform margin. Use the formula on the entire slice. Outside the ball all fields, including the compensating velocities, equal the original data. This is possible because the reference matter is present across the slice before any test. The construction would fail where there is no available positive energy or the reference gradients lose rank.

Smooth constrained initial data have a local development in the Einstein–Maxwell–scalar model. See [Rendall, section 2.4](https://arxiv.org/pdf/gr-qc/0001008#page=8) for the local theory with field matter. In wave coordinates and the corresponding potential gauge the reduced equations have a common metric wave principal part. The sources and lower order terms depend on the fields and first derivatives. The divergence identities propagate the constraints as in the [local analysis](CoupledPatch.md). Smooth scalar potential couplings in the receiver leave this principal part intact and are gauge invariant. Finite propagation gives agreement on the common exterior domain of dependence, with the usual identification by initial data. No claim of a geodesically complete evolution is made.

## 3. Preparing every compatible stress gradient

Take an event at the north pole. Use normal coordinates and $A(o)=0$. The four real parts of $D_a\Phi^A$ form an invertible four by four matrix $v_a^A$ at the reference event. This remains true for nearby configurations. Choose the corresponding central velocities real, as explained below. The other fields may have complex gradients. Hold all values and first derivatives fixed and change only the four real scalar Hessians by symmetric trace-free tensors $H^A_{ca}$. They respect the field equations to this order. Set $U_{ca,b}=\sum_A H^A_{ca}v_b^A$.

**[P]** The gradient change $X_{c ab}=\delta\nabla_c T_{ab}$ at fixed lower geometry and electromagnetic data is

$$
 X_{c ab}=U_{ca,b}+U_{cb,a}-g_{ab} g^{de}U_{cd,e}.
$$

It obeys $g^{ca}X_{c ab}=0$. The central current and its derivative remain fixed because the four fields and the changes of their Hessians are real at the event. Contributions from the unchanged potential derivatives cancel. Conversely take any symmetric-in-$`a,b`$ array with this divergence contraction zero. Define

$$
 Y_{c ab}=X_{c ab}-\tfrac12g_{ab}g^{de}X_{c de},\qquad
 U_{ca,b}=(Y_{c ab}+Y_{a cb}-Y_{b ca})/2 .
$$

Then $U$ is symmetric in its first two slots and tracing them gives precisely the divergence contraction of $X$. Substitution recovers $X$. Inverting the frame $v$ gives the four required real Hessians. This is a 36-dimensional isomorphism. It works also at nonzero field strength with the stated data fixed. The [script](ClosedRoom.py) checks all 36 basis images and inverts the 25 specific arrays from [WorkAccess](WorkAccess.md). The 100 resulting linear conditions on the ten by ten inverse response have rank 99, leaving only overall scale at this step. Those tests require changes of the total material gradient. They do not require 25 distinguishable particle species.

**Compatibility with the constraint solve.** At fixed lower data a cubic metric change gives a linear change of $\nabla G$ through its third derivatives. In Gaussian time, varying only the six spatial metric components gives 120 third derivative entries. The contracted Bianchi identity bounds the image by dimension 36. The [integer symbol calculation](ClosedRoom.txt) finds rank 36 modulo 1009. Therefore choose those derivatives to give exactly $X$ with the coupling used here. Leave the potential unchanged through third order. The electromagnetic stress derivative is unchanged. The derivative of the Maxwell equation sees metric derivatives through second order only and the source current derivative is unchanged.

Supply the spatial and one-time derivatives from this prescription to the initial slice. For the real fields supply the desired spatial second derivatives. At the event the algebraic solve fixes the same $\Pi$ as before. Differentiating the solve fixes its first spatial derivatives uniquely on the selected branch. The proposed mixed derivatives obey these differentiated constraints. Their imaginary differences are zero, consistent with the prescribed imaginary velocity since the spatial derivative of the residual charge is unchanged. The scalar evolution determines the final pure time derivatives, giving the desired trace-free change. The spatial Einstein equations and their first derivatives fix the outstanding time derivatives of the metric and the same argument applies to Maxwell. Thus the finite changes are realized in smooth solutions for sufficiently small amplitudes. The proof concerns differences of derivatives with lower data identical. No small-field expansion of the Einstein equation was used.

## 4. An open set of shared lower data

For the following statements also include the small nonzero pilot fields of [the receiver](MaterialRead.md). At the event their fixed first derivatives can be zero. Keep $\eta(o)=1$, $|\eta|=1$ on the initial slice, and $A(o)=0$. Vary the 16 real gradients of the four reference fields. At fixed field values their variation of stress is the trace reversal of the symmetric variation of $v v^t$. This has rank ten for invertible $v$. Their variation contributes no charge current. Vary the four imaginary derivatives of the anchor independently, using a spatial phase and an imaginary velocity. They span four current components. Any simultaneous change in stress can be covered by the first ten directions. The [rank check](ClosedRoom.txt) verifies this triangular argument at a normalized frame.

Consequently nearby target values $R,F,\nabla F$ satisfying the algebraic identities can be realized. Their field equations first specify $T,j$ at the event. The central gradients can meet those values by the submersion just proved. The metric and potential derivatives can realize the specified curvature and electromagnetic data by the two ranks of twenty in [CoupledPatch](CoupledPatch.md). Choose spatial and one-time derivatives accordingly. The pointwise residual charge of the four reference fields is zero, so their velocities are real. Their three tangential projections are fixed by the momentum constraints and the remaining sign is fixed by the nearby positive branch. Thus the central gradients from the submersion survive the global constraint solve. The neighbourhood can be chosen small enough to keep the material coordinates and the receiver matrix invertible. At each such background use the same field content for all tests.

To vary the ten gravitational amplitudes, add the Ricci-free cubic changes of [the wave test](CoupledPatch.md) with unchanged scalar Hessians. The differentiated constraints still hold. For the fourteen electromagnetic tests change only the potential second derivatives by the transverse amplitudes there, fixing $g,R,F,T,j$. Their Maxwell contraction is zero, so the pointwise solve leaves the central sources unchanged. Higher derivatives of the matter can change in the optical test. No discontinuity of a smooth field is needed.

## 5. What is balanced globally?

Total electric charge vanishes on the compact slice by the integrated Gauss constraint. There is in general no distinguished global energy or spatial translation momentum in these geometries. Comparing one integral of energy across preparations would not prove a conservation law.

For equal initial integrated normal energy an optional version uses two disjoint balls. For a pair of preparations put the first perturbation in the north and a transported copy of the second in the south. Exchange the two in the other run. Use the antipodal isometry of the background, reversing the four reference fields as an internal sign change under transport. This leaves the reference configuration unchanged in the overlap, and the algebraic constraint solution transforms accordingly. Keep the anchor sign fixed. The integrals of the scalar energy densities with their proper volume elements now agree by change of variables. The momentum integrals against each rotation of the reference sphere agree as well since the antipodal map commutes with rotations. The anchor distinguishes the two sites through the sign of $`\mathrm{Re}(\eta^*\Phi^4)`$. The matter labels and the north-south selection by the apparatus are physical inputs. Work before signals from the second ball arrive.

This version does not match every internal symmetry charge, or give a process that transforms one initial state into the other. A detector can read a state without having built it. Explaining how a finite device autonomously selects all of these data with a common earlier resource budget remains an additional problem.
