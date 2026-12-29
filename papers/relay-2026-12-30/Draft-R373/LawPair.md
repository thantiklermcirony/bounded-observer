# R373 · Testing two path orders from the founding law

[Lean proof](LawPair.lean) · [Axiom report](LawPair-log.txt)

Given two finite indexed lists of paths $L_i,R_i$ and complex coefficients $c_i$, take four tables $G_{AB}(i,j)=W(A_i^\star B_j)$, where $A,B$ range over $L,R$. Define

$$
D = \sum_{i,j}\overline{c_i}c_j
 (G_{LL}-G_{LR}-G_{RL}+G_{RR})(i,j).
$$

Assume the full return function $W$ on a monoid with a product-reversing involution satisfies the founding law. The imported theorem `one_law_iff_quantum` gives a finite matrix representation $Q$ with $`W(g)=\mathrm{tr}\, Q(g)`$. In **every** such representation, writing $X_A=\sum_i c_i Q(A_i)$,

```math
D=\mathrm{tr}((X_L-X_R)^\dagger (X_L-X_R))=\|X_L-X_R\|^2_{\rm HS}.
```

The trace is unnormalized. The complex discrepancy is real and nonnegative. It vanishes exactly when the two represented sums agree. Only the matrices are added. The path monoid need have no addition. Two represented systems agreeing on the four tables give the same answer to this comparison, even in different dimensions.

## Order and preparation

For $L_i=u a_i$ and $R_i=a_i u$, the difference is $C=[Q(u),X_a]$. Thus a zero discrepancy detects exact commutation. Appending a common path $w$ on the right instead tests $C Q(w)=0$. An invertible $Q(w)$ suffices to recover the full commutation test. A singular preparation can hide a nonzero commutator outside its range.

## Scope and verification

The four finite tables suffice to evaluate this comparison. They do not by themselves establish the full law, guarantee laboratory access to the complex cross terms, or specify a calibration or noise tolerance. An observed violation of positivity in exact data would exclude the stated law for those data.

The 14 theorems in `LawPair373` were checked from the pinned formal project with `lake env lean -j3 -DwarningAsError=true` and the absolute path to this file. The log lists each theorem's axiom dependencies.
