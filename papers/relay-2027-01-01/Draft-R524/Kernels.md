# What the machines can check

**R524 · Local research draft**  
[Guide](README.md) · [Manifest](SHA256SUMS.txt) · [Runner](verify.py)

## 42 Lean statements in 13 files

| File | Count | Checked implication |
|---|---:|---|
| [Returns](Returns.lean) | 4 | From the founding Law and two scalar calibration identities to a bound for arbitrary depth. Uses the original representation theorem. |
| [Input](Input.lean) | 5 | Positive linear operations multiplying a common reference by the same scalar give the probability bound and post-saturation state. An abelian reflection inverts itself and reveals a command from two labels. |
| [Fibres](Fibres.lean) | 2 | The predecessor dimension recurrence and the final sum bound force exponential size. |
| [Period](Period.lean) | 2 | Given shift-invariant inner products and a mismatch for each smaller lag, the translated vectors give a dimension bound. |
| [Motion](Motion.lean) | 3 | Reversed conditional score identity, three-reading persistence formula and nonpositivity under ordinary detailed balance. |
| [Pair](Pair.lean) | 2 | Forward and reverse mixture identity for finite relative entropy on the indicated support. |
| [Sectors](Sectors.lean) | 3 | Incompatible readings, separation of time translates and the directed-run dimension bound from their inner product conditions. |
| [Entropy](Entropy.lean) | 3 | Scalar logarithm, entropy witness and support bound. |
| [Window](Window.lean) | 5 | Scarcity from successive losses, bounds on turn mass, two moment estimates and a linear cost inequality. |
| [Score](Score.lean) | 4 | Exponential weights on two indicators, normalization and a finite entropy inequality. |
| [Launch](Launch.lean) | 4 | Counting argument, certainty and two choices of score for imperfect success. |
| [Upper](Upper.lean) | 2 | Combination for the upper branch and logarithm specialization at 16. |
| [Record](Record.lean) | 3 | Prefix loss and a combined bound on the finite classical indicator problem. |

Read [Input.probability and Input.exhausted](Input.lean) with $c=1/k$. The definition of branch lists the last error first. The code assumes the reference identity, monotonicity and the relevant initial operator inequality. The derivation of those inputs for physical measurements, the construction attaining equality and the outgoing carrier account are on paper in [Commands](Commands.md). Similarly, [Record.arrow](Record.lean) takes finite indicator and shift hypotheses, including equal success probabilities. Its hypotheses must be supplied by the trajectory model.

Neither the quantum optimization nor the matrix inequality in [Capacity](Capacity.md) has been fully formalized here. The finite history duality, physical interpretations, experimental design, stopping and reset results and coherent transfer calculations are written arguments. A kernel acceptance certifies a declared implication. It supplies no evidence that nature must obey its premises.

## Reproduce

Extract into a short clean path. From this directory run Python 3.11 with assertions enabled. The numerical run used NumPy 2.3.3. Numerical comparisons use tolerances in the scripts and exact matching of printed reports. A change in libraries or numerical platform may affect rounding.

~~~sh
python -B verify.py
python -B verify.py --numeric
python -B verify.py --numeric --lean PATH_TO_FORMAL --compare
~~~

The last command needs an existing trusted Lean project at PATH_TO_FORMAL with leanprover/lean4:v4.37.0-rc2, Mathlib commit 6ab08a033f29692d52a38863426c26b85ddbd89e and compiled dependencies. Use [the R500 formal project](https://github.com/thantiklermcirony/bounded-observer/tree/main/papers/one-law-2026-12-17/formal) at commit 35ccf440c48e98fc4a19998fc8589fbe3e7cdedc, with InsideKernel.Law built using Lake. The runner checks the exact bytes of the [17 source dependencies](Law-sources.txt). Preserve original line endings. It rebuilds all modules, checks their axiom reports and looks for leanexport, con-leche and con-ron beside lean. The [comparator](compare.py) builds a separate challenge from the [statement template](Questions.in). The answer files never import that challenge. Both comparison tools must accept all 42 answers. As a negative control con-leche must reject a changed conclusion in Upper.sixteen that replaces five by six. The questions were extracted from the same research project. This checks proof replay and statement identity, independent of an outside scientific assessment.

## Numerical evidence

| Script and report | What to look for |
|---|---|
| [commands](commands.py) · [output](commands.txt) | Fresh inputs, exact equality constructions, matched movies, exported records, noncommuting devices and four negative controls. |
| [words](words.py) · [output](words.txt) | Graph potentials, periodic records, dual scores and quantum examples. |
| [arrow](arrow.py) · [output](arrow.txt) | Sign patterns, optimal launches, reversal of labels and finite trial ceilings. |
| [quantum](quantum.py) · [output](quantum.txt) | Independent matrix propagation, exponential and overlap inequalities, deliberately noncommuting examples. |
| [cycle](cycle.py) · [output](cycle.txt) | Reset times and three-reading persistence. |
| [stopped](stopped.py) · [output](stopped.txt) | Stopped flows and orientation costs. |
| [biascheck](biascheck.py) · [output](biascheck.txt) | Rate schedules and fixed force. |
| [latch](latch.py) · [output](latch.txt) | Display and reset frontier. |
| [loops](loops.py) · [output](loops.txt) | Coherence of transfer across two paths. |

The checks use synthetic inputs. No hardware results are claimed.
