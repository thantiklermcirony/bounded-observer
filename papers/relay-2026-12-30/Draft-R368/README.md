# Learning from one detector

**Daniel John Murray · Bounded Observer · R368 · 29 December 2026 · Local research draft**

[Read the 14-page paper](Detector.pdf) · [Programme overview](../Where-we-stand-R368.md) · [Reproduction record](../R368-replay.txt) · [Earlier reconstruction](../Draft-R367/README.md)

Imagine trying to learn how a sealed device works. You can operate one part of it. Your instrument gives a yes or a no and changes that part whenever it reads. You know neither the detector's sensitivity nor the state it leaves behind.

In the specified model, a series of experiments with two readings per setting determines the connected network, clock ratio and Hamiltonian. A third reading inserted at different places reveals the detector's response and disturbance. The model still needs two trusted local switches, an unchanging time evolution and repeatable local measurements. It requires nonzero response and preparation on at least one common switch axis. Exact joint probabilities are much stronger data than a finite list of outcomes.

## What to check

| Question | Evidence and scope |
|---|---|
| Why does a single sensitive axis suffice? | [Paper](Detector.pdf), pp. 2–8. The finite record is a Gram matrix of the orbit of one observable. Its physical interpretation uses a separate argument about Pauli reflections, pair interactions and generic coefficients. |
| What can Lean certify? | [Reverse response](Reciprocal.md) and [scalar signs](Locks.md). The source and complete axiom reports are linked from those notes. The two files verify 22 supporting statements. The main identification, single-run and preparation-cost theorems are written proofs. |
| Does the inversion work numerically? | [Method](Numerics.md) · [Python](axis.py) · [Results](axis.txt). Four two-qubit examples, including two detectors sensitive only to Z. Both maps and the entire drift recovered in matched frames. Exact model probabilities at floating precision. |
| Could a more complicated system still hide? | [Explicit larger model](rival.py) · [Output](rival.txt). Paper p. 11 proves equality for every permitted sequence and exhibits a new experiment that separates the two. |
| Can an observer use one continuous record? | [Finite simulation and martingale proof](Run.md) · [Source](run.py) · [Output](run.txt). Page 9 gives a separate asymptotic argument. The simulation distinguishes two specified alternatives using one correlation. |
| Could the detector remember previous outcomes? | [Memory bounds](Memory.md) · [Test](memory.py) · [Output](memory.txt). Page 13 allows a finite private memory of any size in a source test. Between reads the memory stays idle and cannot consult the settings. |
| What if repeatable starting states are unknown? | [An alternative route using positivity](Choi.md). Stronger connectivity and dense-control assumptions suffice to calibrate the instrument. The result concerns the detector alone for a singular preparation. |
| Where does blank memory enter? | [Pointer theorem](Resources.md) · [Source](resources.py) · [Output](resources.txt). An exact count for every deterministic stream in a closed one-pass device has a cost unrelated to the number of bits in the final answer alone. The no-reset simulation is a different task. |

## Reproduce locally

Keep the adjacent R367 folder and earlier notes in place. In this directory, use a trusted copy of the archive and Python with assertions enabled. The tested stack was Python 3.11.9, NumPy 2.3.3 and SciPy 1.16.2. The verifier checks data integrity, local review links, pinned simulation dependencies, axiom reports and script outputs. Platform differences in numerical libraries can affect printed values and the selected inverse polynomial lengths.

```text
python -B verify.py
python -B verify.py --numeric
python -B verify.py --numeric --lean PATH_TO_BUILT_INSIDEKERNEL_PROJECT
```

The first command runs the stream simulation and the memory test using NumPy. The second runs all five simulations. The third also rebuilds the two Lean modules with warnings treated as errors and compares every axiom report. Use Lean 4.37.0-rc2 and Mathlib revision 6ab08a033f29692d52a38863426c26b85ddbd89e. The new modules import Mathlib directly. The project pin fixes the review environment. There is no claim that Lean proves the physics assumptions.

[Editable paper](Detector.tex) and [figure source](draw.py) are included. For typesetting, copy these two files into a scratch directory. Run `python draw.py` with ReportLab installed, then `pdflatex -no-shell-escape Detector.tex` twice. The PDF byte hash may depend on the TeX build and date.

## Limits and credit

The detector must always act on the same physical qubit. Recovering both detector maps assumes a stable memoryless instrument. The separate memory analysis relaxes that assumption for source tests. The stream proof also needs independent choices and a suitable invariant state on the active part of every rival. No general bound makes the full graph robust to finite data. A sufficiently weak extra edge can evade any fixed exposure. All tests here are synthetic. AI-assisted analysis and review remain subject to outside checking.

Earlier work on system identification, gate-set tomography, mid-circuit measurements and ergodic averages is credited on page 14. The [R367 foundations](../Draft-R367/Port.pdf) supply the dense-control proof. No priority claim is made.
