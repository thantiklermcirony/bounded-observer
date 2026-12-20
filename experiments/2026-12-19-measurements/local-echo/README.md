# Counting a Hidden Boundary from One Station

E01 · 2026-12-19 · Exact network model

[Read the paper](source/Counting-a-hidden-boundary.pdf) · [Download the original kit](Local-echo-experiments.zip) · [Reproduction guide](source/README.md)

**Can an observer count links leaving its neighbourhood using only local echoes?**

In the 14-site model, one excitation gives identical local echoes at both stations forever. Two interacting excitations first distinguish them at tick five. Under the stated connectivity rules, five local readings recover six outgoing links at one station and four at the other.

**Limits.** Changing the degree of one site can make the same five readings compatible with either ten or eight outgoing links. The count depends on the network assumptions.

**Where to check.** Sections 1–3 derive the timing and count. Section 4 gives the exhaustive check and counterexample. Sections 7–8 examine switching links.

## Follow the evidence

Compare the [exact decoder](source/recover.py) with the [exhaustive check](source/final-checks.txt). The mark-one-link scan in A01 and the two-excitation experiment here allow different operations.

Related reading · [When Would AI Expose the Euclidean Error?](../../2026-12-18-records/ai-essay/README.md) · [What the Echo Can Prove](../../../papers/records-2026-12-20/01-echo/README.md)

[All 21 papers](../../../papers/records-2026-12-20/README.md) · [Results and corrections](../../../papers/records-2026-12-20/FINDINGS.md) · [Verification](../../../papers/records-2026-12-20/CHECKS.md)
