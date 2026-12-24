# Reproduce R99

[Research map](README.md) · [Verifier](verify.py) · [Hashes](SHA256SUMS.txt) · [Prior edition](../R98/Checks.md)

Extract into a short path and open Inside-R99. Use Python with assertions enabled. The verifier uses no network.

~~~text
python -B verify.py --portable
python -B verify.py
python -B verify.py --display --browser /path/to/chromium
python -B verify.py --source --joined
python -B verify.py --source --lean
~~~

Portable mode checks the complete manifest, all 237 R98 files against their pinned manifest digest, local links and axiom reports. The default adds seven replays. Display mode validates the data embedded in the interactive page. The browser option checks five widths, selections, control updates and chart contents in local Chromium.

For a rebuild put mathlib and its compiled dependencies on LEAN_PATH. Source mode rebuilds the [17 original InsideKernel modules](../R96/Origin/modules.txt) after removing prebuilt copies from the library path. Otherwise a compiled InsideKernel.Law must be on LEAN_PATH. Both modes compile the three inherited R98 modules and the four R99 modules. Joined mode checks the seven bodies together. Separate mode checks each module and its imports in order. Both compare all 38 reports. The permitted axiom set is propext, Classical.choice and Quot.sound. The original modules retain earlier diagnostics. The seven checked modules treat warnings as errors.

| Lean source | Reports | Scope |
|---|---:|---|
| [R98 Foundation](../R98/Foundation/Foundation.lean), [Certificate](../R98/Certificate/Certificate.lean), [Bridge](../R98/Bridge/Bridge.lean) | 13 inherited | Trace representation, branch table and earlier box |
| [Minimum](Minimum/Minimum.lean) · [log](Minimum/Lean-log.txt) | 7 | Exact positive quadratic form at 500 ns, singular exclusion, affine and qubit-plus-one bounds |
| [Rare](Rare/Rare.lean) · [log](Rare/Lean-log.txt) | 3 | Conditional-state constraint with nulling controls, scalar calibration bound |
| [Pair](Pair/Pair.lean) · [log](Pair/Lean-log.txt) | 12 | Phased exchange, observed and discarded correlations, return ratios for every even power |
| [Capacity](Capacity/Capacity.lean) · [log](Capacity/Lean-log.txt) | 3 | Spectral mass inequality for a uniformly preserving operation, odd-size obstruction and single overlap |

Lean verifies conditional mathematical statements. Raw count parsing, tail probabilities, experimental labels, external sampling assumptions, simulation results, physical hypotheses and interpretation are separate. The all-dimension proofs of the intervention and memory theorems include written operator arguments. The data bounds use the same source in several ways. These are not independent replications.

## Offline calculations

* [Minimum](Minimum/check.py) · [integer output](Minimum/results.txt)
* [Construct](Construct/check.py) · [output](Construct/results.txt) · [qutrit certificate](Construct/qutrit.json) · [optional optimizer](Construct/search.py)
* [Device](Device/check.py) · [forecast output](Device/results.txt)
* [Rare](Rare/check.py) · [window and count output](Rare/results.txt) · [replication scorer](Rare/replicate.py) · [self-tests](Rare/trial-tests.txt)
* [Dynamics](Dynamics/check.py) · [simulation](Dynamics/results.txt)
* [Capacity](Capacity/check.py) · [simulation](Capacity/results.txt)
* [Display](Explore/check.py) · [numbers](Explore/results.txt) · [layout](Explore/layout.txt)

The optional optimizer generates candidate coefficients. The verifier checks the archived certificate directly with rational arithmetic. The Rare self-test uses synthetic counts. The experiments proposed in the papers remain unrun.

The local environment used Python 3.12.14, NumPy 2.3.5, SciPy 1.17.0, Playwright 1.66.1 and Microsoft Edge. Lean 4.37.0-rc2 uses mathlib commit 6ab08a033f29692d52a38863426c26b85ddbd89e. The verifier compares complete saved outputs. Review optimizer or final-digit differences on other stacks. It verifies inherited files by hash and replays only the listed modules and experiments.
