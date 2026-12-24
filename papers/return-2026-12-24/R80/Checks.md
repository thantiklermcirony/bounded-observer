# Reproduce R80

[Guide](README.md) · [Verifier](verify.py) · [Manifest](SHA256SUMS.txt) · [Inherited R79 verifier guide](../R79/Checks.md)

Use a short extraction path for the nested historical studies. Run inside the extracted Inside-R80 folder with assertions enabled.

~~~text
python -B verify.py --portable
python -B verify.py
python -B verify.py --lean --display
~~~

The portable check uses only the standard library. It verifies the inventory, recorded Lean axiom reports, presence of the expected files, the protected R79 manifest and all local Markdown and HTML file targets. The second command also runs nine Python replays. The third compiles the seven Lean sources in a fresh temporary directory with warnings treated as errors, checks their output and adds the [Node display checks](Demo/checks.txt). The [interactive](Demo/index.html) runs offline. Generated build files should stay outside this directory.

Tested with Python 3.12.14, NumPy 2.3.5, SciPy 1.17.0, SymPy 1.14.0, python-flint 0.9.0, Node 24.22.1 and Lean 4.37.0-rc2 with Mathlib commit 6ab08a033f29692d52a38863426c26b85ddbd89e and its compiled dependencies on LEAN_PATH. Runtimes and libraries must be supplied. Numeric replay compares transcripts after normalizing line endings and outer whitespace. Other environments may require inspection.

| Study | Lean reports | Additional checks |
|---|---:|---|
| [Device](Device/README.md) | 9 | [Measurement reconstruction and partner tests](Device/results.txt) |
| [Blind](Blind/README.md) | 11 | [Exact rational inequalities](Blind/results.txt) and [interval-checked rival](Blind/rival.txt) |
| [Cut](Cut/README.md) | 36 | [Routing, phase scans, signed memory test](Cut/results.txt) |
| [Source](Source/README.md) | 16 | [Stationary preparation and correlated substitutes](Source/results.txt) |
| [Clock](Clock/README.md) | 21 | [Histories, arrival and current](Clock/results.txt) |
| [Tape](Tape/README.md) | 9 | [Symbolic maps, numerical writers and recovery](Tape/results.txt) |
| [Capture](Capture/README.md) | 6 | [Closed machine](machine.txt) and [rational and numerical absorption](capture.txt) |

These 108 reports cover individual statements. Each note identifies the paper arguments needed to reach its physical interpretation. The Lean proofs do not verify the Python code. [Blind/search.py](Blind/search.py) is an optional heuristic for discovering alternative certificate parameters and prints its output to the terminal. Only the [rational checker](Blind/check.py) is required to verify the [saved parameters](Blind/dual.json).

[Baseline](../R79/README.md) is a byte-preserving copy of all 1,030 files from the R79 ZIP with SHA-256 2febb45cb083ea9ee80db61a739ec90162e9b61177c753cc71a29e2965934ae8. Its archived mathematical text is unchanged. Apply the [R80 correction](Blind/README.md) to the ground-probability formula in R79 Echo §4. The R80 verifier checks inherited file identities. Use the earlier guides for their separate replays.
