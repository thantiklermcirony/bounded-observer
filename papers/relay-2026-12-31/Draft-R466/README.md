# R466 · When does the observer have enough evidence?

[Plain language](../Where-we-stand-R466.md) · [Theorem](Main.md) · [What Lean checks](Formal.md)

1. [Two launch choices](Trial.md) give a small test of a specific disagreement between polarizations.
2. [One-tick measurements](Observation.md) recover a sequence of positive matrix contributions.
3. [The stopping boundaries](Boundary.md) give the optimal residual uncertainty and the costs of hiding or removing a split.
4. [Two ways to stop](Stop.md) use a calibrated total or a known census. [Deadlines](Deadline.md) require stronger conditions.

![Two diagonal readings and their decision threshold](Diagonal.svg)

## Replay

Keep all study directories together. From this directory use Python 3.11.9, NumPy 2.3.3, SciPy 1.16.2 and the prepared Lean project described in [R452](../Draft-R452/README.md).

~~~text
python -B verify.py
python -B verify.py --numeric
python -B verify.py --numeric --lean PATH_TO_PREPARED_FORMAL
~~~

[Verifier](verify.py) · [Manifest](SHA256SUMS.txt) · [Lean](Census.lean) · [Reports](Census-log.txt)

| Calculation | Script | Output |
|---|---|---|
| All 768 amplitudes of the twisted device | [wave.py](wave.py) | [log](wave.txt) |
| Product tent quadrature | [tent.py](tent.py) | [log](tent.txt) |
| Adaptive scalar-total reconstruction | [stop.py](stop.py) | [log](stop.txt) |
| Hidden repairs and equality cases | [hidden.py](hidden.py) | [log](hidden.txt) |
| First hits and aliasing | [census.py](census.py) | [log](census.txt) |
| Two-setting binomial prediction | [trial.py](trial.py) | [log](trial.txt) |

The trial script uses only the Python standard library. The other examples use synthetic devices. No measurements were taken in a laboratory.
