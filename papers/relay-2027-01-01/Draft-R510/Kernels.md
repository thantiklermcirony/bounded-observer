# R510 formal scope

[Main theorem](Faces.md) · [Lean proof](Inside.lean) · [Axiom reports](Inside-log.txt) · [Comparison questions](Questions.in) · [Checker](compare.py)

The declaration **Inside510.Records.jordan** is the main theorem. Its assumptions are the fields of **Inside510.Records** and finite dimensionality over the reals. The structure contains neither a Jordan axiom nor an assumed unit. Its field `split` is a bound on the signed square. The scalar in that bound need not be the weight of the input. The theorem applies to the indicated real normed vector spaces. A choice of norm gives the topology for closedness.

| Lean declarations | Consequence checked |
|---|---|
| faceUnit | The weight has a representing unit with positive weight in a nonzero subalgebra. |
| domAdd, domScale, domTrans, ofDom, own, smaller | Two-sided domination gives nested subspaces. |
| sqPos, sq, prod | A bound on the signed square closes those spaces under the bilinear product. |
| descend, shift, onCone | Maximal subtraction lowers dimension and preserves the defect, so fourth powers agree on the cone. |
| fourth | The quartic identity extends to the full span by finite differences. |
| fourthPair, jordanFromFourth, jordan | Linearization and the adjoint calculation give the Jordan identity. |
| fromIdempotents | A linear functional nonnegative on all idempotents is nonnegative on the record cone. |
| peirceCubic, idempotentSquare, idemPositive, overlap | The Jordan identity yields the cubic relation for multiplication by an idempotent. Pairings of positive records are nonnegative. |
| fullRecord, positiveUnit | Some record dominates all directions. An algebra unit is in the record cone given nonnegative idempotent pairings, supplied by idemPositive. |
| neutral, onlyNeutral | Given a vector of weight one there is a positive normalized reference with constant mean against every normalized positive record and strict minimum self-mean. Only one record has that constant-response property. |
| squareSelection | The integer arithmetic in the two-copy application, conditional on the stated rank and dimension alternatives, including the rank-two choices. |

All 27 targets are checked against the separate question file. Questions contain placeholders used only when producing the comparison side. The solution imports Mathlib, contains no proof placeholders and does not import the questions. The comparator also changes the central Jordan equality to an inequality and checks that this target fails. The tests use the same definitions on both sides. They do not establish that the definitions describe nature.

The link between actual experiments and the mathematical fields, the count by extrema, the use of spectral theory and classification, the tensor argument and the experimental cost analysis are outside this formal proof. The numerical scripts check examples. The notes are prepared with AI assistance and have not received independent scientific peer review.
