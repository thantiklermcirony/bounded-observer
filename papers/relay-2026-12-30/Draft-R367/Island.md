# R367 · Isolating one hidden direction

[Lean proof](Island.lean) · [Axiom report](Island-log.txt)

Given a sum of m vectors indexed by known strengths, the first m power-weighted sums (orders 0 through m−1) recover any vector whose strength is unique. The other strengths may coincide. A zero strength is allowed because order zero is included. The proof subtracts a multiple of the preceding sum to eliminate one unwanted contribution at a time. It works over any field, with no finite-dimensional assumption on the vector space.

For a direct sum of real three-dimensional cross-product algebras, the negative double bracket with a field x multiplies each perpendicular site direction by the squared length of x at that site. The theorem `cross_isolate` shows that any subspace containing the starting sum and preserved by this operation contains the isolated site direction. Coincident squared strengths do not qualify for this argument. The statement concerns exact membership. Small separations may still make numerical recovery unstable.

The separate theorem `at_most_one` treats commuting operators in a ring where 2 is invertible. Each nonzero term must be invertible and admit a local invertible flip that reverses it and commutes with the other terms. If the square of the sum commutes with every operator, at most one term is nonzero. For a nonzero traceless Hermitian qubit term the intended flip is a Pauli direction perpendicular to it. Instantiating these hypotheses on a concrete tensor product and deriving the observable operations from experimental access remain separate steps.

Run from the pinned Lean environment with `lake env lean -j3 -DwarningAsError=true /absolute/path/to/Island.lean`.
