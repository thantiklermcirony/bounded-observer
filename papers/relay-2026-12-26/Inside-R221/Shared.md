# One shared world and a conserved label

**R221 · Analytical construction**

[Guide](README.md) · [Tag test](Tags.md) · [Physical flag](Flag.md)

The word argument in [Tags](Tags.md) looks as though the laboratory needs a separate hidden network for every launched particle. There is a realization with one common network, indistinguishable bosons and a fixed number of single-particle modes as the particle count grows. We charge the local reference as another $m$ excitations. The internal degrees of freedom and collective interactions are real assumptions.

## 1 · Replace labels by a symmetry

Each particle has $n$ degenerate internal states in a space $C$. Call their basis labels colours, without implying any specific gauge interaction. Dynamics on $(A\oplus B)\otimes C$ are $H\otimes I_C$ as in [Leakage](Leakage.md), lifted to $m$ noninteracting bosons by summing over slots on the symmetric power. The initial signal space is $X=\mathrm{Sym}^m(A\otimes C)$ with $\dim A=\dim C=n$. Use a local reference $R=\overline X$, the conjugate space. It can be realized with $m$ other bosons in $n^2$ modes. A change of internal basis $U\in U(n)$ acts on signal colours by $U$ and on the reference by its conjugate.

Define

```math
 \phi_U=n^{-1/2}\sum_{j=1}^n |j\rangle_A U|j\rangle_C,\qquad
 \rho=\int | \phi_U^{\otimes m}\rangle\langle\phi_U^{\otimes m}|\,dU
```

with normalized invariant probability on $U(n)$. Prepare the canonical purification $|\Psi\rangle=\mathrm{vec}(\sqrt\rho)$ in $X\otimes R$, with vectorization $|i\rangle\langle j|\mapsto|i\rangle\otimes|\bar j\rangle$. This is a single finite pure state. The integral specifies its coefficients and does not prescribe a randomized operation during the experiment. The density commutes with colour rotations by invariance of the integral. Thus $|\Psi\rangle$ is invariant under the joint rotation on $X,R$, since vectorization turns conjugation into the joint action. The state and dynamics are independent of the unknown internal basis of the port. The $U$ in the integral can also absorb any unitary change in the laboratory basis by transpose.

The invariance persists at every time under the bare evolution. Split by the number $k$ of particles now in the hidden modes. In sector $k$ the state lies in

```math
 \underbrace{\mathrm{Sym}^k(B\otimes C)}_{\rm hidden}
 \ \otimes\
 \underbrace{\mathrm{Sym}^{m-k}(A\otimes C)\otimes R}_{\rm laboratory}.
```

Write $V_B(U),V_A(U)$ for the respective actions, including the reference in $V_A$. In every sector, $(V_B(U)\otimes I)|\Psi_t\rangle=(I\otimes V_A(U)^\dagger)|\Psi_t\rangle$. This identity will move an apparently inaccessible test into the laboratory.

## 2 · Detect a missing direction without seeing the hidden colours

For a unit colour vector $v$ put $U_v(\theta)=\exp(i\theta |v\rangle\langle v|)$. Integrate the preceding identity over a full turn. On the hidden side the resulting operator $E_B(v)$ projects onto **no particle of colour $v$** since the occupation numbers are integers. On the laboratory side $E_A(v)$ projects onto equality between the surviving occupation of $v$ and the reference occupation of its conjugate. These are orthogonal projectors. Average each over unit $v$ to form two positive operators $D_B,D_A$.

On the evolving singlet the two operators have identical actions. Since they act on disjoint sides, all powers agree on the state by induction. Polynomial interpolation on the union of the two finite spectra transfers the identity to the projectors onto their kernels,

```math
 (P_B^{\rm cert}\otimes I)|\Psi_t\rangle
 =(I\otimes P_A^{\rm cert})|\Psi_t\rangle,\qquad
 P_i^{\rm cert}=\mathrm{proj}\,\ker D_i . \tag{6}
```

In particular the test on the right needs only the surviving particles and the local reference. It commutes with separate number-preserving colour-independent spatial operations on the laboratory signal and reference. It is fixed by $m,n$, with a direct sum over local occupations. At launch the test is false since the hidden space is empty. Equivalently, the two kernel projectors commute with each other and with the other side’s average. Applying one projector to the shared identity puts the projected vector in the opposite kernel, so both projections equal their product on the state. This is the argument formalized in [Record](Record.lean). Spectral interpolation is an existence argument for an exact finite projector. The cost of synthesizing it is discussed in [Flag](Flag.md).

## 3 · Probability of the local certificate

Compute it from the left side of (6) after tracing out the reference. By linearity it suffices to use each product condensate $\phi_U^{\otimes m}$. In the split into surviving and hidden modes, $k$ is binomial with parameter $`\mathrm{tr}\,Q/n`$. Conditional on $k$, the hidden state is the $`k`$th tensor power of the normalized hidden part of the single-particle vector. Its colour density is the normalized $U Q^T U^\dagger$. The reduced colour state on ordered tensor slots is a product of this density. Ordering slots is only a way to compute a permutation-invariant probability on the symmetric space.

On these colour slots the kernel projector is onto the orthogonal complement of the span of $(v^\perp)^{\otimes k}$ over all $v$. Indeed the average of positive projections vanishes on a vector precisely if each projection does, by continuity and full support. This operator commutes with permutations, so restricts to the symmetric joint state. Its range contains every alternating range on $n$ slots because alternation within an $(n-1)$-dimensional space is zero. Every word missing the rarest colour is in the failure space. The two bounds of (2) therefore hold unchanged, including exact one-sidedness. For these bounds we need no equality between the kernel and the alternating span. [Words](Words.md) proves equality and gives an exact finite response.

The converse in [Tags](Tags.md) also applies. For an arbitrary state of $m$ signal bosons with these inert colours and any reference, use first quantization. The orbital one-particle occupation matrix has trace $m$. The weakest input direction can again be chosen with expected occupation at most $m/n$, summing over colours. The tensor-power overlap proof holds on the symmetric subspace. The sharp leading signal cost therefore survives. The particular purification adds $m$ reference bosons. This does not prove an optimal leading coefficient for the combined cost.

For fixed $n$, each of $X,R$ has dimension $\binom{m+n^2-1}{n^2-1}$, polynomial in $m$. There are $n^2$ spatial-colour input modes and $n^2$ local reference modes irrespective of $m$. Each hidden orbital has $n$ colours. This construction replaces separately indexed input tags with internal degeneracy, a correlated initial state and an exactly symmetric interaction. Breaking the colour symmetry is a route to false certification.
