# Checking the fiftieth chapter

[Overview](README.md) · [Project guide](../00-INDEX.md) · [Verifier](verify.py) · [Checksums](SHA256SUMS.txt)

Extract the full archive. From the Collective directory run the commands below with Python assertions enabled. The tested environment used Python 3.12.14, NumPy 2.3.5 and SciPy 1.17.0. For recompilation use Lean 4.37.0-rc2 with Mathlib revision 6ab08a033f29692d52a38863426c26b85ddbd89e and compiled dependencies on LEAN_PATH. Use a Markdown viewer with mathematical notation enabled for the papers.

    python -B verify.py
    python -B verify.py --lean
    python -B verify.py --lean --previous

The first command compares the available archive checksums, local file links, formal logs and six saved calculations. The second recompiles the three Lean files with warnings treated as errors. The third also runs the preceding [Reference verifier](../Reference/Checks.md) in its default mode. Older chapters keep their own procedures. The third command does not replay the full 50-chapter history. Displayed floating-point digits may differ across libraries and machines.

| Reproducible item | What it covers |
|---|---|
| [Three.lean](Three.lean) · [log](Three-log.txt) | 14 formal statements about finite three-reading laws, the optimal decision and the sharp 9/16 bound for last-reading feedback. |
| [Feedback.lean](Feedback.lean) · [log](Feedback-log.txt) | 12 statements on binomial log mass, the cycle and balance tests for an affine rule and the excess variance of a mixture, with conditional moments supplied. |
| [Signal.lean](Signal.lean) · [log](Signal-log.txt) | 24 statements on phase sums, ambiguity, repair, compression and conditional energy identities. |
| [feedback.py](feedback.py) · [results](feedback.txt) | Gaussian integrations, an exact asymmetric observation example, the 190-triple calculation, discrete feedback moments, barriers and finite passage times. |
| [restart.py](restart.py) · [results](restart.txt) | Rational comparisons of 2,046 binary paths through length ten. Full-history feedback, exact predictive states, resetting, forcing an opposite sign and batch sizes. |
| [register.py](register.py) · [results](register.txt) | Reversibility of 3,000 prepared histories, information in the score, and a matrix check of the reduced five-link clock. The conjugation argument reducing the Hamiltonian is on paper. |
| [learn.py](learn.py) · [results](learn.txt) | Exact training counts, noiseless phase recovery, single-label fault test, clock and expansion. |
| [history.py](history.py) · [results](history.txt) | Independent check of the time and energy sweep, matrix exponential, expansion integral and additional loads. |
| [collider.py](collider.py) · [results](collider.txt) | Sensitivity of the two-colour example to seven published continuum ratios. No new detector simulation or raw-event analysis. |

All 50 formal statements are restricted to the indicated parts of the argument. The all-history induction, intervention, charge classification, physical interpretation and continuous analysis are paper arguments. Formal proofs use only standard Lean axioms. The original manuscript pages and physical hypotheses are identified in the [source review](Sources.md).

Open [the experiment](index.html) offline. At 20% error the expected single-decision accuracies are 50%, 59% and 74%. The displayed scores, match rates, point heights and optimal ten-trial probabilities were checked for all three buttons and all 51 error settings. The ten-trial calculation is the sum over counts of half the larger of the two binomial masses at each count.

The prior edition is preserved byte for byte at the level of individual files. The new checksum list covers all other files in the archive. The original PDFs are excluded.
