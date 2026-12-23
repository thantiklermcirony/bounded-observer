# Bounded Observer · R46

**Which parts of a history can a physical record recover?**  
Working research · Daniel John Murray's research programme · 23 December 2026

[Interactive detector](index.html) · [Main proof](Recovery/README.md) · [General theorem](Recovery/General.md) · [Verification](verify.py)

## The result in one experiment

Give two detectors opposite signals. After one reading, swap their records. After the second reading their entire states are identical. Even a perfect inspection cannot tell which source was present. After the third reading the detectors can again distinguish their sources and report the record that was in place after the swap.

The [four-mode calculation](Recovery/README.md) shows exactly when this is possible. If the two evolutions commute, the detector loses the order of two exposures. The second-reading collision is forced. Three equal waits and four distinguishable detector states suffice for joint recovery. In the smallest such quantum detector the four relative phases and weights are fixed up to a common rotation and relabelling. The proof assumes complete replacement, a persistent source and specified measurement times.

The [general result](Recovery/General.md) goes further. With a freely designed finite positive operator inside one square root and enough waiting time, one can separate every different count vector in any prescribed finite list of source histories. Reordering the same exposures remains invisible. Restrictions on preparation, locality and clocks change which records are attainable.

**Why it matters.** At the middle reading the world outside the detector still contains the difference. To find out which claim was true, the detector can use the world again. To find out whether it had been wrong, it also needs a trace of its earlier claim. Open the [interactive test](index.html) and give both devices the same signal after the second reading.

## Research map

| Read in order | What is established | What is supplied |
|---|---|---|
| 1. [Free detector](Recovery/README.md) · [General limit](Recovery/General.md) | Sharp collision and recovery conditions, an integer realization and a finite-history theorem | Stationary conditional laws, ideal preparation and readout |
| 2. [Where the square root comes from](Gravity/Geometry.md) · [Moment matching](Gravity/Moments.md) | A homogeneous reduction supplies relative phases. Matching finitely many expansion moments can hide opposite readings. | An action, homogeneous restriction, branch, operator ordering and relational time |
| 3. [Eight-qubit realization](UnderRoot/README.md) · [Obstructions](UnderRoot/Proof.md) | One designed operator preserves two specified expansion moments and supports recovery. The original time and band together forbid retention. | 238 occupied energy levels and 24 times the old wait. No requirement of spatial locality |
| 4. [Active forecast](Body/README.md) · [Finite clock](Body/Clock.md) | A separate sign is used, deliberately changed and repaired. An energy-matched control exposes residual differences at third order. | Added momentum-mixing gates and an energy-intensive clock outside the root |
| 5. [Uncertain inspection](Relational/README.md) · [Clock costs](Gravity/Chain.md) | An early click can give information. A common bounded exposure law can erase it on a finite detector. | Stated sampling and measurement law |
| 6. [Retention](Clock/README.md) · [Dimension](Clock/Dimension.md) | A programmed answer can be made available throughout a finite interval. With specified precision and program, the clock dimension can grow logarithmically with retention time. | Precise couplings and a chosen finite horizon |
| 7. [Calibration](Calibration/README.md) · [Variation](Calibration/Variation.md) · [Coherence](Coherence/README.md) | In another interaction model the two undriven rates determine one driven probability within a sector. Three coherent uses simulate the event at unknown common scale. A retained path mark changes its rate. | Specified involutions, timing ratios and hidden-state continuity |

These are separate results with different assumptions. The [earlier sky comparison](Earlier/Return-Field-Sky.md) records a failure of the restricted cosmology to account for its own early ruler. None of the detector results repairs that problem. The constructed examples do not determine particle content, constants, the origin of a localized apparatus or subjective experience. The shared question across physics and inference is which histories are distinguishable to a specified reader.

## A discriminating next test

For a retained source and an initially independent body, implement two equal exposures in opposite orders and compare the complete accessible detector records. A statistically resolved difference beyond the preparation and timing errors excludes the stated commuting model. Replacing the source at the collision is a second control. Once two complete states agree and undergo the same later physical operation, they must remain indistinguishable. An observed separation would indicate a missing input, a hidden record, an uncontrolled change or failure of the model. Neither result alone selects the unconditional laws of nature.

The [three-call study](Coherence/README.md) also predicts a ratio of one half between the tagged and untagged probabilities for the specified perfect path marker. The calibration and stability assumptions are explicit. No new physical trials are reported here.

## Reproduction

From this directory use Python 3.12 with NumPy 2.2.6 and SciPy 1.17.1 for the reference replay. Individual calculations were also checked under other versions as stated in their notes.

~~~text
python -B verify.py
python -B verify.py --full
python -B verify.py --lean
node demo-check.js
~~~

The default checks the manifest and the Markdown file links and runs 11 calculations. The full option additionally repeats four longer simulations and compares the numbers with the saved transcripts. The Lean option requires a configured Lean 4.37.0-rc2 and Mathlib at commit 6ab08a033f29692d52a38863426c26b85ddbd89e. Both options may be combined. Node is only needed for the separate display test. The HTML file itself works offline.

| Formal sources | Scope |
|---|---|
| [Free.lean](Recovery/Free.lean) · [Log](Recovery/Lean-log.txt) | 8 statements on the finite experiment, characters, collision and decoding |
| [Learner.lean](Learner.lean) · [Log](Lean-log.txt) | 11 statements supporting the probability, lower bound, repair and moment calculations |

All 19 included statements were checked with warnings treated as errors. The spectral existence theorem, the physical reductions and the statistical interpretation rely on written arguments in addition to the formal statements. The [positive weights certificate](UnderRoot/certify.py) uses bounded integer arithmetic errors and rational inequalities. The [matrix replay](UnderRoot/body.py) and finite-clock runs are numerical checks. The Earlier directory contains a selection of supporting text from the programme, with paths to omitted assets identified.
