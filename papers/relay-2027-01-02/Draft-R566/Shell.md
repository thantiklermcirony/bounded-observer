# A finite shell excludes every two-body Gibbs fit

**R566 · Independent audit of the third reader's 3-D milestone · Written proof with integer certificates**  
[Exact inertia](inertia.py) · [Inertia transcript](inertia.txt) · [Independent calculation](shell.py) · [Results](shell.txt)

**Result.** For the specified twelve-spin cuboctahedron and six-site cut the reduced ground state has rank exactly 48 out of 64. It is outside the closure of the Gibbs states of *every* two-body Hamiltonian on those same six spins, even allowing arbitrary couplings, anisotropy, local fields and arbitrarily large inverse temperature. This rules out the proposed exact finite-cut law. It gives no exclusion in a thermodynamic or continuum limit. The eight-site cube has a different lesson. Single-site polarization was inserted by hand in the supplied diagnostic.

## 1. What was actually tested

I reran an unchanged private copy of the three diagnostics. The source SHA-256 was 5a5de8fc27f33913439c7ab319347d73835af493fb3c96a961a0362a1c794c38. The printed correlations, gaps and fitted fidelities reproduced to the reported precision. The second diagnostic only prints a fit. The third sets two one-site states to opposite pure projectors. It never derives either from a ground state.

Independently use $H=\sum_{ij}\mathbf S_i\cdot\mathbf S_j$ over nearest edges, with $\mathbf S=\boldsymbol\sigma/2$. For the cube add the stated face diagonals at relative strength $g$. At all five sampled $g$ the ground state is a **unique collective singlet**. Every one-site state is $I/2$. The squared staggered moment divided by $8^2$ decreases from $0.3537540$ to $0.1371852$. This second moment does not imply a polarized first moment. A unique ground vector alone encodes no logical qubit.

There is even a family of nontrivial codes with macroscopic squared staggered moment and exact one-erasure protection. Split $n$ spins equally into A and B. Choose spin $s=n/4-1$ on each half, keeping all multiplicities, and couple the halves to total spin zero. Each half has multiplicity $n/2-1$ by subtracting adjacent magnetic counts. On this $(n/2-1)^2$ dimensional code the staggered observable $(\mathbf J_A-\mathbf J_B)^2/n^2$ equals $4s(s+1)/n^2\to1/4$. Every single Pauli has zero compression by a collective half turn, proving the one-site erasure condition. This construction addresses the inference from the measured statistic. It is not asserted to be a ground space of the cube Hamiltonian.

For the shell take all permutations of $(\pm1,\pm1,0)$ with squared edge length two. The cut keeps $100x+10y+z>0$. There is a unique singlet ground state. The singlet and triplet gaps are numerically $0.1164828$ and $0.3826684$. The script's squared fidelity $0.7213867$ at inverse temperature 2.4 uses equal weights on the eight internal bonds. The plane is used only to select sites. A separate trial with weights proportional to midpoint depth gives a numerical local maximum $0.6709984$ versus $0.7214108$ for uniform weights. Neither optimizing the grid nor a guessed profile settles the question.

## 2. Exact parity, uniqueness and support rank

The [integer calculation](inertia.py) uses $`4\mathbf S_i\cdot\mathbf S_j=2\,\mathrm{Swap}_{ij}-I`$ in the sector of bit strings of weight $k$. For an even number of spins each total-spin multiplet contributes once to the middle sector and every positive-spin multiplet also contributes to the adjacent sector. The shell matrix $8H+43I$ has exactly one negative eigenvalue in weight six and none in weight five. Thus the ground state is unique and has spin zero. The analogous cube thresholds for the five couplings are in the transcript.

The implementation separates simultaneous characters of the three coordinate reflections, adding bit complementation at zero magnetization. On each orbit the signed sum of images is either zero or spans the corresponding character line. Normalization is irrelevant to inertia. The dimension sum is checked. Compressed integer matrices are reduced by fraction-free symmetric elimination, with exact divisions, nonzero leading minors and sign changes counting negative pivots. The negative shell direction has character 7, odd under all three coordinate reflections. In particular inversion has sign minus.

Identify opposite sites across the cut. Inversion now exchanges the two halves. The amplitude matrix of the ground state is skew-symmetric. Each six-spin half decomposes into spins $j=0,1,2,3$ with multiplicities $5,9,5,1$. By the singlet condition only equal spins couple. The unique singlet of two copies of an integer spin is symmetric under exchange, as seen from its coefficients $(-1)^{j-m}$ on $(m,-m)$. Inversion therefore makes each multiplicity matrix skew-symmetric. Each odd multiplicity loses at least one rank, so the reduced rank is at most

$$
4\cdot1+8\cdot3+4\cdot5+0\cdot7=48.
$$

For a lower bound [shell.py](shell.py) rounds a numerical ground vector to an integer vector $h$, then independently verifies it. Let $A=8H+43I$, $N=h^Th$, $b=h^TAh$. Integer arithmetic gives $b<0$ and

```math
 10^8\big(N\|Ah\|^2-b^2\big)<b^2 .
```

Since every orthogonal eigenvalue is positive, decomposition of the Rayleigh residual shows that the sine of the angle to the true ground state is below $10^{-4}$. Aligning signs gives Euclidean norm error below $`\sqrt2\,10^{-4}`$ for the normalized vectors. Reshape $h$ across the cut to $M$ and form $R=MM^T$. Exact inertia of $500^2R-NI$ gives 48 positive and 16 negative eigenvalues. Thus the candidate amplitude matrix divided by $\sqrt N$ has 48 singular values above $1/500$. Its Frobenius distance to the true matrix is less than this, proving the required rank lower bound.

## 3. An obstruction independent of the fitting method

Write $\rho$ for the ground-state reduction. On the chosen six sites let $P_e$ swap an arbitrary pair and $B_e=P_e/2-I/4$. Consider the linear map from 15 real coefficients to $[\rho,\sum_e a_e B_e]$ in Frobenius norm. It kills constant vectors by rotation invariance, since the equal-weight sum is a multiple of collective spin squared plus a constant.

**It has no other kernel.** For the rational candidate set $G_{ef}=\langle [R,P_e],[R,P_f]\rangle_F$. Integer inertia verifies positivity of

$$
 G/(4N^2)+\mathbf1\mathbf1^T-(31/1000)^2I.
$$

This bounds the candidate map below by $0.031$ on the zero-sum coefficient space. The density matrices differ in trace norm by at most $2\cdot10^{-4}$ by the pure-state angle bound and partial trace. Commuting their difference with $P_e/2$ gives Frobenius error at most $2\cdot10^{-4}$ per column. Total operator error is at most $`\sqrt{15}\,2\cdot10^{-4}<0.001`$. Hence the true map is bounded below by $0.030$ on that subspace. The same check directly treats the eight internal edges.

Every finite Gibbs matrix $e^{-K}/\mathrm{tr}(e^{-K})$ has full rank. Suppose some sequence of at-most-two-body Hermitian $K$ has Gibbs states approaching $\rho$. Shift the least eigenvalue to zero. If the norms stay bounded along a subsequence a full-rank Gibbs limit follows, impossible. Otherwise divide by the diverging norms and extract a limit $Q\ge0$ with norm one. Its expectation in $\rho$ is zero because the prelimit normalized mean energy is bounded by $`64/(e\|K\|)`$ using $x e^{-x}\le 1/e$. Thus $Q$ annihilates the support.

Average $Q$ over simultaneous spin rotations. The average is positive, has nonzero trace, and still annihilates the support by rotation invariance of $\rho$. Rotations preserve operator degree. The average of each field is zero and the invariant two-index tensor is proportional to $\delta_{ab}$. Consequently the average is a scalar plus a linear combination of the 15 bonds. It commutes with $\rho$, so by the certified kernel it must be $aI+b\mathbf J^2$. A nonzero positive operator of this form can vanish only at the lowest or highest spin, whose total dimensions are 5 and 7. Neither can contain a 48-dimensional support. This contradiction excludes every sequence, and hence proves a strictly positive separation from this class without calculating the optimal fidelity.

## 4. Scope

The conclusion concerns the density matrix on those six spins with no auxiliary system. A two-body Hamiltonian on the **full** shell already produced it by tracing out the other six. The result does not forbid local Hamiltonians with additional degrees of freedom, determine which higher-order terms suffice, or settle a scaling limit. A cuboctahedron is a finite shell with a graph specified in advance. Testing boost covariance requires a growing family, a designated vacuum and cut, a fixed physical generator and controlled comparisons on observables. Neither a unique finite singlet nor one fitted thermal score establishes spontaneous order, a bulk spin liquid or a universal spacetime dynamics.
