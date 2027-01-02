# Agent 3 · What survived a second implementation

**R577 local review · 2 January 2027**  
[Study](README.md) · [R576 evidence register](../Observation-Lab-R576/README.md) · [Corrected circuit](balanced.qasm)

Agent 3 responded to the R576 assignment with a separate position-space build, a readout comparison and gate diagnostics. This folder preserves four Python sources as received and their transcripts as rerun here. The claims below take precedence over their source comments, printed labels and names of illustrative noise settings. These are collaborating AI calculations. Agreement reduces the chance of a particular implementation mistake. It supplies neither external peer review nor experimental data.

| Source and replay | Finding | Limit or correction |
|---|---|---|
| [Position space](check_r576_independent_walks.py) · [Output](check_r576_independent_walks.txt) | The ordinary spectra and allowed port histories agreed. Both models conserved the record. A controlled two-step return gave 0 and 3/4. A failed control doubled the slow-mode count. | The replay changed a residual at machine precision and the sign of a printed zero. A nonunitary reconstructed matrix can flag model failure. Passing that check does not certify the range. [An explicit counterexample](Range.md) passes every quarter-turn setting. |
| [Blinded detector](check_r576_four_copy_readout.py) · [Output](check_r576_four_copy_readout.txt) | Separate and joint ceilings agree with the [R576 analysis](../Draft-R576/Observe.md). | Some formula checks reuse the stated target. The fixed parity decoder and all-flag decoder are distinct. [Review](Readerror.md) explains the difference and replaces the first noise heuristic. |
| [Adaptive circuit](check_r576_minimal_cnot_collective.py) · [Output](check_r576_minimal_cnot_collective.txt) | The ideal simulation reaches 50.64% at strength 0.4 with up to five logical CNOTs. | The copied Python snapshot prints a fourth success after three numbered checks. It does not emit the circuit or establish minimality. Its cost model fixes all left flags positive. Averaging the left parities gives the 31/16 cost in the complete detector. Named hardware settings are simulated parameters. |
| [Gate and variance calculations](check_runner_audit_repair.py) · [Output](check_runner_audit_repair.txt) | The 16 frames separate additive and angle-proportional offsets. The uncertainty calculation accounts for an example of reused calibration. | The script generates its own gate blocks. It does not verify an actual hardware runner or real calibration. No submission, cloud job or hardware access was involved. |

## The exported circuit needed a correction

[Reading all sixteen actual branches](Branchcheck.md) found that the measurement assignments in the original export swap two control cases. The [repaired file](balanced.qasm) reproduces the intended sign operator to numerical precision. The complete ideal score rises from 50.52% to 50.64% under the specified decision convention. For the subsequent noise comparison 15.44% uniform nonidentity two-qubit Pauli faults and 16.47% complete pair replacement describe the same crossing expressed in different coordinates. The earlier 14.38% figure assumes a different loss model.

## What to measure next

Try the five-call procedure in a separate implementation, including reflection, spin-dependent arrival and a passive record. Compare dephasing of the programme, false phase settings and errors in the initial state. Preserve each failed trial. The [statistical review](Readerror.md) shows why a handful of null trials cannot by themselves certify the claimed low false-alarm rate.

The source collaboration also reported a Paper 15 draft. Only the detector, gate and matched-control material examined here is part of this edition. It does not endorse unexamined thermodynamic, astronomical or other claims. No automatic hardware runner is included.
