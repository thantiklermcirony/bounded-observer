# The most revealing observation can come before the end

**Bounded Observer · R442 · Daniel John Murray · 30 December 2026 · Research draft**

[Try the experiment](Draft-R442/index.html) · [Proofs and scripts](Draft-R442/README.md) · [Replay](R442-replay.txt)

Imagine a machine that hands a qubit back after each visit until it lights a permanent warning. We want to tell how much memory would be needed to imitate that machine. Waiting gives the examiner more history to check. It also means fewer runs survive.

In [one worked example](Draft-R442/Model.md), a sequence of all zeros survives a whole run half the time. A sequence of all ones survives a quarter of the time. At a deliberately coarse probability tolerance of one half, the best asymptotic test of the quiet history stops about **72.36% of the way through**. At finer tolerances the best time moves to the end.

A zero costs one unit and a one costs two in the logarithm of survival, before division by the horizon. Counting which histories can still matter gives a Fibonacci recurrence. The memory rate at that tolerance is about **0.69424 qubits per visit**, the base-two logarithm of the golden ratio. The chosen costs explain the number. They are inputs to the example.

[The general result](Draft-R442/Main.md) compares the information carried by an input, the risk of ending the run and the error that the observer can tolerate. The model supplies fresh test systems and lets the examiner store every output. Applying it to an observer who must build those systems inside the same room requires further work.

[The physical check](Draft-R442/Time.md) asks what happens if visits get shorter while the interaction strength stays bounded. Under the stated conditions the cumulative error of omitting the environment can then vanish. Two other devices give exactly the same warning probabilities, yet one has a linear exact dimension cost and the other needs exponentially many dimensions even at a fixed tolerance below one half. A measurement after just one visit can tell them apart. The decisive question is what the observer was able to record besides the warning.
