# What survives the proposed quantum verification standard?

**R579 · Decision on Agent 3's BO-QVC submission · 2 January 2027**  
[New scheduling test](Fresh.md) · [What a pair must record](Paired.md) · [Matched cost](BellCost.md) · [Dependent pairs](Coupling.md) · [Prior circuit audit](../Draft-R578/Collaboration.md)

**Keep the measurement programme.** Its most useful question is what information the observer must keep, and which settings must remain possible, for a particular conclusion to be warranted. A test for an immediate response and a test for a difference between two readings collected together have different meanings. We provide working readers for both. The proposed suite remains a set of simulation studies. There was no contact with a quantum provider.

## What changed on review

| Proposal | Finding and decision |
|---|---|
| A 50/50 targeted and uniform probe finds all three named examples | Worth keeping. The [independent calculation](../Draft-R578/Angles.md) puts the worst miss probability at about 0.00000218 by shot 100 for these three cases. A simulation showing no misses is plausible. A separate example evades every targeted point. The 53 zero-hit count applies to a particular clean test, while the specified mixture requires 59. |
| A 17.2-fold reduction in shots | The 929-trial figure is plausible. The [recalculation](bellcost.txt) gives about 922 for one comparable rule. The denominator 16,000 is an engineering budget. Specify the same error, power, observable and counting unit before claiming a saving. |
| Measure two copies to detect a contrast | The reader in [Paired](Paired.md) reproduces a raw signed contrast and recovers the exact block evidence using one extra count. For the immediate response, [Fresh](Fresh.md) shows a complete ambiguity under obligatory switching and a different randomized design that avoids it. |
| The calibrated hardware pipeline has passed | Hold. The native simulator and the custom simulation disagree on controls. The runner checks below do not support a calibrated report. The [separate four-copy bit-order repair](../Draft-R578/Collaboration.md) stands. |
| Reset time dictates a universal millionfold loss of secure throughput | Withhold. A cost for a selected reset schedule is evidence about that schedule. The reported timing model supplies no protocol-specific security certificate. Device-independent security has separate proof obligations, as illustrated by [Arnon, Renner and Vidick](https://arxiv.org/abs/1607.01797). This review addresses measurement design only. |

There is prior work explicitly treating [non-Markovian noise in randomized benchmarking](https://arxiv.org/abs/2107.05403). The blanket claim about all prior benchmarks assuming memorylessness should be removed. We also use established [betting methods](https://arxiv.org/abs/2010.09686). Our case for this work rests on specific failures a user can reproduce and precise decisions a reader can check.

## Matched costs

Use the ideal raw sign means 0.858458004 and 0.620892998. Target one-sided false alarm probability at most 1% and power at least 99%. One pair consumes two two-copy circuit executions. Under independent shots a conventional fixed-count conditional sign test reaches this target at **348 pairs**. With the half-stake rule, checking after *every* pair and stopping at 476 gives **150.996 pairs on average** and power 0.990033. That is about **2.30 times fewer pairs on average** against this named baseline, at a higher worst-case cap. Neither test is asserted optimal. If the same conditional marginal bounds hold but the dependence within a pair can change with history, the calculated worst-case power at 476 is only 0.970012. A cap of **618** restores the 99% target under [those bounds](Coupling.md).

The included example checks after blocks of 16. One cannot transfer the per-pair stopping numbers to that schedule. Device time, calibration, submission overhead, failed attempts and effects on later readings need separate measurements. The [fresh-assignment comparison](Fresh.md) measures individual attempts and asks a different question.

## Evidence behind the hold

The pasted description concerns v1. The later local v2.0 engine reviewed here has SHA-256 99400fd13ccec17e078bfdbbad159db460ce69c33d9e499272b01047b6a02135. Its model-generated controls are useful for testing code. Gate 2 generates Bernoulli flags with a default baseline probability 0.005 or a chosen response function. Gate 4 uses the smaller arm size and the difference of aggregate weighted means. Under an appropriate design, a statistic based on a sum alone can use aggregates. Those fields cannot document how settings were assigned, establish the conditional null or recover arbitrary earlier crossings. They cannot be substituted for the data required by the new paired product. The new readers do not supply a six-gate pass.

We also ran the original runner, SHA-256 45f1d185f1eae5229b1b15d68d89d01be4185147cb7f7b1d0ee8f8db8aeeb8b6, with the archived **R577 exports**, Qiskit 2.6.3 and Aer 0.18.4. Both jobs exited normally. These are retained unseeded diagnostic logs from a separate runner. They are not regenerated by this package. We did not rerun the entire six-gate suite natively.

| Simulator style | Vacuum / precursor two-qubit counts before → after the runner's optimization check | Folded vacuum / precursor |
|---|---|---|
| [IBM-style log](ibm_heron-run.txt) | 88 → 13 / 14 | 264 → 205 / 204 |
| [Quantinuum-style log](quantinuum-run.txt) | 48 → 68 / 72 | 144 → 204 / 224 |

Both used 16,000 shots per main circuit, 4,000 peak shots, eight twirls and fold checks. The second included 20,000 calibration shots, p-ro 0.015, xtalk 0.02 and pair mitigation. The optimized copy was used for reporting. The runner simulates the twirled circuit separately. These are compiler-dependent counts. A change in count alone does not prove a wrong unitary or identify what a physical device executed. It does fail the proposed count-equality criterion.

In the second log, the raw vacuum reading 0.858375 became **1.019127** after mitigation. A corrected estimator can exceed one in finite samples. More concerning is the [deterministic double-flip control](../Draft-R578/canary.py) that failed to apply the intended channel on this software path. Validate the injected model before interpreting the correction. The earlier [explicit channel calculation](../Draft-R578/pairs.py) is a control with known inputs.

**Release decision.** Share the raw-data readers with simulation labels and their exact nulls. Require a prospective log with known assignments, losses and execution order, independent controls on readout, and an error budget across all decisions before drawing a hardware conclusion. A physical state, circuit fidelity and a future promise of correct behavior each require additional evidence.
