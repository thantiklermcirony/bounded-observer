# When can an observer stop learning a finite device?

**Daniel John Murray · Bounded Observer · R347 · 28 December 2026 · Ongoing research**

[Whole programme](Overview.md) · [Eight-page paper](Paper.pdf) · [Text and equations](Paper.md) · [Interactive examples](index.html) · [Reproduce the results](Checks.md)

If a sealed machine contains twice as many hidden copies of its parts as you think, you might never find out. But you can sometimes learn the outcome probabilities for **every experiment you could ever run through its opening**. And you can prove a minimum amount of memory that must exist inside. Those are different achievements.

## What changed

[R346](../Inside-R346/README.md) found that hidden timing can make two different interactions look alike. Even retaining a long sequence of yes-or-no answers can fail. Here we let the hidden timing device be a finite quantum system. We allow a stronger observer who can retain and compare signals coherently.

The [paper](Paper.md) assumes the same joint unitary each time, an independent tester, repeatable preparation with strictly positive weight in every hidden direction and access to complete exact records. Under these assumptions the first equality of consecutive record ranks, at $m$ and $m+1$, is permanent. Records through $2m+1$ uses suffice to predict every later experiment, including feedback. One can discover the stopping point without first knowing the hidden size. The bound concerns the number of calls in a run. Tomography can require enormous resources across many runs.

A [Lean proof](Balance.lean) checks the underlying exact-length product theorem. A [separate theorem](Replay.lean) goes from the programme's starting law and two reversible elements to a test for commuting translated operations. The algebra reconstruction, memory minima and full experimental interpretation remain arguments on paper. They are open for independent checking.

## What could disprove an explanation?

| Proposed explanation | What would rule it out in the specified model? | Read |
|---|---|---|
| Hidden phases were drawn at the start | A changed interference term after the same operation on both paths | [When the discrepancy must appear](Horizon.md) |
| The memory can pass only classical messages, including feedback | Entanglement between separately stored records, with no bypass | [Three paths](Witness.md) and [four probes](Device.md) |
| All hidden states began equally weighted | Failure of any of three tests on the recovered algebra | [Trace compatibility](Stopping.md) |
| A sealed clock can keep imitating fresh randomness | The optimal gap becomes positive once $2^n>dr$ for hidden dimension $d$ and initial rank $r$ | [Exact distance at power-of-two dimension](Capacity.md) |
| A short list of almost equal ranks is sufficient | A hidden position with very small weight leads to an almost opposite prediction | [Failed forecast](predict.txt) |

For one concrete device, a measured average $u$ predicts two independent correlation settings each with expectation $(1-u)^3$. Their sum can reach 2. The classical-link bound is 1. [Change the interaction](index.html) or [inspect all occupations](device.txt). The signal requires trusted controls and is compatible with standard quantum mechanics.

## What the evidence supports

- [Prediction](predict.txt) checks 3,888 unseen entries, counting matrix positions, and 36 complete tester states on nine simulated devices. [General products](general.txt) checks 106 devices and 307 exact path-count cases.
- [Filter reconstruction](identify.txt) designs two local operations from overlaps on 12 examples in the controlled model. [A sharper test](witness.txt) compares phase order with a negative partial transpose on 61 examples.
- [A published spin experiment](Bethke.md) supplies a separate, retrospective comparison about intermediate choices. Its authors did not perform the proposed four-probe experiment.
- [What fails](Stopping.md) includes a delayed phase, an invalid reference assumption, a large error from a small discarded weight, and a case where every single-use combination is singular.

The result distinguishes complete predictions through a specified opening from a complete physical account of the world. Still to explain are the origin of the opening, the controls available inside the system, the source of fresh preparations and which dynamics nature uses. The [programme overview](Overview.md) relates those gaps to matter, gravity, cosmology, life and subjective experience.
