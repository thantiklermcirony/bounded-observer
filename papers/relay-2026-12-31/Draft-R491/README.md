# Which observations survive giving the reference back?

**Daniel John Murray · Bounded Observer · R491 · 31 December 2026 · Research draft**

[Overview](../Where-we-stand-R491.md) · [Interactive example](Reader.html) · [Main theorem](Main.md) · [Verification scope](Kernels.md) · [Replay](../R491-replay.txt)

A finite reader can return its reference in exactly its original state and still gain information, depending on the incoming messages. Two examples look similar until one asks which energy differences are present in the average message. In the four-site clock exact return forces guessing. In a three-level example a mixed reference can be returned after either input and still help. Conditioning on the answer reveals a change.

| Where to start | Written reasoning | Reproduction |
|---|---|---|
| The full decision table under average return | [The theorem](Main.md) and [why certain frequencies stay missing](Lock.md) | [Finite induction](Lock.lean) and [pure cancellation](Cancel.lean) |
| Four sites, three levels, and many labels | [Examples and exact ceilings](Records.md) | [Six input dimensions](qutrit.py) · [Output](qutrit.txt) · [250 codes](classes.py) · [Output](classes.txt) |
| How a finite reference returns | [Construction](Cycle.md) | [One translated token](cycle.py) · [Output](cycle.txt) · [Stationarity](Station.lean) |
| Why a small bias can matter | [Calibration cost](Cycle.md) | [Finite covariant preparation](budget.py) · [Output](budget.txt) |

The result assumes additive energy conservation, finite quantum systems and freely chosen stationary resources. The supremum allows dimensions to grow. The guarantee concerns single-turn probabilities. Neither preparation cost nor independence of successive answers follows. This is a deduction and construction in a model with antecedents listed in the papers. No laboratory confirmation is included.

## Replay in a trusted working copy

Extract the full archive keeping the directories together. In Draft-R491 run `python -B verify.py` with assertions enabled to check [digests](SHA256SUMS.txt), internal document links and axiom reports. Run `python -B verify.py --numeric` to reproduce all four calculation transcripts. The recorded environment used Python 3.11.9, NumPy 2.3.3, SciPy 1.16.2 and one BLAS thread. The scripts use only synthetic data. The HTML page needs no network access.

Add `--lean PATH_TO_PREPARED_FORMAL` for recompilation in a temporary directory. The verifier uses the [project pin](../Draft-R452/README.md), Lean 4.37.0-rc2 and Mathlib revision 6ab08a033f29692d52a38863426c26b85ddbd89e. These modules import Mathlib. The additional original-source digest check maintains consistency with the research set. Append `--compare` with leanexport, con-leche and con-ron available in that toolchain to repeat export comparisons and the negative control. Read [what was verified](Kernels.md) before interpreting the results.
