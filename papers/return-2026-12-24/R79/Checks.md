# Reproduce R79

[Guide](README.md) · [Verification script](verify.py) · [File inventory](SHA256SUMS.txt) · [R78 checks](../R78/Checks.md) · [Memory study](Memory/README.md)

Extract the Inside-R79 folder to a short path because the inherited studies have nested paths. Run from inside the folder.

~~~text
python -B verify.py --portable
python -B verify.py
python -B verify.py --lean --display
~~~

The first command uses the Python standard library. It checks file hashes, inherited inventories, local targets, source lists and the recorded Lean axiom reports. The second adds the eight Python replays. The third also compiles all six new Lean files and the R78 dependency Edge in an empty temporary build folder, matches their reports and runs the display tests in Node. No project proof objects are required. Echo imports Witness and Second. Witness imports Edge.

This edition uses Python 3.12.14, NumPy 2.3.5, SciPy 1.17.0, mpmath 1.3.0, python-flint 0.9.0, Node 24.22.1 and Lean 4.37.0-rc2 with Mathlib commit 6ab08a033f29692d52a38863426c26b85ddbd89e and its dependencies compiled on LEAN_PATH. Runtimes and libraries are external. Transcript matching ignores line endings and surrounding whitespace. A different numerical environment can require inspection. The simulations and interval certificates use distinct methods as described in each study.

| Study | New Lean statements | Other evidence |
|---|---:|---|
| [Witness](Witness/README.md) | 13 | [Uniform bracket and curvature checks](Witness/results.txt), explicit route realizations |
| [Second](Second/README.md) | 16 | [Conserving maps](Second/results.txt) and [upper and lower certificates](Second/frontier.txt) |
| [Echo](Echo.md) | 12 | [Joint operators, reset control and finite sampling calculation](bridge.txt), [controlled interventions](controls.txt) |
| [Return](Return/README.md) | 20 | [Packet inequalities and repeated channels](Return/results.txt) |
| [Block](Block/README.md) | 15 | [Inverse transformations and examples](Block/results.txt), written [variance bounds](Block/Variance.md) |
| [Relational](Relational/README.md) | 14 | [Hamiltonian, overlap, clock and record calculations](Relational/results.txt) |
| **Total** | **90** | [Interactive tests](Demo/checks.txt) |

The 90 statements include intermediate results. The ten Edge declarations recompiled here were already counted in the earlier work. The full operator reductions, interval proof logic, asymptotic analysis and experimental interpretations require reading the accompanying arguments.

The [R78 main edition](../R78/README.md) and [isolated-memory follow-up](Memory/README.md) are included byte for byte as 977 and 9 files. Their separate checks remain available inside those directories. R79 checks their pinned contents and builds only the inherited Lean dependency it uses. The ZIP hash belongs beside the ZIP and should be checked against a trusted copy.
