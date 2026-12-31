# Which parts of the dynamics can a reader discover?

**Daniel John Murray · Bounded Observer R538 · Local research edition · 1 January 2027**

The reader knows how to count two kinds of excitation. It has no numerical gap values. Under specified preparation and symmetry conditions it can infer their ratio. Records with identical marginal states can make the inference possible or impossible. An unmeasured record retained from a separate launch can restore it. This is a test of physical access within a chosen model.

## Read the results

| Question | Argument | Computation |
|---|---|---|
| Can one measurement serve all candidate ratios? | [Blind comparison and the three-arm test](Blind.md) | [Matrix checks and simulated decisions](blind.txt) |
| Could a more powerful measurement use far fewer copies? | [Matching upper and lower bounds for two input classes](Cost.md) | [Entropy and trace checks](cost.txt) |
| How should a fixed-width reference distribute its amplitudes? | [Exact optimum for one unknown integer gap](Ladder.md) | [Rational certificates](ladder.txt) |
| What changes if only step counts are available? | [Complementary pairs, the 171-ratio problem and a pairwise readout](Exchange.md) | [All cases and synthetic trials](exchange.txt) |

## Formal scope

The [13 targets](Questions.in) are supporting results. Each of the four modules is checked with warnings as errors.

* [Reader](Reader.lean) proves finite character cancellation and extraction under separation hypotheses, a product factorization, a visibility bound from overlap inequalities and a decision implication.
* [Steps](Steps.lean) proves that the divisibility tests of orders 3, 4, 5 and 7 force equality of the two ratios for positive integer labels of sums at most 23. The lower obstruction using unlabelled cycles through six is a paper proof checked by finite enumeration.
* [RecoveryCost](RecoveryCost.lean) proves two cost implications given the statistical separation and information bounds. The derivation of these premises is on paper.
* [Certificate](Certificate.lean) verifies the finite weighted-square identity and optimization bound given the matrix certificate. The construction of a certificate for every width is on paper.

The quantum measurements, resource assumptions, asymptotic costs and end-to-end physical interpretation are not fully formalized. No external peer review, laboratory realization or priority is claimed. The research includes AI-assisted derivations, code and checking.

## Reproduce

In a trusted extracted copy use Python 3.11 and NumPy 2.3.3. The fixed seeds reproduce the recorded simulations on the tested environment. Other numerical versions may change floating point details.

~~~text
python -B verify.py --numeric
python -B verify.py --numeric --lean PATH_TO_FORMAL --compare
~~~

The second command requires a built [formal project](https://github.com/thantiklermcirony/bounded-observer/tree/main/papers/one-law-2026-12-17/formal) with Lean 4.37.0-rc2, Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e, leanexport, con-leche and con-ron. The two comparison tools check the declared targets and must reject an altered visibility target changing 1/4 to 1/3. This checks fidelity to the statements. The question statements were extracted from the solution sources. Their exports use placeholders only on the question side. The compiled solutions have no placeholders.

[Manifest](SHA256SUMS.txt) · [Verifier](verify.py) · [Comparison script](compare.py) · [Measurement](blind.py) · [Costs](cost.py) · [Weights](ladder.py) · [Repetitions](exchange.py)
