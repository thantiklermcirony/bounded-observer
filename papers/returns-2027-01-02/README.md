# R573–R574 · What returns reveal

**Daniel John Murray · 2 January 2027 · Research edition for review**

What can an observer learn by recording a few comparisons, or just the times a detector flashes? The two studies start from [R572](../scales-2027-01-02/README.md), which gives a scale response on certain flat periodic geometries. They make different demands on a measuring device.

| Start with | Main result | Where to check |
|---|---|---|
| [R573 · Four bits and a ruler](Draft-R573/paper/Four-Bits-and-a-Ruler.pdf) | Four binary comparisons can test a scaling relation under matched conditions. A distorted volume reading can imitate a change of dimension. | [Overview](Where-we-stand-R573.md) · [Study and limits](Draft-R573/README.md) · [Replay](R573-replay.txt) |
| [R574 · Five ticks](Draft-R574/paper/Five-Ticks.pdf) | A reversible hidden walk and an ideal quantum monitor can match every four-tick word. A fifth tick separates their exact laws at weak positive coherence. | [Overview](Where-we-stand-R574.md) · [Study and limits](Draft-R574/README.md) · [Replay](R574-replay.txt) |

For the shortest route through the mathematics, read [the comparison](Draft-R573/Four.md), [the one-port walk](Draft-R574/Returns.md), [the quantum monitor](Draft-R574/Monitor.md) and [the matching alternative](Draft-R574/Sharp.md). Relaxing detailed balance leads to a different question about [classical memory](Draft-R574/Memory.md). The [mesh simulation](Draft-R574/Mesh.md) tests the connection to geometry. The [circuit protocol](Draft-R574/Run.md) awaits measurement.

## Reproduce this edition

[Both studies](../Bounded-Observer-R574-review.zip) · [SHA-256](../Bounded-Observer-R574-review.zip.sha256) · [R573 alone](../Bounded-Observer-R573-review.zip) · [SHA-256](../Bounded-Observer-R573-review.zip.sha256) · [Study registry](../../registry/studies-R574.json) · [Lean directory](../../proofs/relay574.md)

From the repository root run `python -B papers/returns-2027-01-02/verify.py` for the [edition manifest](EDITION-SHA256SUMS.txt), archive contents and index. Each study guide gives the environment for replaying its calculations and formal proofs. Across both studies there are 25 standard calculation transcripts and 65 supporting Lean declarations. A [separate ideal statevector simulation](Draft-R574/circuits/qverify.txt) checks the four circuits. The written arguments and physical assumptions extend beyond the formal statements. Independent review remains open.
