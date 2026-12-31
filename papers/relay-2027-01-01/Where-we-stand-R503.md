# R503 · What counts as a shared fact?

**Daniel John Murray · Bounded Observer · 31 December 2026 · Local research draft**

[Try the interactive comparison](R503-reference.html) · [The result](Draft-R503/Shared.md) · [Reading guide](Draft-R503/README.md) · [Machine checks](Draft-R503/Kernels.md) · [Replay](R503-replay.txt)

> What can observers inside a world establish together, and what must they be able to do to discover when they are jointly mistaken?

Two people can copy the same faulty clock. They will agree forever. Give them a second way to time an event and the agreement becomes testable. What matters is whether their records rule out a different answer to the next question they can actually ask.

## A result that bears directly on that question

Start with two laboratories. Allow them every local reading and every correlation made by comparing one reading from each. In the smallest real example they have **nine independent numbers for a system with ten symmetric directions**, counting normalization in both. Two possible preparations agree on all nine and give opposite certain answers to the tenth. Repeating those nine comparisons forever changes nothing.

R503 proves a surprisingly sharp alternative within a specified finite real algebra model. Give the laboratories one particular joint yes/no question built from two local quarter turns. **If their complete local table cannot hide opposite certain answers to that one question across the full state space, it determines every symmetric reading of the system they generate.** They must share an operation whose square is minus the identity, the mathematical role of the imaginary unit. The choice of sign is conventional.

There is also a second route. With suitably fine local filters and a source giving every nonzero projection a chance, the joint sign has only one possible outcome exactly in the shared case. Without alignment both outcomes can occur. If the measuring devices can prepare the two branches, one fair randomization can make the local tables identical while leaving those opposite answers intact.

This is a theorem about access under specified rules. It assumes the split into laboratories, real linear composition, compatible operations across the split and a simple centre on each side. The demonstration uses synthetic matrices. A physical test would also need calibrated filters, a way to make the joint reading and a bound on how easily a rare branch can escape detection.

## A cost an observer can calculate

In the [finite reference example](Draft-R503/Reference.md), two laboratories must decide which of two opposite signs their source carries. They can share messages and process all their own samples together. The reference and the target are equally noisy. Each has a correlation magnitude of 0.6. The two hypotheses start equally likely. In this table the allocation is chosen in advance.

| Target pairs | Calibrated reference pairs | Best chance of a correct answer |
|---:|---:|---:|
| 10 | 0 | 50% |
| 9 | 1 | 78.83% |
| 5 | 5 | 89.09% |
| Unlimited | 1 | 80% ceiling |

**If the observers use early answers to decide which source to check next, they can do even better.** With the same budget of ten pairs the [exact adaptive optimum](Draft-R503/Adaptive.md) is 91.44%. Each number is a model calculation. The best attainable result depends on what the observer can do with the record. More of the same data cannot replace an independent reference. How the observers acquired and calibrated that reference remains part of the explanation they owe.

## Can they check the reference for themselves?

[One model gives a sharp answer](Draft-R503/Record.md). The two laboratories agree perfectly on the ordinary bit in every row of the example. Yet the more reliably an outside memory can tell which bit they have, the less useful their pair can be as a reference for a different question. At one extreme the outside memory can read the bit perfectly and the laboratories are at chance on the other question. At the other extreme the outside memory has no advantage and the laboratories can answer perfectly. A second local comparison lets them see the difference in this family. Each task is scored separately. The memory stays outside the laboratories during the target test. The laboratories receive no extra label tied to the individual reference draw. Physical calibration would need signed estimates with joint uncertainty bounds from separate trials, which cost additional draws.

## Six questions to ask before claiming a derivation

| Question | What the work establishes | What was supplied or remains open |
|---|---|---|
| Where did space enter? | The founding loop result and this comparison need no spatial metric or coordinates. | Labels and the split into two controllable sides are given. Why there are local regions with a particular geometry is open. |
| Where did time enter? | Paths compose in order. Some clock comparisons use just the order of arrivals. | Algebraic order alone supplies neither a duration nor an arrow. The recent clock models assume evolution in real time or a sequence of ticks. |
| Where did objects enter? | Two candidate histories can be distinguished if a permitted continuation separates their observable predictions. | The menu of operations and candidate histories is given. Why a record persists and refers to the same object through change requires a dynamics. |
| What does agreement establish? | A table may determine all readings in a stated algebra. Alternatively a concrete pair can agree on the table and disagree elsewhere. | Copying a mistake gives agreement too. Even full agreement within one menu leaves extensions of that menu open. |
| Was quantum structure derived? | The founding theorem proves an equivalence to a finite complex trace representation. R503 identifies a criterion for shared complex structure starting from real algebras. | The founding route supplies complex loop weights, composition, reversal and exchange positivity. R503 already supplies finite real linear algebras. Joining these results still needs a reason for the operational premises and for the physical loop scale. |
| Why this world? | A counterexample locates a missing comparison. A positive theorem can show that no rival in a defined class survives it. | A universal dynamics, matter content, constants, cosmological history and the emergence and experience of observers remain unresolved. |

Read the [original theorem](https://github.com/thantiklermcirony/bounded-observer/blob/main/papers/one-law-2026-12-17/formal/InsideKernel/Law.lean), [assumption register](https://github.com/thantiklermcirony/bounded-observer/blob/main/docs/assumptions.md) and [programme map](https://github.com/thantiklermcirony/bounded-observer/blob/main/docs/programme-overview.md) alongside these answers. The formal reversal of a path need not be a physically executable undo operation.

## What would move the programme most?

The next question has become sharper. **Can the observers build the decisive joint comparison out of the same acts that let them keep, exchange and correct records?**

An especially useful rival is a pair of real two-level systems that can exchange arbitrary ordinary messages after local operations. Even when each side processes arbitrarily many independent copies together, [one sign can remain hidden](Draft-R503/Copies.md). A known independent reference can resolve it. A device that can bring the systems together and measure the missing sign has more power. It can even repair the missing information without a shared imaginary unit, given sufficient controls. Thus the existence of observers who can correct records does not by itself select complex quantum structure.

For the next proposed law, name a pair of surviving alternatives, the smallest intervention that separates them, and the physical resources that implement it. Then let the alternative use those same resources. If it still works, record the non-uniqueness. If it fails, identify the exact assumption responsible. If no permitted experiment distinguishes the alternatives, say which predictions are unique and leave the interpretation open.

The same question organizes the clock results. Two different devices give every required ordinary two-read average. One extra coherent comparison tells the devices apart. The [guide](Draft-R503/README.md) separates the clock calculations from the formal algebra result. No physical observation or external scientific endorsement is claimed.
