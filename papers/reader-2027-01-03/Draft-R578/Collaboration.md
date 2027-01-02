# Agent 3 · From an internal record to an instrument

**R578 · 2 January 2027 · Local software and mathematical review**

Agent 3's work belongs in the part of the programme that asks what a physical observer can actually distinguish. It contributes the circuit, candidate detectors and simulated experiments. The clock theorem supplies a new target. The following checks distinguish the mathematical quantity, exported instructions, emulator and a possible device.

## A repair confirmed

The [previous archived failure](../Draft-R577/Branchcheck.md) reversed two classical bit assignments. The [new Agent 3 export](repaired.qasm), SHA-256 145aee5911095cde772a7bfa1b13539cc93a1a80e5bb085454872a17fc2fd8c8, was read independently using the Qiskit parser. The [branch check](repaired.py) propagates an entire input basis through each classical branch. [All 16 ordered labels](repaired.txt) match, signed trace is 160 and the ideal task score at the selected amplitude 0.4 is 50.64%. The earlier 50.52% belongs to the bad export. Both figures refer to this ideal four-copy decision. Applying the outer parity sign remains required. No hardware efficiency or gate minimum is implied.

## A second failure found

Agent 3's interim runner now identifies the correct wire pairs. Its separate test simulator applies its own classical readout channel. That does not show that the installed backend applies the same channel.

The [native test](canary.py) prepares four known basis patterns and registers **deterministic** paired flips on those same wires. Under Qiskit 2.6.3 and Aer 0.18.4, using separate terminal measurement instructions and the tested simulator settings, the expected decimal records are 255, 170, 85, 0. The [observed records](canary.txt) were 0, 85, 170, 255 in both orders. Independent flips on each wire gave the intended output. This is a local reproduction of an ineffective error-injection path, with a positive control. No conclusion about other versions, backends or hardware follows. The test reports which behavior it sees on replay.

This matters because calibrating against a channel that the run never experienced can move an accurate answer away from the truth. The original runner's reported total uncertainty is also pending validation. Resampling the norm of a weight vector loses information about how it aligns with the observed histograms.

## Working reference implementation

[The alternative](pairs.py) starts from native ideal Aer counts, with readout noise disabled. It applies the known terminal channel exactly once by splitting each count bin using a multinomial draw from the corresponding channel column. It maps wires to classical bits using the actual parsed circuit and compares both within-pair orders. This prescription is limited to terminal readout, since moving measurements past adaptive gates can change the computation.

The checks cover all 256 basis labels, identity and full-flip controls, an asymmetric one-wire flip on every pair, deliberately wrong pair assignments and a known invertible channel. The model flips each bit independently with probability 0.015, then flips both together with probability 0.02 per pair. For the full response matrix $T$ and ideal signed weights $s$ solve $T^\top w=s$. This ensures that $w$ applied to the corrupted distribution has the original signed mean in expectation under the specified channel.

Each of the [ten archived circuits](../R577-Circuit-followup/README.md) was sampled 65,536 times. The [transcript](pairs.txt) gives clean, corrupted and corrected signed means in that order. In one vacuum case the three numbers are 0.85974, 0.73468 and 0.85944. The samples test measurement processing. They do not include uncertain calibration, coherent errors, circuit compilation, an actual device, or a complete validation of the other runner.

## Integration decisions

* Keep the corrected circuit with its failing predecessor and both independent tests. Hold claims about device behavior or total error bars until genuine calibration and propagation of calibration uncertainty through the whole estimate have been tested.
* Retain the targeted angular probes in Agent 3's subsequent verification proposal. The [independent calculation](Angles.md) covers the surviving measurement layer, corrects two statistical interpretations and adds an exact fixed-trial decision and a counterexample.
* Use a [two-copy measurement of the clock residual](Record.md) as the next common experiment. Its assumptions include available filters, a known interface to an internal reference and a comparator. The four-copy circuit here answers a different question. The same habit of testing the actual record is what transfers.
* The R577 five-call detector, the new paired calibration controls and an independent implementation of the clock experiment remain assigned for follow-up. The local handoff records these priorities. No cloud or hardware job was launched.
