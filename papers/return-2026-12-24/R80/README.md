# Can a measuring device check itself from the inside?

**Bounded Observer programme · Daniel John Murray · R80 · 24 December 2026 · Ongoing local research**

[Try the interactive](Demo/index.html) · [One working machine](Capture/README.md) · [Reproduce](Checks.md) · [Earlier R79 edition](../R79/README.md)

Give two readers fresh objects. Pass one small reference from the first reader to the second. Lock away the first notebook. Wait until both answers are written to choose which question to ask about them.

The first object's energy can still be inferred, imperfectly, from the second answer. **The new calculation tells us when that trace becomes unavoidable without looking at the reference in transit.** The same analysis gives a way to catch devices that have access to more memory than they declare.

The strongest example puts the source, both meters, the notebooks, a clock and the test itself in one quantum system. It uses three excitations throughout. Its written answer disappears when the closed dynamics reverse. One directed transition to storage is sufficient to keep the answer in the open model. The source of that direction is now an explicit physical question.

## The experiment in three numbers

| Question | Model result | What could go wrong |
|---|---|---|
| Can the first signal leave no trace in the second answer? | A device does this at 0.298583372726. At 0.298583372727 a positive trace is compulsory. The score is a minimum of five response contrasts. | The bound requires independently tested signals, fixed devices and only one nondegenerate qubit passed on. |
| Could a larger memory reveal itself? | Two measured entries must obey $u^2+v^2\le1$ for one qubit. A three-level system reaches $(1,1)$. Even the best qubit substitute then misses by 14.64 percentage points on some input. | The test requires calibrated partners and invariant readout. An extra message could also defeat the restriction. |
| Does capturing a record more forcefully always help? | For the specified nine-position clock the mean time is $9/\kappa+134\kappa/(735\gamma^2)$. It is smallest at $\kappa/\gamma\simeq7.026$. | The rate law assumes one state-independent absorbing transition. A reversible device can undo the record. |

These are distinct tests. The balanced two-meter device realizes the first comparison. The three-level target in the second row is a different measurement designed to challenge the carrier assumption.

## Reading order

1. [Device · Choose the question last](Device/README.md). Three independent signal–partner pairs replace a sender who knows the test labels. For the full measurement one can reconstruct all 20 real coordinates per invariant effect. For the trace test six simple choices suffice. A 0.30 score implies at least $\sqrt{24/25}$ squared Bell overlap for a two-level reference partner under the calibration assumptions. A 15-level partner can reproduce that score with a separable reference pair.
2. [Blind · Infer what happened in transit](Blind/README.md). The five observed responses force the trace. This note includes the zero-trace rival and **corrects the $P_1$ formula in R79 Echo §4**. The correct term is $w^2$. The archived value $3/8$ and the direct simulation are unchanged.
3. [Cut · Count what can be compared](Cut/README.md). Separate local tests recover 12 coordinates. One contact per trial permits all 20 across repeated trials. The same note derives the qubit-disk test and the sharp error for a family of substitutes.
4. [Source · Challenge preparation independence](Source/README.md). A shared preparation can pass the six marginal tests and erase the trace. Another substitute matches every three-slot marginal yet fails a four-slot reset comparison. The product of two recorded signs changes from $3/32$ to zero.
5. [Tape · Count the blank memory](Tape/README.md). For the specified conditional output states, exact writing costs four clean bits per pair under conservation and three with unrestricted unitaries. The six scores alone cannot justify this memory claim.
6. [Clock · Check the time signal](Clock/README.md). A static path executes the two readers. The analysis prices a reliable ready flag and quantifies the trade between completion and throughput for an open stream.
7. [Capture · Put it together](Capture/README.md). The integrated model compares [192 predicted probabilities](machine.txt) with full propagation. The [storage calculation](capture.txt) checks a time law for reflected chains and the exact optimum on this apparatus. The open machine uses a single directed transition. The separate open stream in Clock uses directed jumps on every bond.

## A test with a rejection rule

Freeze the device and validate isolation independently. Use the [partner protocol](Device/README.md) to estimate $b_1,v_1,b_2,v_2,a_2$ and use the first energy batch to estimate $H$. Each is an average of signs. The independently chosen questions can be assigned after the notebooks have been sealed. Keep every trial and audit leakage and failures separately.

For illustration, assume independent identical trials, eight million per question, and absolute systematic error at most 0.0005 on each mean, established separately. Six one-sided Hoeffding bounds at statistical margin 0.0015 cost at most $6\exp(-9)<0.000741$ in total. If all five observed contrasts are at least 0.304, their underlying values are simultaneously at least 0.302 on the good event. If the observed $H$ is also at most 0.013, the true $H$ is at most 0.015 on that event. This contradicts the strict [0.302 row](Blind/results.txt). Such data would challenge the joint model and calibrations. No individual cause is identified. These sample sizes illustrate a conservative bound. They are not a report of collected data.

For the balanced construction the predicted shift is **7.65 percentage points**. A second challenge compares early and late captures. In the specified model the entire distribution of finished records must agree across capture times. The time of completion is observable evidence about whether the clock is carrying a hidden message. Agreement alone cannot exclude all such messages.

## What this does for the larger programme

The [R78 study](../R78/README.md) asks what can be retained when paths meet. [R79](../R79/README.md) asks what one reading leaves available for another. R80 brings the tests and the cost of keeping records inside a common finite construction. It narrows a physical question that the earlier calculations could set aside. **What makes clean, protected records and directed storage available to a subsystem over many cycles?**

The model supplies quantum composition, the energy spectrum, probability rule, invariant gates, couplings, initial low-entropy registers and, for persistent storage, a reservoir. Deriving those inputs from a common law remains open. There is no derivation here of the observed particle spectrum, gravity, cosmological initial conditions, life or subjective experience. The next test should give the reservoir a finite size, allow reverse transitions and charge it for preparation and reset. Compare machines at a fixed error, retention time and output rate. A result that survives those controls would explain more than an additional ideal circuit.

The methods have precedents in [entangled-input tomography](https://arxiv.org/abs/quant-ph/0012071), [quantum reference frames](https://arxiv.org/abs/quant-ph/0610030), [energy-constrained measurements](https://arxiv.org/abs/1211.2101) and [state transfer with fixed couplings](https://arxiv.org/abs/quant-ph/0309131). The notes derive the particular comparisons from explicit assumptions. They make no claim of priority, experimental confirmation or a complete formal derivation of nature.

---

[All R78–R101 studies](../README.md) · [Run the original checks](../CHECKS.md) · [Full research archive](../../Bounded-Observer-R101.zip)

This is a reading copy. The replay archive keeps the original directory structure and checksums.
