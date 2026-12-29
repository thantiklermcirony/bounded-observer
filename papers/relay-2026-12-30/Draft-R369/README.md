# Whose clock is it?

**R369 · 29 December 2026 · Local research draft · Mathematical argument and synthetic examples**

[Main argument](Whose-clock.md) · [Continuous record](Stream.md) · [Earlier detector paper](../Draft-R368/Detector.pdf) · [Overview](../Where-we-stand-R369.md) · [Reproduction record](../R369-replay.txt)

A sensor with its own internal clock can make an idle object appear to move. This extension asks which interventions let an observer separate those motions when no detector calibration is available. The result uses two trusted switches that act only on the observed source. Between readings, source and memory must evolve separately by fixed unitaries. Both are allowed to evolve at once.

The key distinction is between mathematical knowledge of all possible records and a fixed set of actual measurements. For a generic pairwise qubit source, the full set of forward two-read correlations identifies the source under the paper's conditions. There is a finite guarantee with a known dimension cap, or a data-dependent stopping rule when every competitor obeys the orthogonal autocorrelation condition. A fixed menu chosen without such limits can be defeated by a sufficiently large detector. Practical finite-noise reconstruction is open.

| Check | Source | Recorded output |
|---|---|---|
| Four blind inversions, including a vanishing signal, a sign reversal and two noncommuting memory actions | [echo.py](echo.py) | [echo.txt](echo.txt) |
| A finite detector that hides every positive wait in a specified menu | [mask.py](mask.py) | [mask.txt](mask.txt) |
| A hidden bit synchronized with the instrument that invalidates the weaker single-stream assumption | [sync.py](sync.py) | [sync.txt](sync.txt) |

### Reproduce

Extract the complete archive so the neighboring R367 and R368 directories remain in place. Run `python -B verify.py` in this directory. The tested versions were Python 3.11.9, NumPy 2.3.3 and SciPy 1.16.2. The verifier checks the manifest, dependencies, local review links and all three outputs. The blind algorithm requests forward words alone. Its inverse matrices are constructed after learning the linear realization.

This is a written extension. No new Lean statements are attributed to it. See R368's [formal scope](../Draft-R368/README.md) for supporting results. AI-assisted analysis and numerical checks await external scrutiny. No real-world measurements are reported.
