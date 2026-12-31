# Which steps were formalized?

[Guide](README.md) · [Paper](Edge.md) · [Three systems](Three.md) · [Lean](Edge.lean) · [Reports](Edge-log.txt) · [Target types](Questions.in) · [Checker](compare.py)

The main formal statement is **Edge505.identification**. Use coordinates in which a direction of minimum purity loss is (1,0). The visible symmetric rates are a, b on the diagonal and d off the diagonal. The drift is (u,2d). The stated assumptions assert the minimum there and u at most a. The conclusion is that the real number satisfying all the positive quadratic slices is unique exactly when a equals u.

| Declarations | Scope |
|---|---|
| leading, bound, form, chord | Nonnegative quadratics, their discriminants, and the chord argument at the minimizing direction. |
| interval, width, outer, tangent, unique | Every point in the inner interval passes all directional inequalities. The outer constraint fixes the tangent value in the equality case. Uniqueness follows both ways. |
| slices, identification | Equivalence with positivity on every two-dimensional compression, followed by the criterion for a unique scalar. |
| comparison, skew, coefficients, covariance | Sign cancellation given a conditional mean, determinant components and the coordinate polynomials for the finite Kraus and Gram formulas. |
| three, coincident, triangle, isolated | Algebra for one error pattern, the pairwise product bound, the finite three-system inequality given its probability relations, and recovery from three additive rates. |

The compact minimum, choice of coordinates and first derivative at that minimum, physical interpretation of the slices, channel construction, completeness of a Kraus representation, conditional measurement laws, passage to continuous time, masking and statistical assumptions remain written arguments. The scripts illustrate and cross-check those arguments. The machine checks apply to the listed statements.

The target file is extracted from the declared theorem types. The comparator uses a temporary statement-only challenge and the compiled solution. No unanswered proofs occur in the solution. The negative control changes the equality in identification to an inequality and requires the altered target to be rejected. All printed axiom dependencies are drawn from propext, Classical.choice and Quot.sound. Two checker implementations test the exported proof against its stated type. Independent scientific review is still needed.
