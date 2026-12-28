# Checking the source study

[Guide](README.md) · [Paper](Blank.pdf) · [Manifest](SHA256SUMS.txt) · [Verifier](verify.py)

Unpack the full archive, retaining its sixteen reference directories. Run from Source-R352 with assertions enabled. The verifier checks the manifests and previous snapshots, Markdown links and saved Lean declarations before replay. Output comparisons strip outer whitespace. Reference versions are Python 3.11.9, NumPy 2.3.3 and the [Lean project used in R352](../Inside-R352/Checks.md).

| Command | What it checks |
|---|---|
| **python -B verify.py --portable** | Standard library only. Exact finite occupancy and packing, batch examples and the test after delivery. Largest costs and probabilities may be displayed with rounded logarithms or decimals. |
| **python -B verify.py** | Adds the numerical experiment with restricted access using NumPy. |
| **python -B verify.py --browser PATH** | Adds the offline viewer test. PATH is a Chromium executable. Set BROWSER_PYTHON to the interpreter with Playwright if needed. |
| **lake env python -B PATH/verify.py --lean** | Run from the built formal project with PATH the absolute source study directory. Compile both modules using Lean 4.37.0-rc2, warnings as errors, and compare the printed axioms. |

## Formal results

* [Fill](Fill.lean) contains 15 statements. **two_bands** bounds the objective for an isometry in the eigenbasis with the stated multiplicities. **fill_modes** realizes a selected set of modes. **majority** gives the threshold. [Axiom report](Fill-log.txt)
* [Pack](Pack.lean) contains 14 statements. **construct** takes nonnegative masses with the prescribed sum and cap. It permutes them, constructs an isometry using the additional level and proves the reduced matrix equals the desired diagonal in this order. [Axiom report](Pack-log.txt)

The reports use only standard Lean axioms. The physical reduction to the two bands, the extension of an isometry to a joint unitary, optimality examples for the extra level, asymptotic rates, access restrictions and statistics are written arguments. The portable run checks the saved reports. Only Lean mode recompiles the proofs.

## Calculations

| Test | Code | Recorded output |
|---|---|---|
| Finite preparation costs | [fill.py](fill.py) | [fill.txt](fill.txt) |
| Exact rational spectra and packed columns | [pack.py](pack.py) | [pack.txt](pack.txt) |
| Batches with equal marginals | [batch.py](batch.py) | [batch.txt](batch.txt) |
| Adaptive source and fixed threshold | [late.py](late.py) | [late.txt](late.txt) |
| Restricted controls | [access.py](access.py) | [access.txt](access.txt) |
| Calculator and hit counts | [check_view.py](check_view.py) | [view.txt](view.txt) |

The computational examples use synthetic inputs. There is no claim that the preparations or measurements have been implemented physically.
