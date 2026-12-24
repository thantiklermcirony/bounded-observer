# Reproduce R81

[Research guide](README.md) · [Verifier](verify.py) · [Inventory](SHA256SUMS.txt) · [Earlier R80 instructions](../R80/Checks.md)

Extract the complete Inside-R81 folder under a short path because the earlier studies are nested. Run in that folder with assertions enabled.

~~~text
python -B verify.py --portable
python -B verify.py
python -B verify.py --lean --display
~~~

The portable check needs only the Python standard library. It compares the complete file inventory to SHA-256 digests, checks the R80 manifest against a pinned digest, checks local link targets and validates the lists of source files and saved axiom reports. It does not run the mathematics. The second command adds ten Python replays. The third also runs the Node display checks and compiles the seven new Lean files in a fresh temporary folder, matching each compiler report. Together imports the first five. Online is independent. No project proof objects need to be supplied.

Tested with Python 3.12.14, NumPy 2.3.5, SciPy 1.17.0, SymPy 1.14.0, mpmath 1.3.0, python-flint 0.9.0, Node 24.22.1 and Lean 4.37.0-rc2. Mathlib commit 6ab08a033f29692d52a38863426c26b85ddbd89e and its compiled dependencies are on LEAN_PATH. Runtimes and libraries are external. Output comparison normalizes line endings and surrounding whitespace. Differences in numerical environments may need inspection.

| Study | Lean statements with axiom reports | Further evidence |
|---|---:|---|
| [Window](Window/README.md) | 9 | [Cyclic phase sums](Window/results.txt), spectral interpolation and numerical checks. The continuum argument is a written proof. |
| [Depth](Depth/README.md) | 6 | [Rational certificates](Depth/results.txt) and [all eight machines](Depth/machine.txt). The checker proves the bounds using rational polynomials. |
| [Flow](Flow/README.md) | 21 | [Barrier spectra, analytic error brackets, simulations](Flow/results.txt). The scattering proof and inverse problem are paper arguments. |
| [Fuel](Fuel/README.md) | 18 | [Counting and transfer tests](Fuel/results.txt). The conserving matrix bound and recurrence are separate from their physical interpretation. |
| [Law](Law/README.md) | 20 | [Finite tape, marks, lower and upper bounds](Law/results.txt), and the [R80 follow-up](Return/README.md). |
| [Together](Together/README.md) | 7 | [Restoring operators, integer budgets and clocks](Together/results.txt), plus the [hidden-input interval certificate](Together/audit.txt). The combined file connects the reduced inequalities. |
| [Online](Online/README.md) | 8 | [Exact spectral recurrence and access comparison](Online/results.txt). |

There are 89 new axiom reports. The proofs use standard Lean axioms. These files do not certify the entire physical derivation. See the assumptions and exclusions in each paper. In particular, the hidden-input calculation uses interval arithmetic and written energy-sector arguments. The large bath is evaluated by dimension counting and small independent matrix factors.

[Depth/refine.py](Depth/refine.py) optionally regenerates candidate parameters using high-precision numerical root finding. It writes to standard output. Only the independent [rational checker](Depth/check.py) is required to verify the [witness file](Depth/witness.json). The [interactive](Demo/index.html) works offline and the [display tests](Demo/checks.txt) compare against all eight rows. The graph samples the curves. The proof of the bounds between samples is independent of the graph.

All 1,080 files of the R80 archive are preserved in [Baseline](../R80/README.md). Its original ZIP digest was fb383b4989b7a4c643b9f17f551e5a67592f1cada50ec29191c0666cdf9bc6d0. The [R80 reverse-rate replay](Return/R80-reverse.py) and [results](Return/R80-reverse.txt) were originally outside that ZIP and are reproduced separately. Run each earlier verifier for the historical replays. The R81 check verifies historical file identities.
