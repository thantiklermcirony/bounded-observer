# Checking the clock and the world

[Guide](README.md) · [Paper](Finish.md) · [Verifier](verify.py) · [Checksums](SHA256SUMS.txt)

Extract the full archive into one folder. Enter the Winding directory. Open [the comparison](index.html) locally. The slider evaluates the arc formula for the fixed start in the paper. The five buttons use bounds saved in [the calculation log](proof.txt). No network connection is needed to view it.

## Reproduction

The tested environment used Python 3.12.14 with assertions enabled. In the extracted Winding directory run

    python -m pip install python-flint==0.9.0
    python -B verify.py

The verifier checks all files in this edition's manifest if present, the new local links, the saved Lean dependency reports, the two numerical logs, the table and the numerical cases in the reader. The SHA256SUMS file covers every archived file except itself. The previous folders are unchanged from the Inside-Forecast archive.

For the full replay use Lean 4.37.0-rc2 with Mathlib revision 6ab08a033f29692d52a38863426c26b85ddbd89e and its compiled dependencies on the Lean search path. Run

    python -B verify.py --lean --previous

The Lean option recompiles the three formal files with warnings treated as errors. The previous option calls the [preceding verifier](../Inside-Forecast/verify.py) with its default options. Earlier folders retain their separate verification instructions. Comparing saved bytes does not rerun every historical experiment.

| Evidence | What was checked |
|---|---|
| [Pair.lean](Pair.lean) · [4 reports](Pair-log.txt) | From the endpoint law on the whole real line, finite differences, the midpoint identity, the invariant and the reciprocal affine classification with continuity of the log time function. |
| [Mirror.lean](Mirror.lean) · [9 reports](Mirror-log.txt) | For a volume-conserving rate in the sense $a^3p$ constant, the integral forecast identity for every window is equivalent to the pressureless scaling law. |
| [Focus.lean](Focus.lean) · [9 reports](Focus-log.txt) | Unit probes, ten readings, nine differences, the Schwarzian identity and the Ricci correction conditional on Raychaudhuri. |
| [Scalar bounds](proof.py) · [results](proof.txt) | The time, momentum, phase and energy bounds, reference quadrature, error and failure windows in [the physical test](Switch.md), and the two-doubling example and sharp supremum bracket in [the paper](Finish.md). Calculations use 128-bit real balls. The analytic derivations supply the inequalities. Printed summaries round individual numbers, while asserted comparisons use enclosures. |
| [Survey bounds](survey.py) · [results](survey.txt) | Two archived input hashes, the six radial distance rows and their covariance block, the pure-scaling residual and the slope-limited integration boxes described in [the survey note](Survey.md). |

The 22 Lean dependency reports list only standard axioms. The interval-to-endpoint argument for a general rate, stress and field equations, sharpness construction, geometric interpretation and physical hypotheses are written arguments. The numerical checks are separate from the formal proofs. No claim of independent experimental confirmation or of a complete mathematical formalization is made.
