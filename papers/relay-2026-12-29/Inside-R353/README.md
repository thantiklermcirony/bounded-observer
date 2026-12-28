# Can a system choose how to test itself?

**Daniel John Murray · The Bounded Observer · R353 · 29 December 2026 · Research in progress**

[Read the illustrated paper](Inside.pdf) · [Text and equations](Inside.md) · [Try two experiments](index.html) · [Whole programme](Overview.md) · [Reproduce](Checks.md)

Imagine two people trying to tell whether they have been shown the same signal. They plan to choose who tests it only after it has arrived. Who supplies the choice? A perfectly balanced sequence of settings is useless if the source has a copy.

**One extra reading can reveal an internal source of fair choices.** Compare two steps of the same motion with and without a record halfway through. In the model, recording can raise the chance that a signal changes sides by at most fifty percentage points. Reaching that limit on a calibration covering every direction forces a two-state operation. The middle reading is exactly fair even given the endpoints and all the surviving state outside the protected record. A source can share the apparatus's past without predicting the answer.

The conclusion depends on a sharp two-sided reading, the same reversible tick twice, complete coverage and the stated treatment of records. A device that copies the bit to the source, or a hidden sector the calibration never reaches, can defeat the inference. This is a mathematical result inside finite quantum theory. No laboratory counts or claims of a complete theory of nature are presented.

## One result, three ways to check it

1. **Begin with the starting law.** The [integrated Lean proof](Synthesis.lean) defines the disturbance using sums and differences of the original return numbers. Look for **synthesis** and **at_peak**. They connect the bound, equality, balanced dimensions and exact residual maps in one argument. [See the conditions and a stability estimate](Stability.md). The tensor basis is constructed in Section 3 of the paper.
2. **Try to break the physical implementation.** [A counting obstruction and the smallest two-layer example](Networks.md) separate two ways of moving signals. Any mismatch between site and bond counts rules out universal success in the indicated incidence model. A connected sixteen-site adjacency model attains it. [A book of triangles](Book.md) supplies eight choices in a restricted launch space and an example where uniform counts hide a leak.
3. **Test a consequence.** [R352](../Inside-R352/Share.md) connected two private detector frames to a signal transfer. The new [calibration design](Calibration.md) uses 38,003 attempts in each of two settings of an eight-dimensional selector. Then demand 23 hits from 23 launches on one pair of directions. Under the stated conditions the chance of clearing both stages when transfer is at most 36% is below 0.983%. A failed trial can also reflect a poor source. The price of calibrating the original frames is separate.

## What changes when resources are limited?

| Question | Result within its stated model |
|---|---|
| [Can weaker observations supply many settings?](Types.md) | With the exact square condition, a restricted spectrum and a one-in-a-thousand failure budget, the optimal deterministic fixed block needs 61 transitions for 23 bits or 9,141 for 7,200 bits. |
| [Can an imperfect selector keep trying until it succeeds?](Budget.md) | With any positive error allowance the success rate among completed tests can reach 100% under the null. A deadline and counting all launches restore a quantitative bound. |
| [How far must a fresh choice be kept from the source?](Reach.md) | For a separate ideal-source model at the specified interaction budget, seven boundaries suffice for a 1% target. A six-boundary example fails. Silence alone cannot remove initial correlations. |
| [What does the verdict cost?](Record.md) | A reversible reader of the earlier 2,400 trials needs 2,401 initialized levels with no spare signal directions, or 531 with one per setting. Changing access to departing systems changes the cost. |

The statistical, transport and memory estimates refer to different interfaces. Their error allowances cannot be spent twice. No single physical device implementing every part has yet been verified.

## The connection to gravity

[Which output did the observer keep?](Clocks.md) shows how a clock return can apparently favour one geometry while both outputs together preserve every population in a static model. [Can nearby clocks protect the longest waves?](Modes.md) gives a conditional formula and a counterexample to inferring it from second moments alone. The work identifies what to test in a dynamical web. It supplies no new value of a gravitational constant.

**Next question.** Can the same autonomous motion create the contacts, retain the evidence and produce a lasting response to energy once every outcome is accounted for?
