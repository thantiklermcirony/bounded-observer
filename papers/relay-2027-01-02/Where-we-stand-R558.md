# How much of yesterday has to survive?

**Daniel John Murray · Bounded Observer · R558 · Local research edition · 1 January 2027**

[Full guide](Draft-R558/README.md) · [Formal proof](Draft-R558/Meter.lean) · [Receiver](Draft-R558/Receiver.md) · [Trapping](Draft-R558/Escape.md) · [Replay](R558-replay.txt)

A van can reach the same depot by many roads. What would it take for its dashboard to tell us the town it left from? If there are exactly enough display states for the possible towns, and every trip must report the right town at the same depot, there is no room to keep a second story about the road taken. The [finite theorem](Draft-R558/Source.md) makes this precise for deterministic updates on a connected network with nonnegative path weights.

We used that idea on a ring which can gain or lose places during measurement. The starting size is 35 or 36. A moving marker tracks local steps and also counts one type of change to the ring itself. A receiver next to its starting point reads the answer. **One read succeeds with probability above 95% throughout a specified time window** under the stated couplings. All blanks count against it. Every ready answer is right. Skip one kind of change and mistakes appear at the first possible arrival.

An earlier construction used hundreds of preparations to infer initial size from the chance of contact. Here we supply an origin, a direction, a carried bit, a 112-level receiver and a time window. It is a different instrument. [Another route](Draft-R558/Focus.md) keeps the original contact question and replaces a bank of clocks with one prepared wave per run.

**The most useful failure** came from extending the exit path forever. The mere existence of an exit did not guarantee that the signal left. A trapped mode survives. Two coupled lanes remove that obstruction in the specified finite-core model and give arbitrarily reliable finite windows in principle. Eventually a finite apparatus can return to its earlier state.

The formal check covers 13 new finite statements and 17 reused ones. The continuous-time estimates combine written mathematics and computations. This is a conditional way to build a reader inside one possible world. We still supply that world's dynamics and the reader's resources. It gives no derivation of the laws of our universe or of experience.

**Next decisive test.** Can the task be done with the original symmetric, changing ring using only indistinguishable moving components and local interactions, with no labelled origin? The fixed-size [two-bit study](Draft-R558/Study.md) helps isolate why this is difficult.
