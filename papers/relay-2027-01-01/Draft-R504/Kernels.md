# R504 formal scope

[Guide](README.md) · [Source](Keeper.lean) · [Reports](Keeper-log.txt) · [Targets](Questions.in) · [Names](comparator.json) · [Export comparison](compare.py) · [Verifier](verify.py) · [Receipt](../R504-replay.txt)

The main Lean results are **Keeper504.bridge** and **Keeper504.criterion**. The source imports the earlier project's InsideKernel.Tensor context. The algebraic proofs here start from a ring with a real algebra structure and a compatible involution. Faithfulness means strict positivity of a tested square whenever its argument is nonzero. No complex scalar type is required in these theorem statements.

| Declarations | What is formal |
|---|---|
| square, calibrate, together | A polynomial identity for the local test, its zero criterion with a faithful functional, and the symmetric sign formed by two commuting turns. |
| deficit, budget, protect, unilateral, fromReadings | The commutator deficit for one term, its sum for a complete family, and its equality cases. Unilateral action requires commutation with the opposite turn. |
| closedStar, split, orientation, expand, tomography | Decomposition into symmetric local factors and recovery of equality throughout the span of protected products in a specified sign sector. The state support and reversal identities are explicit premises. |
| contrast, normalizing, bridge | Sign averaging and comparison with the idle baseline. The combined theorem starts with two zero local tests, the algebraic two-copy scores, a nonzero reference coefficient and the stated composition premises. It concludes that both turns exist, tested operations preserve them and the sector has the indicated tomography property. |
| energy | A commuting skew generator gives a symmetric operator with the required inverse relation. |
| commuteEcho, noNoise, cost, slope, odd, curvature, criterion | The generator identities and the equivalence between two trace zeros and commutation of every noise operator and the skew generator with the chosen sign. |

The algebra proves what follows **given** those measurement expressions. The physics that realizes the expressions is described in [Keeper](Keeper.md). For example, the scalar paired expression assumes independent identical trials at the two strengths, ideal product measurements and the role assigned to each turn. An implementation may fail those conditions. The proof of sector tomography adapts the symmetric and skew splitting argument from local R503. No conclusion about unrestricted tomography of a mixed pair of sectors follows.

The matrix apparatus, approximate bounds, continuous-time interpretation, spectral theorems, reference production and reuse, fragment access, interval completion and data analysis are written arguments and calculations. Those results are outside the 24 Lean statements. No single Lean proof of the whole programme is claimed.

All printed dependencies are drawn from propext, Classical.choice and Quot.sound. The target file was extracted from the statements. For checking only, the runner makes a separate temporary file with unanswered targets. The solution has no proof placeholders. Two kernel implementations check the export against those targets. The control changes the required conjunction of commutations to a disjunction in criterion and checks that the changed type is rejected. This verifies the relationship between the source and its extracted types. It is not independent scientific peer review.
