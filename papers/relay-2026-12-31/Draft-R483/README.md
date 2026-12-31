# R483 · Can separated observers establish a common reading?

**Daniel John Murray · Bounded Observer · 31 December 2026 · Local research drafts**

[Plain language](../Where-we-stand-R483.md) · [Main paper](Main.md) · [Anonymous Langlands comparison](Langlands.md) · [Interactive example](Echo.html) · [Collection guide](../R452-R483.md) · [Replay record](../R483-replay.txt)

## Read and reproduce

| Question | Written proof or discussion | Calculation | Selected Lean results |
|---|---|---|---|
| What does the exchange law give? | [Trace signal](Main.md) | [Expansion](reference.py) · [Log](reference.txt) | [Three contractions](Order.lean) · [Swap words](Relay.lean) |
| Which wires suffice? | [Cuts, choices and timing](Network.md) | [Networks](network.py) · [Log](network.txt) | General graph argument on paper |
| How does the answer change with correlated motion? | [Moving wires](Bundle.md) | [Exact examples](bundle.py) · [Log](bundle.txt) | General synthesis on paper |
| Can the sign be calibrated? | [Bounds and witnesses](Calibration.md) | [Tests](calibration.py) · [Log](calibration.txt) | [Threshold and qubits](Scale.lean) |
| How much does a noise record help? | [Trial theorem](Noise.md) | [Calculations](noise.py) · [Log](noise.txt) | Statistical argument on paper |
| What can a network learn? | [Device classification](Class.md) | [Projectors and marks](checks.py) · [Log](checks.txt) | [Binary forms](Marks.lean) · [Closed walks](Switch.lean) |
| How many faulty reports can be corrected? | [Triangle proof](Triangles.md) | [Enumeration](triangles.py) · [Log](triangles.txt) | Written proof |
| Can arithmetic restrict every motion? | [Counterexample and approximation](Langlands.md) | [Powers](phases.py) · [Log](phases.txt) | [Entire interval](Gap.lean) |
| What passed the two comparison programs? | [Six statements](Kernels.md) | [Optional comparison](compare.py) · [Specification](Questions.in) | [Targets](comparator.json) |

## Replay

Keep the collection directories together. Use `python -B verify.py` in this directory to check the [manifest](SHA256SUMS.txt), internal links and saved axiom reports. Add `--numeric` to reproduce the eight calculation logs. The external [static source audit](pinned.py) has its own [instructions](Langlands.md) and [log](pinned.txt), since the two third-party input files are intentionally excluded.

Use `python -B verify.py --numeric --lean PATH_TO_PREPARED_FORMAL` to rebuild the [pinned formal sources](../Draft-R452/README.md) needed here. Prepare InsideKernel.Law in that checkout first. The [verifier](verify.py) checks the kernel text and toolchain pins, then compiles [Cycle](../Draft-R481/Cycle.lean), [Return](../Draft-R481/Return.lean), [Wire](../Draft-R482/Wire.lean) and six new modules with warnings treated as errors. It uses up to three concurrent compiler processes. It does not rebuild Mathlib. Python 3.11.9, NumPy 2.3.3, SciPy 1.16.2, single-threaded BLAS and Lean 4.37.0-rc2 with Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e were used for this record.

Optionally add `--compare` to the compiler command to regenerate the two proof exports, run con-leche and con-ron, then test a deliberate change in one question. Allow temporary space for the exports and the new modules. This requires those executables and leanexport in the selected toolchain. The local comparison is separate from the standard replay. The solution modules contain no placeholders. Six temporary questions are intentionally open in their own specification and must be justified by the answers. No third-party code from the anonymous repository is needed.

These are research drafts. The complete experimental arguments are written proofs, with 42 selected formal statements checked in the new modules. The calculations use synthetic data. The independent programs check terms against declarations. No external human review or hardware confirmation is claimed.
