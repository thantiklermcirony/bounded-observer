# Where does the old record go?

**Bounded Observer R569 · 2 January 2027 · Local research edition**  
[Short paper](Draft-R569/paper/Inside.pdf) · [All notes and checks](Draft-R569/README.md) · [Replay](R569-replay.txt) · [Previous overview](Where-we-stand-R568.md)

Imagine a reader that can follow routes through five reversible doors. It can take a route without remembering which route it took. Or it can keep the possible routes available for a later comparison, with their relative phases intact.

**The same set of routes can destroy the reader's access to a correlation or help it prepare a new reference.** The difference is whether the reader retains control of the route record.

## Why this matters for the programme

In R568 we handed the reader a special pair of quantum registers. Together they let it answer two questions on a particular preparation with zero error in the chosen measure. Each register alone looked perfectly random. The obvious objection was that the reader had been given the very resource that made the experiment work.

[The new protocol](Draft-R569/Blank.md) starts with an arbitrary pair, even one entangled with something else. The reader can use the doors to prepare that special pair with vanishing error as the size grows. There is a bill. **The old input moves into the controls.** If the pair has $q^2$ possible orthogonal states, clearing it reliably by a reversible process requires somewhere with room for nearly $q^2$ states. The construction approaches the lower bound when counted in bits of storage. It assumes clean memory, controlled access to both kinds of route, and stability for a very long time.

[The writing experiment](Draft-R569/Stream.md) then puts a message into the relation between the registers. Neither register alone reveals the label. Together they approach the leading capacity of the pair, $2\log_2 q$ classical bits. The reader can recover the message and return the pair close to its initial blank, while keeping the decoded message elsewhere. The baseline cost grows very rapidly. This is a mathematical construction, far from a practical memory proposal.

## A check that distinguishes two explanations

Imagine a reader allowed only to move forward through a fixed number of steps. In the model its readouts can match what it would see if each step offered a fresh register. Now give it the ability to run part of the sequence backwards. A specific comparison gives a minus result half the time in the shared-register limit. The same test on truly independent slots never gives minus. Both statements include the stated controls and state preparation.

This is a way to distinguish **two mechanisms inside a designed experiment**. The synthetic checks give examples of the contrast. No physical apparatus has been tested here. The theorem says nothing about subjective experience.

## How the other readers changed the result

* **Probe preparation.** I reran the third reader's four checks and matched the transcript. The example showing rapid transfer used two equal phases. [Synthesis](Draft-R569/Synthesis.md) removes that tuning, under explicit generic conditions, and proves an order-of-cost advantage for any fixed moment order at fixed register dimension. In small independent calculations a positive weighted list of 35 words matched the full two-copy average at dimension two with residual below $10^{-9}$. The finite weighted design and the long-time limit of a random walk are different guarantees.
* **Geometry.** I reran the other reader's 44 web checks and recompiled its 13 Lean statements. [Join](Draft-R569/Join.md) shows exactly why detecting nearby edits cannot by itself select a local geometry. Under the stated positive trace rule, keeping distant single edits under control suppresses nearby ones as well. For five doors the total nearby weight is at most of order $N^{-11/12}$ when the distant total stays bounded. The earlier tuned reward fails a positivity check. Correlated changes remain open.
* **Time.** A separate calculation [on the stack's clock](Draft-R569/Layer.md) gives a minimum nonzero frequency. The clock recovered from the massless spatial covariance would need arbitrarily low frequencies. One cannot simply declare the two clocks identical.

## What would change the verdict?

The main remaining problem here is how a bounded system acquires usable clean memory, maintains phase control and writes stable records under one physical evolution. The present mechanism moves that question to a specific place where the accounting can be tested. It cannot create an endless supply of blank memory in a finite closed machine.

The next test for the third reader is whether the compiled operations mix the full two-copy space at a rate that stays positive as the dimension grows. The one-copy argument and the fixed-size speedup do not establish that. A shrinking second-moment gap would identify a constraint that neither calculation detects.

The package contains thirteen Python checks and sixteen supporting Lean statements in R569. Most of the mathematics remains in written arguments for independent review. Earlier editions are preserved, including failed proposals. This is progress on the observer and memory part of the programme. The underlying ensemble, geometry, universal clock, particles and physical identification remain open.
