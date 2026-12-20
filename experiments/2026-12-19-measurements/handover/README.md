# When One Bit Is Too Little

E03 · 2026-12-19 · Decision theory and AI exercises

[Read the paper](source/release/When-One-Bit-Is-Too-Little.pdf) · [Download the original kit](Bounded-Observer-Discovery-Records.zip) · [Reproduction guide](source/README.md) · [Offline lab](source/release/one-bit-lab.html)

**How much must a handover preserve for the next observer to make the best decision?**

In the sorting example, silence and a single bit both leave a worst-case loss of 11 percentage points when each message selects a fixed action. Three messages remove the loss. In a separate AI exercise, sessions identified the decisive evidence or limit in 9 of 12 cases and chose correctly in all 12 after disclosure.

**Limits.** Allowing random choices changes the guarantee. The AI sessions used one assistant system and could write full notes. Their scores do not test the one-bit limit.

**Where to check.** Pages 2–3 prove the message bound and analyse random choices. Pages 4–6 report the AI exercises. Page 7 applies the distinction to synthetic qubit records.

## [Which Bit Should a Qubit Controller Keep?](source/release/Which-Bit-Should-a-Qubit-Controller-Keep.pdf) · E04

**Can the controller choose its best stored bit from pairwise summaries of the circuit label and two readouts?**

Three synthetic runs agree on every pairwise table and the primary score. The best bit changes from OR to the circuit label alone to AND. Given all three pairwise tables for these binary variables, counting trials with three ones fixes the entire joint table.

**Limits.** This one-page companion condenses the example on page 7 of When One Bit Is Too Little. Its identical panels illustrate an ambiguity. They supply no independent hardware evidence.

**Where to check.** Page 1 gives the joint counts to retain, the three constructed runs and a proposed test on held-out panels.

## Follow the evidence

The [assessment](source/results/all-items.csv) separates evidence requested from decisions made. The [reset example](source/bridge/README.md) uses one bit per trial. The sorting problem uses one message per batch. The archive contains the answer key.

Related reading · [The Experiment You Cannot Choose from Your Evidence](../choice/README.md) · [The Rare Readout After Reset](../reset/README.md)

[All 21 papers](../../../papers/records-2026-12-20/README.md) · [Results and corrections](../../../papers/records-2026-12-20/FINDINGS.md) · [Verification](../../../papers/records-2026-12-20/CHECKS.md)
