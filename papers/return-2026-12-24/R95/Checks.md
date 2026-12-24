# Reproduce R95

[Research map](README.md) · [Verifier](verify.py) · [Manifest](SHA256SUMS.txt) · [Earlier work](History/README.md)

Extract the outer archive and run these commands from Inside-R95 with Python assertions enabled. Leave History/R94.zip as a file. Its embedded archive is accessible through the offline reader. The last line accepts an installed Chromium-based browser executable.

~~~text
python -B verify.py --portable
python -B verify.py
python -B verify.py --lean --display
python -B verify.py --joined --display
python -B verify.py --lean --display --browser /path/to/chromium
~~~

Portable mode checks file digests, local targets, source coverage, the R94 archive digest, byte equality of the two inherited modules and logs, and the recorded axiom lists. Default mode adds eleven Python replays with exact console comparisons. The display option independently checks the ring simulator. The browser option runs its interface tests. Lean mode freshly compiles all six modules, with warnings as errors and reports allowing only propext, Classical.choice and Quot.sound. As a faster alternative, joined mode validates each import line, places the same six source bodies after one Mathlib import in dependency order and checks all 33 declaration reports in one compilation. This tests the statements together. The separate module build additionally tests import isolation. Other historical computations are preserved. They have their own checks inside the archive.

## Formal scope

| Source and saved declarations | Scope |
|---|---|
| [Escape](Escape/Escape.lean) · [6](Escape/Lean-log.txt) | R93 kinematic endpoints, recoil and mean identities. |
| [Pair](Pair/Pair.lean) · [5](Pair/Lean-log.txt) | R93 chosen harmonic sector, gaps and response channels. |
| [Power](Power/Power.lean) · [5](Power/Lean-log.txt) | Angular kernel separation after analytic reduction, equality of the two tables, transverse and determinant identities. |
| [Ring](Ring/Ring.lean) · [9](Ring/Lean-log.txt) | Polynomial uniqueness, conservation terms, octagon coefficient constraint, poles, photon cancellation and residue, massive obstruction. |
| [Bridge](Bridge/Bridge.lean) · [4](Bridge/Lean-log.txt) | Velocity, amplitude elimination, ratio identity and composition with Pair. |
| [Probes](Probes/Probes.lean) · [4](Probes/Lean-log.txt) | Two-bank energy reduction, identification with the R93 formula, rectangle of levels and reconstructed ratio. |

That is **22 new formal statements and 11 inherited ones**. The physical laws, choice of source, finite-register realization, analytic angular integral and full inverse theorem require written arguments or physical assumptions beyond the formal statements. The exact octagon witness is a separate algebra calculation. The code tests are reproducibility checks, with no claim of independent replication.

## Executable checks

* [Symmetry](Symmetry/results.txt), [Inertia](Inertia/results.txt) and [Probes](Probes/results.txt) check the exchange ranks, biased coupling, virtual excitation response, finite spectra and explicit local operators.
* [Signal](Signal/results.txt), [Power](Power/results.txt), [Ring](Ring/results.txt), [exact alternative fit](Ring/eight.txt) and [Bridge](Bridge/results.txt) cover finite arms, angular bounds, the different station counts and reconstructed gap ratios. Power uses ball arithmetic. The other floating-point calculations have the stated tolerances.
* [Noise](Noise/results.txt) uses the included [Hanford strain record](Noise/README.md). [Quantum](Quantum/results.txt) uses a model of low-frequency radiation.
* [History](History/results.txt) verifies the 1,715-entry [earlier archive](History/R94.zip), its internal manifest, and the embedded text and paths in the [reader](History/index.html).
* [Simulator](Demo/index.html) · [independent calculations](Demo/results.txt) · [layout and numerical comparison](Demo/layout.txt).

Tested with Python 3.12.14, NumPy 2.3.5, SymPy 1.14.0, python-flint 0.9.0, Playwright 1.66.1 and Microsoft Edge. Lean 4.37.0-rc2 uses mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e with its compiled library and dependencies on LEAN_PATH. Runtimes are external. No network is required after installation. Exact console comparisons may flag last-place differences on other platforms.
