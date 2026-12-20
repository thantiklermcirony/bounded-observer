# What should a qubit controller remember?

Proposed prospective protocol, version 0.1, 18 December 2026. This file has no public timestamp and is not a registration. The existing archive analysis informed the hypothesis. Only newly collected trials are eligible for confirmation.

## Question

Can an observer who knows one bit about a preceding circuit forecast the next binary readout after a fixed physical reset better than an observer who knows only the shared context? How much of the available forecast gain does that bit retain?

## Fix before the first experimental run

Record the following on the registration, commit the files, then deposit their checksums with an independent timestamp. Do not leave the following fields unresolved when registering.

- Principal investigator, team and custodian of the outcome key
- Device and provider, fixed in advance, and calibration policy
- Physical qubit, selected as the lowest-index operational qubit supporting this sequence on that device, before inspecting history-conditioned data
- Reset implementation, native mid-circuit measurement, pulse timing, exact end-of-reset to second-readout delay, compiler version, optimisation level and final compiled sequence hashes
- How schedule conformance and per-trial order will be verified
- Acquisition dates and time between paired panels and independent blocks. Specify a panel separation exceeding the carryover timescale estimated with separate engineering data while remaining within a stable calibration period. Document how independence and stability are justified. If that is infeasible, designate the run exploratory before starting.
- Randomisation algorithm, NumPy version, a new seed and hash of the generated schedule
- Persons or systems blinded, date of analysis lock and scorer hash
- Any exploratory controls, their delay, device and budgets, specified separately

## Fixed primary test

Use one qubit and 30 independent acquisition blocks. Each block has panels A and B, coded 0 and 1. Each panel comprises 5,000 independently executed instances of each of the 20 assigned settings, shuffled as a balanced multiset. This is 100,000 trials per panel and 6,000,000 trials overall. Do not run batches of 5,000 identical circuits in place of that randomisation. A provider may need to implement the schedule in its controller. Reject a claim of confirmatory transfer when order and timing cannot be audited.

Each template places the following operations within one circuit.

1. Initialise the selected qubit in the nominal ground state.
2. Apply four equatorial quarter turns in the order shown in the manuscript. The file name gives the setting. Each setting's ideal probability of a one is in circuits/settings.csv.
3. Read the qubit once and retain the result M for secondary checks.
4. Perform the specified common native reset. Do not vary the arm by host feedback from M. Internal feedback implementing that reset is part of the instrument.
5. Record the first supported computational-basis readout Y at the locked delay. For all arms hold remaining timing fixed. Inspect compiled durations, phase frames, pulse identities and measurement placement. Barriers in the templates alone cannot guarantee this.

The bit H is 1 for settings 2, 3, 7, 8, 10, 11, 14, 15, 16 and 19, and 0 otherwise. This partition is prescribed by the ideal circuits. Keep original labels regardless of achieved excitation, calibration quality or M. Never condition inclusion on either readout. Both forecasts concern the same physical trials. A logging intervention alone changes the accessible record.

## Data handling

Retain the actual execution log, including device, physical qubit, compiled circuit hash, run/block, panel, within-panel order, assigned setting, timestamps, M and Y and calibration changes. Report all lost or duplicated records and any deviation. Invalid data are missing records, failed hardware submissions, unreadable target bits or verified sequence or timing violations. A wrong-looking but recorded bit is valid. No outcome-based exclusions, substitutions, pooling across devices, adaptive stopping, or unplanned reruns. A broken allocation or unsupported independence assumption makes the run inconclusive for confirmation. Preserve and describe it. Any replacement collection requires its own timestamped protocol.

Supply the scorer with one aggregate row per block, panel and setting after a second person checks the log against the frozen schedule. The header is `block,panel,setting,shots,ones`. Indices start at 0. Each row has 5,000 shots and counts ones in Y. There must be exactly 1,200 unique cells. The automated scorer validates the table, not the physical execution.

## Decision

All decisions concern the named device, qubit, reset and probe. Use Section 6 of the manuscript and prospective.py without refitting. Define G_full and G_bit by the two panel cross-products. Define gap as the mean high-minus-low one rate across the two panels. Set eta = (4 + sqrt(2))^2 / 36, a chosen retention margin of 0.10 and practical gap 0.002. The margin is an engineering criterion, not a physical constant.

Calculate these four contrasts separately in each block.

- gap minus 0.002
- G_full
- G_bit minus (eta minus 0.10) times G_full
- (eta plus 0.10) times G_full minus G_bit

Use the unweighted mean and sample standard deviation across the 30 blocks. Subtract 1.699127 times the standard error from each mean. Pass only if all four lower bounds are strictly positive. These are approximate one-sided 95% limits in an intersection test. If the upper bound for the first contrast is below zero, the practical prediction misses. If full gain is resolved positive and either retention contrast has an upper bound below zero, the fraction falls outside the band. Otherwise report a non-pass with uncertainty, including an inconclusive outcome where appropriate. A reversed gap is scientifically informative. Do not choose the sign after looking. Publish every contrast and upper and lower bound. The displayed ratio alone never establishes success.

## Diagnostic controls and limits

Use an identical-circuit sham with unrelated, random labels to check analysis leakage. Repeat on a different reset and longer wait as separate tests. Test equal-ideal-probability settings for a phase-dependent split. Analyse M, leakage, readout persistence, time trends and drift separately. Report dependence between panels or blocks and discordance between controls. Do not reinterpret exploratory comparisons as confirmatory successes.

An observed gap has several ordinary explanations. It shows that the nominal reset label fails to capture some predictive information for this task. Even a successful retention forecast establishes neither a unique mechanism nor evidence for awareness, a new physical law, or a gain in error-correction performance.
