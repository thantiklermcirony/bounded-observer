# Finite quantum inputs for two different measurements

**R591 · Local stress coefficients and autonomous sign transfer**

[Scalar theorem](Probe.md) · [Curved-space algebra check](modes.py) · [Travelling reader](train.py) · [Transfer checks](train.txt) · [Sign code](Signs.md)

A finite list of wave modes can supply every local stress contrast of the scalar calculation in **expectation**. A separate mode construction permits a reader to copy sixty relative signs without changing a coupling during its journey. The two constructions pay different costs. The first needs specially prepared mode functions. The second needs access to delocalized wave pairs. They are not a single experiment accomplishing both tasks.

## 1. One-particle contrasts spanning the scalar test

Work on a fixed local Cauchy region with enough space on the initial slice outside a small ball of interest. Let $u_1,\ldots,u_D$ be real solutions representing the finite Cauchy basis in [Probe](Probe.md), with data cut off inside that ball. For each $u$ make two labelled copies, giving a list $U_i$ of length $2D$. At this stage copies have identical data. The Klein–Gordon symplectic form on the Cauchy slice is

```math
 \Omega(u,v)=\int (u\,\partial_n v-v\,\partial_n u)\,d\Sigma .
```

It is conserved for the given real wave operator. Write $C_{ij}=\Omega(U_i,U_j)$. In a disjoint part of the slice choose $2D$ canonical pairs of real data $e_i,f_i$ satisfying $\Omega(e_i,f_j)=\delta_{ij}$ and all other same-type pairings zero. Smooth disjoint bumps of unit squared integral in position and normal derivative suffice. Set
$$
 R_i=U_i+e_i-\tfrac12\sum_k C_{ki}f_k,\qquad
 I_i=-f_i/2,\qquad w_i=R_i+i I_i.
$$
The pairings of the $R_i$ vanish by antisymmetry of $C$, those of the $I_i$ vanish, and $\Omega(R_i,I_j)=-\delta_{ij}/2$. Thus the complex modes obey
$$
 \Omega(w_i,w_j)=0,\qquad i\Omega(\overline{w_i},w_j)=\delta_{ij}.
$$
In a small causal neighbourhood of the event $w_i$ still equals $U_i$ by finite propagation. This chooses a finite positive subspace of the complex solution space. It does not assume that a preferred global positive-frequency splitting exists. The construction is a preparation convention, and its remote preparation may be expensive.

Quantize just the selected modes, with real field expansion $\sum_i(a_i w_i+a_i^\dagger\overline{w_i})$ in units $\hbar=1$ and subtract the vacuum of these modes by normal ordering. On a single excitation in a normalized mode $w$, the mean quadratic stress is $2T[\bar w,w]$ in polarized notation. This follows by expanding the quadratic expression. Only one creation and one annihilation can contribute. Choose the orthogonal mode labels $i$ from set one and $j$ from set two, with
$$
 |+\rangle=(|i\rangle+|j\rangle)/\sqrt2,\qquad
 |-\rangle=(|i\rangle-|j\rangle)/\sqrt2 .
$$
The two signs have equal occupation probabilities. Their stress difference in the small region is **$4T[U_i,U_j]$**. This includes the diagonal case by choosing the two copies. All terms of the scalar proof are in the span of these differences. The preparations and their stress matrices on the one-particle sector are finite. At order 23 one may take $D=6201$, hence 12,402 labels fitting into 14 abstract qubits. The field profiles, reference conventions, measuring apparatus and their implementation are additional resources. No bound on the cost of realizing them follows from the label count.

An equivalent infinitesimal test at fixed background mixes a specified one-particle density operator into the common reference with weight $s^2$. The stress difference in expectation scales by $s^2$. This supplies the input numbers for [Response](Response.md) **if** mean stress is the source, such trials exist with metric response, and changes of the reference and all other matter obey the same extraction budget. None of these conditions follows from normal ordering in a chosen finite sector. In particular, the construction gives neither a full quantum field theory with local commutators nor a calculation of gravitational stress fluctuations. Reading individual signs without a shared mode convention is a different problem.

## 2. An autonomous transfer conditional on reaching the destination

Use the 60 disjoint blocks with one signal and two reference quanta per block from [Signs](Signs.md). For each block take its invariant relative observable $D_\ell$. Within the fixed-number space its eigenvalues are $0,\pm1$. The projector onto the minus sign is $P_\ell=(D_\ell^2-D_\ell)/2$. Supply a blank, energetically degenerate memory bit per block and define the involution
$$
 V_\ell=I+P_\ell\otimes(X_\ell-I).
$$
This copies the sign while preserving each sign eigenstate. It commutes with the free field four-momentum. For a superposition the reader acquires a correlation. No independent copy of an arbitrary unknown state is made.

Consider a path with vertices $0,\ldots,L$. An excitation carrying the memory starts at zero. Its scalar tridiagonal Hamiltonian $A$ has arbitrary real on-site terms and arbitrary complex forward hopping amplitudes with conjugate reverse hops. On edge $\ell$ replace the forward amplitude by that amplitude times $V_\ell$ and reverse by its adjoint. After edge 60 use identity gates. Add the free field Hamiltonian $F$ everywhere. Everything stays on. This uses the finite path idea of [R589](../Draft-R589/Travel.md) with a commuting contact that admits exact reduction.

Let $W_0=I$, $W_j=V_j\cdots V_1$ and $W=\sum_j|j\rangle\langle j|\otimes W_j$. The whole Hamiltonian equals
$$
 W(A\otimes I+I\otimes F)W^\dagger.
$$
Check the $j,j-1$ block using $W_j W_{j-1}^\dagger=V_j$. The free block is unchanged by commutation. Consequently at any time $t$ the amplitude at position $j$ is exactly

```math
 \langle j|e^{-itA}|0\rangle\, W_j e^{-itF}|\text{input}\rangle .
```

Every return crossing undoes the earlier contact. **Arrival anywhere at or beyond site 60 certifies completion of the readout**, even with arbitrary static path disorder of the scalar kind described above. Arrival is independent of the sign word. No arrival guarantee follows for a broken path. Disorder affecting the gates or the sector degeneracies is a separate physical error.

For a concrete arrival budget take $L=120$, zero diagonal and forward amplitudes $\sqrt{j(121-j)}$ on edge $j$. On symmetric states of 120 qubits the sum of single-site X operators has precisely these matrix elements between normalized weight states, by counting the available flips. Starting at zero, independent rotations give a binomial position distribution with parameter $\sin^2 t$. Thus at the first transfer time $\pi/2$ the endpoint has probability one. Throughout $[\pi/3,2\pi/3]$ the probability of missing completion is at most
$$
 \sum_{j=0}^{59}\binom{120}j(3/4)^j(1/4)^{120-j}
 =1.10572980299\ldots\times 10^{-9}.
$$
The bound uses monotonicity in the parameter and exact rational arithmetic. It is a single arrival probability for all sixty contacts. The number is not a noise estimate for hardware. Later the amplitude returns. A finite reversible path does not retain a permanent completion flag by this mechanism alone.

[The script](train.py) also evolves a 13-position example by direct matrix exponentiation over every input column of a full one-sign and meter sector at three times, three contact positions and four paths. All 432 columns agree with the reduction. The 60-block answer follows from the proof, without simulating its exponentially large Hilbert space.

**Remaining cost.** This Hamiltonian is local along the reader path. Each contact addresses four extended field modes. No implementation with local spacetime contacts, controllable energy cost and negligible gravitational backreaction has been proved. In particular, a position-selective interaction can exchange momentum with its support. The field momentum commutes with these logical contacts, which says nothing by itself about the mechanical momentum of that support. The path and meter would have to be included in the total stress in a physical version.
