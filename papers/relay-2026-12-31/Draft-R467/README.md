# R467 · The same waves at long distances

**Daniel John Murray · The Bounded Observer · Mathematical study for review**

[Plain language](../Where-we-stand-R467.md) · [Previous study](../Draft-R466/README.md)

1. [What supplies a cap?](First.md) A known limit on microscopic shifts bounds the total response. Finite depth cannot copy the original continuous wave step at all phases.
2. [Minimum shifts](Minimum.md) Every incidence acoustic law admits a finite product with optimal integer budgets. Saturation forces a complete one-axis probability curve.
3. [Three ways to compare the models](Settings.md) The four-launch ideal comparison in the minimum proof leads to a seven-launch version with error allowance and a 2,500-launch alternative without prior speed data.
4. [Cost of learning the response](Cost.md) Binary fresh-launch reconstruction has matching upper and lower powers in the shift limit and accuracy.

![The two response curves](Models.svg)

## Replay

Keep all study directories together. From this directory use Python 3.11.9, NumPy 2.3.3, SciPy 1.16.2 and the prepared Lean project described in [R452](../Draft-R452/README.md).

~~~text
python -B verify.py
python -B verify.py --numeric
python -B verify.py --numeric --lean PATH_TO_PREPARED_FORMAL
~~~

[Manifest](SHA256SUMS.txt) · [Verifier](verify.py) · [Lean](Rigidity.lean) · [Axiom reports](Rigidity-log.txt)

| Check | Code | Output |
|---|---|---|
| Matrix constructions, 120 full derivatives, one incidence example | [budget.py](budget.py) | [log](budget.txt) |
| Rational error probabilities with calibration margins | [odds.py](odds.py) | [log](odds.txt) |
| Rational Fourier contrast and exact binomial comparisons | [contrast.py](contrast.py) | [log](contrast.txt) |
| 522 Fourier differentiation checks | [rule.py](rule.py) | [log](rule.txt) |

The seven Lean statements cover the parallelogram bound, half-turn inequality, saturation and its 99% variant, the even response, the difference formula and the randomized score bound. Complex amplitudes can be viewed as vectors in a real inner product space. The reduction to degree one, full charge theorem, constructions, interpolation, inference costs and statistical guarantees are written arguments. The two rational scripts check the displayed numerical comparisons separately. No laboratory outcomes or external validation are claimed.
