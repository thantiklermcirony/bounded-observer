# What balances when there are no momentum coordinates?

**Daniel John Murray · The Bounded Observer · R257 · 27 December 2026 · Draft for independent review**

[Guide](README.md) · [Two systems with the same winding](Pair.md) · [A charged gap with identical ground transport](Neutral.md) · [An interacting zero](Zero.md)

## 1 · Replace spatial coordinates by controls the observer can operate

Take a finite connected graph. Sites carry number operators with integer spectrum. A link transferring one unit acquires a controllable phase and the reverse transfer its conjugate. On a spanning tree, choose a reference vertex and successively rephase each child to remove every tree phase. Each remaining edge carries the phase around its fundamental cycle. With $E$ links and $V$ sites this supplies $E-V+1$ angles. There are fewer effective controls if the couplings or available operations restrict them.

A tree carries no such physical phase. Three independent cycles can give a three-torus of settings even on a small graph with no translations. There is a choice of orientation and a controllable circle on each selected loop. Neither Euclidean distances nor spatial dimension follow from the number of controls. We hold the other settings fixed and work with smooth periodic families. More generally the frame can return by a specified unitary gauge transformation.

**One angle.** A piecewise regular Hermitian response on a closed path returns to the same inertia, the number of positive and negative eigenvalues. With finitely many changes and one-sided inertias, all signed jumps of the positive count sum to zero. Jumps through zero and through infinity both enter. If they coincide one must specify a resolution or count the combined jump. An inertia telescope alone says nothing about propagation.

**Three angles.** Suppose an orthogonal projector $P$ of constant rank is smooth on the parameter torus away from disjoint neighbourhoods of singularities. Use the charge on an outward-oriented boundary surface $\Sigma$,

```math
q(P,\Sigma)=\frac{1}{2\pi i}\int_\Sigma\mathrm{tr}(P\,dP\wedge dP).
```

It is the first Chern integer in this convention. In a local orthonormal frame $U$, the trace curvature equals $d\mathrm{tr}(U^\dagger dU)$. Frame changes contribute the logarithmic derivative of their determinant. Its integral along a seam is $2\pi i$ times a winding, giving integrality. The curvature is globally closed. Stokes on the complement of all the neighbourhoods, whose induced boundaries have the reversed orientations, therefore gives

$$
\boxed{\sum_j q(P,\Sigma_j)=0.}
$$

This covers isolated defects, or groups of defects surrounded by regular boundaries. It does not require each zero to be isolated. If a sheet touches a proposed surface the individual index is undefined there. A twisted boundary degeneracy is a singularity of a family of experiments. It need not be a freely travelling particle.

## 2 · Why the observer's choice of field matters

On a closed regular surface let $\mathcal H$ be a finite Hermitian bundle with a smooth invertible Hermitian operator $H$. The measured channels are an isometry $B$ into $\mathcal H$. Write $`\mathcal C=(\mathrm{im}\,B)^\perp`$ and split

```math
H=\begin{pmatrix}A&V\\V^\dagger&C\end{pmatrix},
\qquad G(z)=B^\dagger(z-H)^{-1}B .
```

Here $C$ is a **compression** to $\mathcal C$, which need not be dynamically invariant. If $C$ is invertible the measured effective operator is

$$
-G(0)^{-1}=S=A-VC^{-1}V^\dagger .
$$

In fact when $H$ is invertible there is a canonical isomorphism $\ker G(0)\simeq\ker C$. It sends $x$ to $H^{-1}Bx$. This lies in the complement when $G(0)x=0$ and its image under $H$ is purely measured. The inverse sends $y$ to $B^\dagger Hy$. Thus a cancellation in the measured response can have a definite mathematical origin while every actual eigenvalue stays clear of zero.

**Index accounting.** For regular $H,C$ on $\Sigma$ write $q_-(H)$ for the first Chern number of its negative subspace, and $q_+(G)$ for the measured positive subspace. Then

$$
\boxed{q_+(G(0))=q_-(H)-q_-(C).}
$$

Indeed the invertible triangular factor $L_s$ gives the path

```math
L_s=\begin{pmatrix}I&sVC^{-1}\\0&I\end{pmatrix},\qquad
H_s=L_s\mathrm{diag}(S,C)L_s^\dagger,\qquad 0\le s\le1 .
```

It joins the block sum to $H$ without closing the surface gap. The negative bundles at the endpoints are isomorphic by transport along the path. Chern numbers add under direct sum and the negative space of $S$ is the positive space of $G(0)$. All operations respect changes of local frame. A sign convention change reverses all three integers together.

If $C$ stays invertible throughout a ball in a smooth decomposition, the measured index counts the full index there. If $H$ is regular throughout the ball, the measured index counts minus the complement's index. If both fail, measuring a single integer does not sort the contributions.

## 3 · Which full space in an interacting system?

Consider a number-conserving many-body system with a simple ground line $L$ of charge $N$ on the surface. Assume positive charge-addition and charge-removal energies at the chosen chemical potential. Its zero-temperature one-particle Lehmann space can be written globally as

```math
\mathcal H=(L^*\otimes\mathcal H_{N+1})\oplus
(L\otimes\overline{\mathcal H_{N-1}}).
```

In a local normalized ground frame $\Omega$, column $i$ of $B$ consists of $a_i^\dagger\Omega$ and $\overline{a_i\Omega}$ in the two summands, with the indicated ground-frame factors. The first column component carries the dual ground vector and the second the ground vector, cancelling the phase choices. The canonical anticommutation relations give $B^\dagger B=I$. The signed excitation operator is the addition energy in the first block and minus the conjugated removal energy in the second. Expanding the resolvent gives the two spectral sums with the correct transposed removal indices.

For fixed ambient Fock sectors the entire negative bundle of this operator has

```math
q_-(H)=\dim(\mathcal H_{N-1})\,q(L).
```

The multiplicity occurs because the whole conjugated removal sector is negative, including unreachable states. The many-body ground line, the full signed excitation bundle and the measured positive Green bundle can therefore give three different answers. In particular, appending unused levels may change the bookkeeping of the full space without changing the measured matrix.

### A positive bridge with an explicit condition

Suppose the adjacent sector has its own simple line $L_{N-1}$ on $\Sigma$. Write $v_i=\langle\Omega_{N-1}|a_i|\Omega_N\rangle$. If the list of amplitudes never vanishes simultaneously, its residue line in the measured coordinates has

```math
q(\mathrm{span}\,v)=q(L_N)-q(L_{N-1}).
```

The map on $`L_N\otimes L_{N-1}^*`$ taking a simple tensor to these matrix elements is complex linear and injective on each fibre. This proves the statement. If the adjacent line extends across the ball its integer vanishes. A single scalar amplitude cannot stay nonzero everywhere on a sphere with a nonzero difference of charges, since that would trivialize the line. A richer list of probes or a second patch is needed. If different final states are unresolved this rank-one assignment needs separate justification.

The residue integer does not determine the transfer energy. [A counterexample](Neutral.md) preserves the wavefunctions of the entire one-particle sector and moves the charge-transfer threshold. A claim about a physical zero-energy pole needs the transfer cost, residue and isolation of the relevant branch. Calling it a spatial Weyl particle additionally requires a controlled relation between the twist parameters, space and propagation, including a suitable large-system limit.

## 4 · What this answers and what remains

[Riwar et al.](https://www.nature.com/articles/ncomms11167) give phase-space Weyl points in superconducting junctions. [Kourtis et al.](https://arxiv.org/abs/1708.04244) use many-body degeneracies in a space containing boundary fluxes. For the distinction between poles and zeros see [Blason and Fabrizio](https://arxiv.org/abs/2304.08180). [Golterman and Shamir, §§2–4](https://arxiv.org/pdf/2603.15985#page=5) require suitable interpolating fields and continuum assumptions for their interacting lattice argument. We are changing the parameter space and constructing tests of the inferences. We do not identify an error in that theorem.

**Answer to the irregular-web question.** A balance of oriented defects survives with appropriate closed control cycles and a common regular projector. The stronger statement that it counts the hands of physical particles still needs proof. Even complete measurements of canonical one-particle fields can give a nonzero local winding with a fixed ground vector and a positive many-body gap, as [the interacting graph](Zero.md) demonstrates. No principle of finite observation supplied here establishes that the universe admits the three independent controls.
