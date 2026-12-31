# What Lean checked

[Source](Capacity.lean) · [Reports](Capacity-log.txt) · [Written theorem](Budget.md)

The file works with arbitrary finite complex square matrices. The main theorem **survivalBound** takes three hypotheses. The injected matrix $X$ is positive semidefinite, $`X+BB^*\le I`$, and $`\Re\mathrm{Tr}\, X\le1`$. For a nonempty index type of size $d$ it bounds the sum of $N$ traces by $`d[1-(1-\Re\mathrm{Tr}\,X)^{N/d}]`$. The sum includes the initial injection and $N-1$ subsequent propagations when $N>0$.

| Results | Role |
|---|---|
| detShift, onePlus, detMono | Spectral calculation and determinant comparison, including singular matrices |
| detStep | One matrix update by Schur complement and a positive square root |
| traceReal, prodReserve, detReserve, detMean | Eigenvalue trace, product estimate and arithmetic–geometric means |
| occupancy, available, capacity | Positive occupancy bounded by the identity, determinant recurrence and trace inequality, including unit initial trace |
| shiftSum, survivalBound | Expand the recursion and bound the observed sum |
| telescopes, saturates | Equality calculation if $`X=I-BB^*`$ and $B^N=t I$ for real $t$ |
| thousand | The integer inequality in the two-inspection example |

The 16 reports list only standard Lean axioms. The verifier recompiles with warnings as errors. It rejects proof placeholders in this source and compares every declared theorem's printed report with the transcript.

The clock-to-matrix reduction, monotonicity of the individual probabilities, the $Np$ bound for $d>N$, the unitary realizing equality and the inference from the integer inequality to the level count remain written arguments. The other notes, the probe statistics and the static Hamiltonian results likewise have no full Lean formalization here. Numerical experiments only check selected instances.
