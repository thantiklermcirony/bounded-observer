# Replaying R161

[Paper](README.md) · [Manifest](SHA256SUMS.txt) · [Verifier](verify.py) · [Reports](Reach-log.txt)

From an unmodified extracted directory, with assertions enabled, run

```text
python -B verify.py --portable
python -B verify.py
python -B verify.py --lean --browser "/path/to/chromium"
```

The first uses the Python standard library to check all listed hashes, local Markdown links, statement names and saved dependency reports. The second also replays the numerical checks and compares the printed output. The last adds a fresh Lean compilation and Playwright browser checks. The two optional flags work separately. Use a working Lean environment with Mathlib on the import path. The test environment used Python 3.12.14, Playwright, Lean 4.37.0-rc2, Mathlib revision 6ab08a033f29692d52a38863426c26b85ddbd89e and Chromium-based Edge. Exact transcript comparison may flag numerical or compiler differences on other installations.

## Scope

[Reach.lean](Reach.lean) checks 23 statements. The first eleven concern the growth and invariance of subspaces. In particular, **ordered** performs the induction over controls assuming the specified local identities. **allReached** relates this to minimality. For complex spaces use the underlying real space for these inclusions. The other twelve concern the gap, moment identities, the factor detecting an outside slope, the repeat-count interpolation and its error, and the fourth-pulse deficit. None is an axiom about nature.

The analytical detection and visibility arguments, operator calculations converting the data into local identities, perturbation theory, sampling interpretations and supplements are written proofs. Lean does not check the full implication from observations to dynamics. The following are independent checks on examples and finite calculations.

| Replay | Coverage | Record |
|---|---|---|
| [read.py](read.py) | Spectral groups and offsets | [Results](read.txt) |
| [tip.py](tip.py) | Additional state and limiting signal | [Results](tip.txt) |
| [short.py](short.py) | Moment polynomials in three models | [Results](short.txt) |
| [echo.py](echo.py) | Symmetric controls and perturbations | [Results](echo.txt) |
| [finite.py](finite.py) | Return interval and two binomial tails | [Results](finite.txt) |
| [clock.py](clock.py) | Clock variations and common delays | [Results](clock.txt) |
| [loops.py](loops.py) | Preparation by exchanging paths | [Results](loops.txt) |
| [frame.py](frame.py) | Common motion and a coupling seen in the second derivative | [Results](frame.txt) |
| [mixing.py](mixing.py) | Access from a random sequence | [Results](mixing.txt) |

The optional browser replay checks the [interactive example](index.html) at four viewport widths. It compares the displayed probabilities to the formulas, checks conservation of probability across the fourth pulse and exercises every choice of hypothetical failed returns. All examples here are constructed. There are no experimental data in this package.
