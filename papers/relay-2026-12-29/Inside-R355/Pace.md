# What if each part of the world asks for its own clock?

**R355 · Energy allocation and a weighted graph from the same local timing test**

[The passive field](Field.md) · [Scalar minimization in Lean](Pace.lean) · [Numerical tests](pace.py) · [Output](pace.txt)

Two linked parts cannot generally change their rates independently. Insist on an exact match to every requested rate and the interaction forces their clocks to agree. Allow the smallest total discrepancy in the tracial comparison below and **the best generator and its unavoidable error have different physical meanings**. One apportions energy to the sites. The other defines a graph on them. This calculation does not use a preassigned graph, a dimension or coordinates.

## 1. Test each part with the same standard

Assume finite matter factors indexed by $i$, their full local matrix algebras and a Hermitian generator $H$. A factor is defined here by the operations available to an observer. Obtaining these factors and the dynamics from earlier premises is an open step. Set $\tau$ equal to the trace divided by dimension, and $`\|A\|_2^2=\tau(A^\dagger A)`$. In the programme's finite representation this comparison can be computed by return words for accessible operators and their linear combinations. Selecting which words represent local controls still requires physical input.

Let $q_i$ be proposed changes of rate. Site $i$ asks that the change of the derivative of each of its observables $U_i$ be $iq_i[H,U_i]$, using $i$ as the imaginary unit in that expression. A common perturbation $V$ would give the derivative change $i[V,U_i]$. Compare the two by the average squared discrepancy

```math
\mathcal D(V,q)=\frac12\sum_i\mathbb E_{U_i}\|[V-q_i H,U_i]\|_2^2 .
```

Use a complete equally weighted local unitary test, for example all powers of the cyclic shift times all powers of the diagonal root-of-unity phase. Averaging conjugation by them deletes off-diagonal entries on that site and averages its diagonal. Denote this orthogonal projection by $R_i$. It replaces that factor by the identity times the normalized partial trace. Put $T_i=1-R_i$. Expand the square and average. For any matrix $C$,

```math
\tfrac12\mathbb E_{U_i}\|[C,U_i]\|_2^2
=\|C\|_2^2-\tau(C^\dagger R_i C)=\|T_i C\|_2^2.
```

Scalar rates suffice at first. We can also use Hermitian $X_i$ on a field, with no need for mutual commutation. Compare $V$ with $H\otimes X_i$, acting on matter and field. The local controls act on matter only and the tracial norm includes both systems. This is the case needed to join the calculation to [a dynamical field](Field.md).

## 2. The optimum and the cost it cannot remove

Use the commuting projections $T_i,R_i$ to split $H$ into orthogonal parts with **exact** support $S$,

$$
H_S=\left(\prod_{i\in S} T_i\right)\left(\prod_{j\notin S}R_j\right)H .
$$

The empty part is a scalar. Choose the matter energy origin by removing it. In particular we cannot assign weight to an absolute vacuum energy using these derivative data alone.

**Theorem.** Up to a field-only term the unique least-discrepancy perturbation, and its minimum discrepancy, are

```math
V_*=\sum_i E_i\otimes X_i,\qquad E_i=\sum_{S\ni i}\frac{H_S}{|S|},
```

```math
\mathcal D_*=\sum_{i<j} w_{ij}\|X_i-X_j\|_2^2,\qquad
w_{ij}=\sum_{S\supseteq\{i,j\}}\frac{\|H_S\|_2^2}{|S|}.
```

Take a one-dimensional field and $X_i=q_i$ for scalar clocks. For two-site terms the formulas give the familiar half split of the energy and conductance one half the squared interaction strength. A term on three sites produces three links and a third of the energy at each site. On-site energies affect the source and add no edges.

**Proof.** Project $V$ by the same matter supports, leaving its field part untouched. By orthogonality the only terms at nonempty $S$ are

```math
\sum_{i\in S}\|V_S-H_S\otimes X_i\|_2^2
= |S|\|V_S-H_S\otimes \bar X_S\|_2^2
+\frac{\|H_S\|_2^2}{|S|}\sum_{i<j\text{ in }S}\|X_i-X_j\|_2^2,
```

where $\bar X_S$ is the arithmetic mean on $S$. Expand around the mean. The mixed term vanishes because the centered rates sum to zero. Expanding the remaining pairwise sum gives the second term. [Pace.lean](Pace.lean) proves the scalar identity and uniqueness for each coordinate with ordered pair sums, hence a factor of two in that convention. Summation in an orthonormal Hermitian basis gives the matrix result. The support decomposition and projection argument are written proofs.

Every extra matter-dependent perturbation costs **exactly** $`\sum_{S\ne\varnothing}|S|\,\|V_S-(V_*)_S\|_2^2`$. A perfect fit is possible precisely when the rates agree on every connected component of the weighted graph. Thus exact independent local time rescaling and nontrivial interactions are incompatible in this comparison. The graph is the quadratic cost of asking for different rates.

## 3. An independent route from access to records

Let observers gain access to the factors one at a time in a uniformly random order. With access to a set $A$, the best approximation to $H$ using just their algebra in the same norm is the orthogonal projection $H[A]=\prod_{i\notin A}R_i H$. It contains exactly the components with $S\subseteq A$. Record the new operator made available at the step where observer $i$ joins.

**The mean gain is exactly $E_i$.** For each term $H_S$, the last member of $S$ to join gets the whole gain. Each has probability $1/|S|$ to be last. This is the [Shapley allocation](https://www.cambridge.org/core/books/abs/shapley-value/value-for-nperson-games/1AA9D343DE7A87A97F69E999D329B57A) applied coordinate by coordinate to a projected generator.

There is a useful second relation. For $i\ne j$,

$$
w_{ij}=\langle T_j H,E_i\rangle
=\sum_k\langle T_k E_j,T_k E_i\rangle ,
$$

with the real tracial inner product. Both equalities follow by support orthogonality. In particular the edge weight is the average squared norm of the newly available contribution at $i$ involving $j$. The words **squared norm** apply before averaging over orders. The squared norm of the average would give an extra factor of $1/|S|$ per term.

Both derivations use the same projection and equal treatment of local factors. If observers have unequal weight $\beta_i>0$ in the rate comparison, the share in each support becomes $\beta_i/\sum_{r\in S}\beta_r$, and the contribution to conductance becomes $`\beta_i\beta_j\|H_S\|_2^2/\sum_{r\in S}\beta_r`$. Even a single two-site interaction distinguishes the choices. Equal treatment is an explicit premise. A different factorization can also change the graph. For example the generator $Z\otimes Z$ for two qubits is unitarily equivalent by a controlled bit flip to $I\otimes Z$, whose apparent edge weight in the original site algebras is zero. The local controls matter.

## 4. Measure the graph through short-time comparisons

For a pair $i,j$ choose other sites to retain independently with probability $s$, retaining $i,j$ always, and let $K=H[A]$ for the resulting set. Independently choose two local unitary tests as above. Then

```math
\frac14\,\mathbb E_{U_i,U_j}\|[[K,U_i],U_j]\|_2^2
=\|T_iT_jK\|_2^2 .
```

Apply the projection identity twice, using $i\ne j$. This is also a short-time coefficient. The commutator of the $K$-evolved $U_i$ with $U_j$ starts at zero, and its first derivative is the double commutator times the imaginary unit. Thus one quarter the mean squared commutator divided by time squared tends to the displayed value.

Average over retained sets. Each support containing both sites survives with probability $s^{|S|-2}$. Integrate the resulting function against $`s\,ds`$ on $[0,1]$. The integral is exactly $w_{ij}$. Equivalently sample $s$ with density $2s$ and halve the result. This prescription needs projected dynamics or equivalent reconstruction. Simply forgetting the readings from the other sites after ordinary evolution does not implement $H[A]$.

For a pair Hamiltonian, no intermediate sets are necessary. With higher interactions, a plain double-commutator strength counts every shared term once, losing the divisor. A pure three-site Pauli product of coefficient one and the three pair products of coefficient one each have the same three unweighted pair tests. Their conductances are respectively $1/3$ and $1/2$ on each pair.

The operator expansion is related to [quantum Boolean influences](https://arxiv.org/abs/0810.2435). Short-time interaction strengths and possible choices of factors have been studied in [operational quantum mereology](https://arxiv.org/abs/2212.14340). We fix the factors and ask what changing their clock rates would cost. No priority claim is needed for the projection or allocation identities.

## 5. What would turn the graph into a physical response?

Let $L$ be the Laplacian of the conductances above. A connected graph gives a positive form on zero-sum rates. Denote the projection to that subspace by $\Pi$. In a fixed material state $\rho$ write $e_i=\mathrm{tr}(\rho E_i)$. The change of the material energy under $`gV_*(q)`$ is $g e^\top q$.

**Additional hypothesis.** A dynamical field of clock changes has a static energy price $\kappa/2$ times the minimum tracial discrepancy, where $\kappa>0$ converts the units. Keep the common rate fixed. The variational problem is now

$$
\min_{\sum_i q_i=0}\left(\frac{\kappa}{2}q^\top Lq+g e^\top q\right).
$$

Completing the square gives

```math
\kappa Lq_*=-g\Pi e,\qquad q_*=-\frac{g}{\kappa}L^+e,\qquad
\min=-\frac{g^2}{2\kappa} e^\top L^+e .
```

The common component cannot be inferred from the discrepancy. If the graph is disconnected, impose a reference per component. At nonzero coupling the induced **relative rate** $`gq_*`$ is anticorrelated with the centered source in the quadratic sense. Reversing the sign of both source and response coupling leaves this statement invariant. Entrywise attraction between every pair does not follow from a mean-zero Green function.

With a canonical inertial term $`\mathcal M\|\dot q\|^2/2`$ and this price, normal frequencies are $\sqrt{\kappa\lambda/\mathcal M}$ on modes of $L$ with eigenvalue $\lambda$. The inertia and the identification of a comparison cost with physical energy are **both additional inputs**. One can keep every clock-fit result intact while choosing a different positive stiffness, or a different inertia for each mode. A static observation by itself cannot determine the frequencies.

For a direct connection to [the field study](Field.md), choose a star of matter qubits with $\sqrt2 Z_0 Z_i$ interactions for every leaf $i$ and arbitrary traceless local terms. The fit gives unit conductance on every spoke and puts half of each spoke term at each end. The energy coupling in that field study now coincides with the unique fit modulo field-only terms. Its two-spin field construction realizes the desired projected linear susceptibility and frequencies on this graph. This statement uses its particular field, preparation and calibration. Its long-time error estimate also has a gap requirement and does not automatically apply to a star of arbitrary material bandwidth. On a general pinned graph the finite oscillator approximation gives a different realization.

**A test that could fail.** Infer the conductances from local short-time comparisons, independently of a field experiment. Perturb two different nonconstant modes. After calibrating one scale, their static gains should be inversely proportional to the independently inferred eigenvalues under the price hypothesis. With common inertia the squared frequency ratio should equal the inverse gain ratio. Coupling energy at each place to a spin field can give the same static ratio and a different frequency ratio. Agreement with the two ratios is still weaker than identifying the geometry of physical space or recovering Einstein's equation.

[The numerical replay](pace.txt) uses 16 Hamiltonians on two to five qubits, including many-site terms. It tests direct averaged commutators, the excess loss for displaced generators, all observer orders, twirled pair tests, noncommuting clock readings on a shared spin, and the conditional stationary equation. No energies or frequencies measured in nature enter these calculations.
