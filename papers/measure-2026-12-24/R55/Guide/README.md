# A recorder with no timed carrier exchanges

**R55 · Bringing the guide and the wave into one effective evolution**  
[Guide to the results](../README.md) · [Contact dynamics](../Contact/README.md) · [Scalar Hamiltonian](../Recorder.md) · [Arithmetic](check.py) · [Output](results.txt) · [Lean](Ordered.lean)

The [locality test](../Causal/README.md) rejects reading an extended SWAP pulse as an instantaneous local interaction between two points. Here we remove the carrier SWAP generator entirely. Motion in a one-dimensional guide with a reflecting coincidence boundary carries the label. We include an operator stress of the moving matter in the scalar field calculation. Neither a detector outside the experiment nor a controller announces when two packets meet.

**Conditional result.** In the model specified here the stored bit is correct with probability above **99.95249%** for each sign. The joint norm bound is below $2.28\times10^{-7}$. The result uses a new clock schedule, a different matter Hamiltonian and a regulated coupling to the same scalar field. The strictly local part of the transport law is the free first-order propagation with its coincidence boundary. The **whole** model still uses finite material patches, a momentum regulator on the stress, prescribed guides, and scheduled preparation, sensing, decoding and writing operations.

## 1. Replace a handover with a trajectory

Use $M=10^{13}$, $\mathcal A=10^{60}$, and the [signed pulse pair](../Wave/README.md). Replace each noncentral radial wire by an independent unrolled straight guide, embedded periodically in the same torus. Distance along the guide is a separate coordinate even when the embedding crosses itself. Take three bodies on each sender guide, four on each receiver guide. The [ordered-chamber construction](../Contact/README.md) specifies the propagator and the smooth compact approximate packets. Take the order-eight version in its §5. Use rest orbitals and moving orbitals with nominal momentum ratio $5/4$. The central seeds and one memory remain fixed. No transverse confinement mechanism is derived here.

The label carried by the body of rank two begins at the hub and visits the site during the signal. Only the receiving guides bring it back. Rank is fixed because bodies cannot pass one another. As the free momentum slots exchange in the ordered representation, the label changes its location. This accounts for 29,472 useful encounters and 4,912 crossings between empty momentum slots. The Dirac boundary condition is crucial. A different unitary choice also conserves the normal probability current and fails to take the label to its target.

Use the guide schedule only. First outbound passage through the hub is at $z=5/16$, first inbound pickup at $z=49/16$. No interaction is triggered by these numbers. They determine initial conditions by backward free flight. All other windows follow the [main construction](../Recorder.md). In a live window, replace the intended label operator $B$ on a site or hub wire by

```math
 \sum_{j=1}^{m}\xi(x_j-x_*) B_j,\quad m=3\ \text{or}\ 4 .
```

Here $`x_*`$ is the target coordinate **along the guide**, and $\xi$ is one within radius $1/25000$, zero beyond twice that radius, with values in $[0,1]$. The operator $B_j$ acts on the rank-$`j`$ label. For a two-register encoding operation the seed factor is fixed and the target factor carries this occupancy sum. On the approximate packet support in the active windows only the intended body contributes, with coefficient one. The same holds for products of active profiles. The occupancy masks are uncompressed position multipliers. All exact support statements concern the compact trial path. At material time $z=2$ even the slowest outbound center has passed $0.100$, while every inbound center is below $0.071$ by the [distance check](../Contact/results.txt). Thus the additional crossing on the receiving guide is over before sensing starts. During any crossing the relevant wire's occupancy-controlled couplings are off. The writing gate acts at the hub.

## 2. A free conserved load for a moving guide

In proper background time the free orbital Hamiltonian on a line is
$$
 H(p)=M\sigma_3+(p/b)\sigma_1 .
$$
It is the conformal Dirac generator divided by $b$. Write $u$ for the guide's unit spatial direction, $\mathbf k$ a torus wave vector and $p'=p-\mathbf k\cdot u$. Put $\bar p=(p+p')/2$. For a guide starting at $x_0$ define matrix elements of density, current and stress by the common multiplier
$$
 C_{\mathbf k}\exp(-i\mathbf k\cdot x_0)/(\mathcal A v)
$$
times the following two-by-two matrices, taking the indicated momentum shift,

```math
 e_*=H(\bar p),\qquad (j_*)_i=u_i\bar p I,\qquad
 (\Pi_*)_{ij}=u_i u_j(\bar p/b)\sigma_1 .
```

Here $C$ is the same normalized smooth profile at radius $1/1600$ as in the main calculation. Compress **each stress coefficient** on input and output to $|p|\le1.3M$. Leave the free motion unprojected. This is a chosen regularization of the load, distinct from cutting the matter evolution to a finite band. The stress can have negative contributions since the Dirac Hamiltonian retains both energy branches.

For $`m_*=\mathbf k\cdot u=p-p'`$ the free conservation identities reduce to

```math
 H(p')e_*-e_*H(p)=-m_* \bar p I/b^2,\quad
 H(p')\bar p I-\bar p I H(p)=-m_* \bar p \sigma_1/b.
```

The first uses $`e_*=(H(p')+H(p))/2`$ and $H(p)^2=(M^2+p^2/b^2)I$. The explicit derivative of $`e_*`$ is $-h\bar p\sigma_1/b$. Including the derivative of $1/v$ gives the [two background conservation equations](../Stress/README.md). The compression commutes with free propagation. These identities hold also for a line at an arbitrary angle to a torus wave vector. See [the formal matrix calculations](Ordered.lean).

Sum the one-body coefficients on the antisymmetric orbital space and transform by the unitary restriction to the ordered chamber. Symmetry of the sum preserves that space. Thus the free conservation identities continue through the encounters, without requiring a pointwise force assignment to a named particle at contact. The load is the identity on rank labels. Each coefficient before the common multiplier has operator norm at most $2M$ per body by the compression. With 34,384 orbitals and three standing slots, the previous cap $E=10^5 M$ still applies to the source coefficients. The free Dirac energy of the unprojected motion has no such operator bound. The initial state may use the positive-energy launch of the contact proof. This is a first-quantized effective model with no lower-bound theorem for the full interacting energy.

## 3. Compose the estimates on a single path

Use the [scalar Hamiltonian](../Recorder.md) with these load operators and occupancy-weighted registers. Use its canonical Gaussian launch, with zero mean initial field momentum. In the classical analogy this would set $Q_{\perp,i}=-\mu_i/K_i$. The blank-geometry launch in [the classical clock calculation](../Clock.md) is different. We do not borrow its phase estimate here.

The scalar Hamiltonian's existence argument still applies on the tensor product with the free guide dynamics. The interaction-picture matter coefficients are bounded and strongly continuous. Square summability follows by bounding their norms uniformly on the background interval. Norm continuity of the unbounded free Dirac generator is unnecessary. In particular finite-particle Dyson estimates can be applied in the free propagator frame, avoiding an assumption that every intermediate state lies in the domain of a time-independent Dirac Hamiltonian.

The comparison path is the product of the **approximate** chamber state with the spin and field evolution for perfectly placed rank-two sites. This path need not be normalized at crossings. Its orbital norm is at most one by the Gram bound and is exactly one at the endpoints. Estimate the final vector difference by the initial preparation error plus the integral of the norm of the trial Schrödinger defect. In the free guide frame this is the integrated derivative inequality of [Load.lean](../Load.lean) with an extra initial mismatch. Each orbital replacement costs at most its individual defect by multilinearity. Conformal and proper time give the same integrated defect under reparametrization. The vector bound therefore includes all the following terms, each evaluated on that one path.

1. **Initial preparation and free guide flight.** The [contact estimate](../Contact/results.txt) bounds the total by $1.74\times10^{-8}$. Although the exact projected state has tails, the comparison path has compact orbital support. The tails cost an initial norm difference only. This is why a large active Hamiltonian does not multiply the launch error.
2. **Direct signs and programmed gates.** The occupancy factors select precisely their intended labels during active intervals. The direct gate Hamiltonian and the full signal Hamiltonian without load agree with their trial actions there. At collisions those terms on the affected channel are off. The correct label is obtained without a position-triggered transfer command.
3. **Load driving the field.** The [frequency-weighted estimate](../Mobile.md) applies to any label-independent matter force with the same Fourier coefficient bounds, even on a moving trial vector of norm at most one. It costs at most $197000E/\sqrt{\mathcal A}=1.97\times10^{-7}$. The integrated load self terms have the same bound as in the scheduled design.
4. **Mixed load and signal.** For each contributing guide split the signal into that same wire and all others. The latter commute with that guide's stress and act on the trial path as the ideal profile excluding one term. Its maximum absolute value is bounded by the spatial absolute sum. To bound the load convolved against a scalar test $P$, write the density as the compression of the half anticommutator of $H$ and the position multiplier $`(C*P)(x_0+ux)`$. Each exterior momentum projection commutes with $H$, and $H$ restricted to the projected momenta has norm below $2M$. Thus this convolution costs at most $2M\sup|P|/(\mathcal A v)$ per body. For the same wire, factor its occupancy-weighted label sum outside the spatial integral on its indicated side. Its norm is at most four, even if a load operator has taken the state off the reference support. Both orderings therefore cost at most **five times** the main mixed estimate after averaging. This also covers a central slot.
5. **Field and quadratic costs of the remaining gates.** There are only the two encodings, one decoding and one write. Replace the sum of elementary operator norms by $4[3(N-1)+1]<60000$ and use $w_{\min}=1/8$. The [same bounds](../Recorder.md) then cover the gate drive, gate self-interaction and mixed load-gate terms.

The [exact arithmetic](results.txt) yields total norm error below $2.28\times10^{-7}$. The final failure amplitude for the reference is below $\sqrt{0.000475}<0.021795$. The triangle inequality proves the stated result. Because the endpoint orbital state has norm one and is independent of the sign, the stored probability in that reference is exactly the [wave probability](../Wave/results.txt). We never condition on observing a successful encounter.

## 4. What this resolves and what it leaves

The transfer no longer assumes a timed operator that couples a spatially extended flying packet to a point at the hub. The physical choice has moved to the collision boundary and confinement. The impenetrable boundary transports the labels, while a second allowed boundary in the [scattering calculation](../Contact/README.md) suppresses the desired transfer. Current conservation alone leaves both possible.

The clocked hub gates and sign couplings still act on finite patches. The three-dimensional scalar field remains a reduced model and the momentum projections in the load are nonlocal. The guides here are unrolled lines. A support argument for free propagation alone cannot justify truncating them after adding this load. The free guide conservation laws do not prove exact conservation after control and gravitational interactions. Opposite nominal paths cannot by themselves enforce the exact total momentum constraint in a fluctuating state. The occupancy controls change the work done on the matter. Their microscopic energy supply and clocks remain unspecified. We have no matter model for creating the guides or steering them through one another without cross-talk. The result therefore does not imply strict relativistic locality of every interaction, microscopic derivation of the apparatus or a solution of the full Einstein constraints.
