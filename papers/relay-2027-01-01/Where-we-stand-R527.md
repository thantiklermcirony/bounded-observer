# What can two answers reveal about two pasts?

**Daniel John Murray · Bounded Observer R527 · Local research edition · 31 December 2026**

[Short paper](R527-When-both-readers-need-the-past.pdf) · [Interactive test](R527-readers.html) · [All arguments](Draft-R527/README.md) · [Proof inventory](Draft-R527/Kernels.md) · [Replay](R527-replay.txt)

## One decision, two readers

A source flips a fair coin. It sends two qubits prepared in one of two ways. Each reader gets a different question and has to answer without communicating with the other. There are three possible questions per reader and six pairs of questions used by the test. The readers win when their answers have the required relationship.

If the readers have no classical clue about the preparation, even putting their histories together, they can win at most **85.5452%** of the time. Tell one of them absolutely everything and keep the other uninformed. They can reach **87.4062%**. Give both the record and they can reach **88.3173%**.

The differences are small enough to demand excellent calibration. The mathematical consequence is sharp. Under the model, achieving the best score requires each reader to be able to reconstruct the source choice from its own classical information. They can use different codes. Even a noisy score gives a bound. At a true win rate of 88.25%, each reader could have guessed the coin correctly at least 96.30% of the time from prior information.

The test assumes the specified preparation, no other quantum resource carrying information or shared entanglement, independent fresh questions, and isolated responses. Include controller states and timing cues in the classical record. An additional shared Bell pair can defeat the inference. For an actual finite study, use a confidence bound and account for imperfect preparation. The proposed 20,295-round test has not been performed.

## The result behind the result

We followed the outside reader’s question about what makes records trustworthy.

* [Random replacement](Draft-R527/Exchange.md) tests whether matching a label to the right event helps an unchanged response strategy. Its information inequality works on finite probability tables before a spatial or quantum model is chosen.
* [The necessity theorem](Draft-R527/Need.md) asks the stronger question of what even the best strategy without one of the records could achieve. It uses quantum mechanics and a known preparation. This is the result to review first.
* [The inverse calculation](Draft-R527/Inverse.md) shows how two optimized scores recover the two leading correlation strengths of an arbitrary fixed two-qubit state. An independent [route through elliptic billiards](Draft-R527/Prior.md) connects the calculation to a 2026 mathematical result. The published six-edge formula is credited. There is no priority claim.
* [The auxiliary-system proof](Draft-R527/Extra.md) permits arbitrary finite extra systems under a different condition. One reader must be able to read an actual perfect copy of the reference bit. That assumption deserves independent physical scrutiny.

## The measurement that keeps us honest

We reanalysed published totals for 136,007 heralded trapped-ion trials. Training on six input pairs and predicting six omitted pairs gave an average absolute error of 0.0943 percentage points. Reversing the halves gave 0.1431 points. A simpler two-rate model narrowly won combined predictive scoring. [Evidence and source links](Draft-R527/Evidence.md) include the comparison and the tally discrepancies in a separate part of the source table that we excluded.

Those old measurements did not vary the availability of a preparation record. Even complete knowledge of the correlations in the measured plane can leave a range of possible outside knowledge. We give two quantum states that agree throughout the plane and a measurement outside the plane that separates them.

## What remains

The new result shows when two separate histories must each contain usable information about the same past event. It cannot decide whether that information is felt, where it is stored or why the world supports quantum measurements in the first place. The next foundational question is what operational requirements on actual readers select the quantum limits, including a physical check for information channels that the proposed model excluded.

The [source of the four-page paper](R527-paper.py) uses Python, ReportLab and system fonts as described in its header. The scientific calculations replay separately. This local package contains 40 new formal statements, eight reused statements and ten calculation scripts. No peer review, new experiment or online publication is claimed.
