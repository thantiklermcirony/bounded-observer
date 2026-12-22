[All studies](../../ORDER.md) · [Original source](../../collection/Inside-Collisions/Checks.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Reproducing the collision and wave calculations

[Guide](README.md) · [Verifier](../../collection/Inside-Collisions/verify.py) · [Manifest](../../collection/Inside-Collisions/SHA256SUMS.txt) · [Earlier ledger](../Inside-Comparison/Checks.md)

Extract the whole archive and open 00-COLLIDE.html locally. The experiment runs offline. The previous ZIP, Inside-Comparison, has SHA-256 e04c10899e0963bbfee4cf8eae6dab03710f9d5c6d7e852cab7798850b93a75b. Its 1,952 files are retained byte for byte. The manifest lists all files except itself relative to the extraction root. Compare with a trusted copy for integrity.

The previously separate [The Ninth Tick](../The-Ninth-Tick/README.md) chapter is included as a 50-file supplement so its spinor comparison, report and source links work offline. Its 49 content hashes were checked against its original manifest. It has its own proof audit and is outside the dependency chain below. Keep its Lean modules in a separate directory because some module names recur.

## Calculations

From Inside-Collisions run

    python -B verify.py

This checks cumulative hashes, the local links in the additions and five transcripts. The test environment is Windows, Python 3.12.14, NumPy 2.3.5 and SciPy 1.17.0, with assertions enabled. Floating-point output can differ in the last digits on other systems. Check the mathematical tolerances in each script in that event.

| Calculation | Transcript | Coverage |
|---|---|---|
| [selection](../../collection/Inside-Collisions/selection.py) | [values](../../collection/Inside-Collisions/selection.txt) | All 768 occupation and parity preserving permutations, rational gate probabilities and junction obstructions |
| [clock](../../collection/Inside-Collisions/clock.py) | [values](../../collection/Inside-Collisions/clock.txt) | A sparse two-attempt clock, complete amplitudes at transfer across 16 control choices and both variants at an intermediate time |
| [resources](../../collection/Inside-Collisions/resources.py) | [values](../../collection/Inside-Collisions/resources.txt) | Reservoir reuse, support, tape length and finite-population bounds |
| [discriminate](../../collection/Inside-Collisions/discriminate.py) | [values](../../collection/Inside-Collisions/discriminate.txt) | One-bit observations, hidden contacts, errors, costs and failure controls |
| [waves](../../collection/Inside-Collisions/waves.py) | [values](../../collection/Inside-Collisions/waves.txt) | Local and stacked source matrices, flag readout, 35 finite spectra, centred modes, detuning, scaling and boundary ambiguity |

## Lean

Use leanprover/lean4:v4.37.0-rc2 and the dependencies of built Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e on LEAN_PATH. See [setup](../One-Proof/Checks.md) and [notice](../../collection/One-Proof/LICENSE). From Inside-Collisions run

    python -B verify.py --rebuild

This recursively builds the 17 public modules, WholeLaw, ten Internal-Paths modules, twelve Inside-Matter modules, nine Inside-Cycles modules, eleven Inside-Comparison modules and the eight additions below. Use --lean for the final eight if the prior chain is already on LEAN_PATH. The optional --previous reruns preceding numerical tests with the further dependencies in the [prior ledger](../Inside-Comparison/Checks.md).

| Lean source | Audit | Statements | Formal content |
|---|---|---:|---|
| [Contact](../../collection/Inside-Collisions/Contact.lean) | [log](../../collection/Inside-Collisions/Contact-log.txt) | 8 | Drift table, tested zero-mean condition, parity witness, rate constraint and competing contact |
| [BathMove](../../collection/Inside-Collisions/BathMove.lean) | [log](../../collection/Inside-Collisions/BathMove-log.txt) | 4 | Involution, conservation, computed transition weights and equality in the capacity bound |
| [Junction](../../collection/Inside-Collisions/Junction.lean) | [log](../../collection/Inside-Collisions/Junction-log.txt) | 4 | Mixed difference, criterion, obstruction and symmetric example |
| [Coupler](../../collection/Inside-Collisions/Coupler.lean) | [log](../../collection/Inside-Collisions/Coupler-log.txt) | 6 | Source polynomial, matrix products, null records and two-column complex identity |
| [Flags](../../collection/Inside-Collisions/Flags.lean) | [log](../../collection/Inside-Collisions/Flags-log.txt) | 5 | Hermiticity, square, detuned mode and zero response |
| [Echo](../../collection/Inside-Collisions/Echo.lean) | [log](../../collection/Inside-Collisions/Echo-log.txt) | 4 | Sign reversal criterion for both diagonal blocks |
| [Dispersion](../../collection/Inside-Collisions/Dispersion.lean) | [log](../../collection/Inside-Collisions/Dispersion-log.txt) | 7 | Sine response, energy identity, profile recurrence and two factorizations |
| [SharedLaw](../../collection/Inside-Collisions/SharedLaw.lean) | [log](../../collection/Inside-Collisions/SharedLaw-log.txt) | 3 | Optimum, source identities and [joint theorem](../../collection/Inside-Collisions/SharedLaw.lean#L77) |

The 41 declarations include intermediate steps. The finite truth-table proof of reversibility uses no axioms. The others report only propext, Classical.choice and Quot.sound. Warnings are errors and the audit for every named theorem is compared to its log. The independent build for this edition compiled Inside-Cycles, Inside-Comparison and these additions in a fresh directory using the already built earlier chain. The recursive option permits a full source rebuild with the pinned libraries.

The general graph classification, extension to higher moments with references, physical argument for the resource bounds, full clock dynamics, identification of the global coherent modes, probability estimates, continuum scaling and experimental interpretations include analytic arguments beyond Lean. The finite computations test selected cases. This archive contains no new physical observations.
