# R370 · When an invariant sector must be isolated

[Lean proof](Sectors.lean) · [Axiom report](Sectors-log.txt)

Seven theorems cover the finite complex matrix argument. Let $P=P^\dagger=P^2$ be a projection and $K_i$ a finite family of operators satisfying

$$
\sum_i K_i^\dagger K_i=I,\qquad
\sum_i K_i\sigma K_i^\dagger=\sigma,\qquad
\sigma>0.
$$

Suppose $K_iP=PK_iP$ for every $i$. Nothing in the sector $P$ can leave it. The theorem `invariant_reduces` proves $K_iP=PK_i$ for every $i$, so nothing outside can enter either.

## Proof

Put $Q=I-P$ and $B_i=PK_iQ$. The projection identities and trace preservation give

$$
\sum_i B_i^\dagger B_i=Q-\sum_i K_i^\dagger QK_i.
$$

Taking the trace against $\sigma$ and using stationarity gives $\sum_i\mathrm{Tr}(B_i\sigma B_i^\dagger)=0$. Every term is nonnegative. Positive definiteness forces each $B_i$ to vanish. Lean derives this last implication from the matrix positivity hypothesis.

The proof allows any positive definite stationary matrix, including one with off-diagonal entries between sectors. No trace normalization is needed. The existence of such a matrix and invariance of the proposed sector are assumptions. The result concerns exact equalities in finite dimension.

Run `lake env lean -j3 -DwarningAsError=true /absolute/path/to/Sectors.lean` in the pinned environment.
