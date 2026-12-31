# Formal boundary

[Lean source](Motion.lean) · [Individual reports](Motion-log.txt) · [Replay](README.md)

The file imports Mathlib. Thirty declarations were compiled with warnings treated as errors. Each has an axiom report. These are the checked steps.

| Theorems | Content |
|---|---|
| readableLinear, touch, extract | Affine readability, double root at a unique nonnegative quadratic minimum, extraction of the three coefficient functions |
| oddPart, evenWeight, evenPart, forceScale | Parity argument and positivity of the rational scale |
| forcedShape, oneRead | For bounded even real response and odd imaginary response, a universal readable positive quadratic with exact diagonal zeros forces the rational loss and the forms of both response functions |
| exponentialScore, shapeConverse | Exponential transform identity and zero set |
| energyIdentity, oneBell, detects, exactBell, exactConverse | The resolvent correlation identity on a real inner-product space, dissipation sign and exact agreement implications, given the defining vector equation and the indicated hypotheses |
| phaseCost, sumGap | Single phase and finite weighted bounds given the two elementary phase estimates |
| graphStar, reuseCeiling, clockBias | Scalar steps for star curvature, survival and scaling of a bias |
| fitCurvature, calibration, pairLimit, mixtureError | Scalar positivity, confidence and error implications |
| shrinking, geometricTail | A bounded solution of the geometric second-order recurrence has no growing mode |
| coarsen, discreteRead | Power identity under tick grouping and the discrete score calculation in real coordinates |
| readoutMemory | Counting the dimensions once the growth inequality is given |

The formal proof of the rational shape takes a different route from the dimension count in [Rule](Rule.md). With the three coefficient functions readable, their odd parts must all be multiples of the imaginary quadrature. Comparing the odd parts of $w$ and $x^2 w$ at 1 and 2 forces $w$ to be even. The two even parts then imply the reciprocal-quadratic denominator. The proof formalizes these deductions together in oneRead. Passing from the rational response to a probability distribution by Fourier uniqueness is a written argument. The geometric recurrence is checked after identifying the smaller root.

In [Bell](Bell.md) use the real part of the weighted operator inner product and set $g=L/\lambda$. The formal vector equality is $p-c=z-gz$. The formal statements take this identity as input. They do not construct the resolvent or assume that a physical device realizes it. Complete positivity, extension from swaps to the algebra, dilation, spectral integration, graph classification and the full time bounds remain written proofs. The Python checks do not close these formal gaps.
