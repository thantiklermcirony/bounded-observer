# Can an observer move the record faster by acting on it?

**Daniel John Murray · Bounded Observer through R426 · 30 December 2026 · Research draft**

[Guide](Draft-R426/README.md) · [Previous result](Where-we-stand-R425.md) · [Main proof](Draft-R426/Origins.md) · [Replay](R426-replay.txt)

Imagine a queue in which nobody can pass. A detector asks one question about a marked traveller. Have they reached the far side? A distant observer uses the answer once to tell which of two signals was applied near the start.

The mark can now change how nearby travellers move. A single device has to work from any of a range of starting points just behind the signal, or on average when one is drawn uniformly. In this model, giving the mark that influence still leaves a hard limit on when the answer becomes useful.

At equal densities the best time grows as the **square of distance**. With a fixed positive density advantage behind the mark it eventually grows **in proportion to distance**. More precisely the best time multiplied by the interaction strength scales as $D^2/(1+(p-q)D)$ for cut distance $D$ and densities $1/4\le q\le p\le3/4$. This is for one visit, worst error at most 44% over the specified signal bands and reading times, no overtaking, and bounded extra memory.

## Why the starting point matters

For each starting point, count the possible arrangements of the queue. The dynamics must preserve the distinctions between them. A machine that produced many early arrivals from a wide range of starts would have to fit more distinguishable preparations into the same scarce set of final arrangements than the dynamics permits.

A [second calculation](Draft-R426/Blocks.md) shows why counting alone cannot settle the case of a single exact starting point. If a device can rearrange the whole line at once, it can use those rare arrangements much more efficiently. A local machine has to reach them one step at a time. Whether it can realize the same saving is open.

For the wider programme the valuable constraint is **how many preparations one physical law must handle**. The result still takes the line, its local dynamics class and the readout rule as inputs. It describes the cost of a particular physical record. It gives no evidence that all observation requires this mechanism.
