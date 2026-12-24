# Reproducing R87

[Guide](README.md) · [Verifier](verify.py) · [Hashes](SHA256SUMS.txt) · [R86 instructions](../R86/Checks.md)

Extract the ZIP to a short path. Run from the folder containing this file. Leave Python assertions enabled.

~~~text
python -B verify.py --portable
python -B verify.py
python -B verify.py --lean --display --data /path/to/replication.zip
~~~

The portable check verifies file contents, the R86 manifest, local link destinations and the recorded Lean axiom lists. The default adds two pure Python replays. The full command compiles four Lean files in order with warnings treated as errors, runs four Python calculations including the two human data replays and checks the example in Node. R86 is included intact. Its individual proofs and scripts have their own replay procedure.

| Module | Exact scope |
|---|---|
| [Observer](Observer/Observer.lean) · [9 entries](Observer/Lean-log.txt) | Memory equivalence, identification and elementary limits. [Enumeration](Observer/results.txt) searches 1,728 small labs. |
| [Location](Location/Location.lean) · [7 entries](Location/Lean-log.txt) | Four maps plus three statements about labels, public evidence and memory. |
| [Questions](Questions/Questions.lean) · [5 entries](Questions/Lean-log.txt) | Separation, memory bound, construction and five-sign corollary. |
| [Interview](Interview/Interview.lean) · [3 entries](Interview/Lean-log.txt) | Direct kernel evaluation of the first split, all second counts after a first yes at mask zero, and the six-question certificate. The decision-tree argument is [written out](Questions/README.md). |
| [Independent search](Questions/results.txt) | Threshold examples, exact ranks, menus and adaptive search in Python. |
| [Reports](Reports/results.txt) and [control](Reports/control.txt) | Recovery of a prior contrast, held-out forecasting and 199 within-person shuffle refits. |
| [Display](Demo/checks.txt) | Node tests across all 32 patterns, all six replies per pattern, five-question menus up to complements and simulated controls. Browser layout has not been assessed. |

There are 24 audited Lean declarations including definitions. The verifier checks the saved axiom lists against the standard set of propext, Classical.choice and Quot.sound or no axioms. Only the full Lean run regenerates those reports. Formalization of the human study, subjective experience and the proposed universal closure statement is outside this count.

The research archive includes aggregate outputs only for the human study. Obtain the [authors' source ZIP](https://osf.io/download/9g2zw/) for the [preregistered replication](https://doi.org/10.1080/02699931.2021.1891863) separately. Supply the downloaded ZIP file to --data without extracting it. Both scripts check SHA-256 before loading the experiment.

~~~text
bf32cccdc77a4fe8e0a4e14dbf015d1c2407c94e0d0fc3c826daa47f5acd175c
~~~

The local run uses Python 3.12.14, NumPy 2.3.5, SciPy 1.17.0, Node 24.22.1, Lean 4.37.0-rc2 and mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e on LEAN_PATH. Library and runtime files are external. Checks compare output text exactly. Numerical rounding may vary by platform. The manifest detects changes relative to this archive.
