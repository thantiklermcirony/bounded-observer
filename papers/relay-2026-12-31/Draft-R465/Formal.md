# What the compiler checks

[Lean source](Propagation.lean) · [Axiom reports](Propagation-log.txt) · [Rebuild instructions](README.md)

The central analytic result in Lean is **secondDifference**. Take a complete real normed algebra, and define $\mathrm{flow}(X,t)=\exp(t X)$. Each of $P,M,X$ generates a flow of norm at most one at every real time. For $t\ge0$ the checked result is

```math
 \|\exp(tP)+\exp(tM)-2\exp(tX)\|
 \le t\|P+M-2X\|+
 \tfrac12 t^2(\|P-X\|^2+\|M-X\|^2).
```

The proof differentiates a product joining the two flows, then bounds the sum of the derivatives by the derivative of a quadratic. It does not require commuting generators. Use the complex matrix algebra as a real algebra, with $X=-iD$, $P=-iD_+$, $M=-iD_-$ and $t=|n|$, reversing the generator signs for negative $n$. Unitarity gives the contractivity hypothesis in this application. This substitution, the shift convention and the remaining steps of [Register](Register.md) are on paper.

| Declarations | Checked part |
|---|---|
| arc_velocity, left_contraction, right_contraction, firstDifference, velocitySum, secondDifference | Differentiation and first and second perturbation bounds |
| sequential, distinguish, changed_step | Accumulation of a per-query norm change and its necessary size for a stated separation |
| invisible_link, shortfall | Integer winding and reciprocal strength keeping a unit acoustic contribution with arbitrarily small finite signal, and the converse arithmetic |
| fifth_site, windingEnergy | Optimality inequality from the five-site proof and vanishing of a finite sum with positive coefficients |
| foldedOne, foldedSum | Error bounds on the weighted folded second moment under a pointwise cutoff condition |
| allocation | Ceiling bound on retained query budgets |
| positiveScale, scale_nonnegative | Scalar polynomial step in the dyadic formula and its sign for $0\le y\le4$ |
| alias_sector, echo_bound | Integer alias of a sector frequency and the scalar error-to-probability conversion |

These 20 declarations report only standard Lean axioms. The source does not formalize the whole experiment. Purification and measurement, linking the arithmetic to observables, the five-site classification, Fourier analysis and cost summation, the external estimation algorithm, programmed controls and the complete minimax theorem are written arguments. The scalar echo lemma assumes a bound on the undesired output amplitude. Simulations check selected matrices and do not certify the general results.
