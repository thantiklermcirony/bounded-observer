# R557 · When a clock can write a memory

**Daniel John Murray · Bounded Observer · 1 January 2027 · Local AI-assisted research edition**

If two journeys lead to the same place, can a bit tell which one happened? This study gives a finite test for that question, constructs a clock that records an earlier encounter while the pair continues to move, and works through a case where one direction of travel gives a misleading picture of separation.

## Start with the question you want to check

| Question | Result | Evidence |
|---|---|---|
| Can a bit carry history beyond the present site? | Up to order $2R+1$ suffices to decide this for reversible bit updates on a connected graph with nonnegative weights and radius bound $R$. The bound is sharp. | [Proof and scope](Echo.md) · [Lean](Latch.lean) |
| Can a finite clock use the same free motion as the measured pair? | A bank of identically moving reference rings can trigger a persistent signal over a finite read window. A separate conditional update couples it to the memory. | [Construction and error bound](Reference.md) |
| Will repeated copies of the same record agree? | In the ring clock design, the chance of any disagreement among up to 1,000 specified copies is below 0.24% per preparation. Extra probes and blanks are assumed. | [Readout stability](Repeat.md) |
| What if we can build a simpler clock with an independently chosen rate? | An array of two-state systems implements the trigger. One spin can reverse the signal. At 511 the simulated signal is useful. Larger clocks have analytic guarantees. | [Analytic bound](Clock.md) · [Simulations](ClockNumerics.md) |
| Does a growing gap imply two groups are separating? | In one effective model a chosen route grows by a factor of 1.94 while the mean shorter route shrinks. A two-record event tests both routes and keeps the discarded trials in view. | [Measurement and calculation](Arcs.md) |
| How does this relate to established physics? | The method uses reversible gate clocks, signed walks and a controlled comparison of an interacting instrument with an ideal switch. | [Sources](Sources.md) · [Graph precedents](Echo.md) |

## What is new in this calculation

R556 put an observer outside the apparatus to inspect contact at exactly time 10, or supplied an independent source of stochastic ticks. In R557 one time-independent Hamiltonian evolves a clock, the measured system and a memory throughout. The reader can arrive once at any time from 15 to 25 and use the same decision rule. The clock can change the physical system. Estimates include the resulting error in the record.

The initial size is one of 35 and 36. Using the free motion of the same pairs in all the rings, a sufficient bound takes 1,440,000 reference rings per preparation, 600 independent preparations, a shared threshold calculation within each apparatus and fresh blank bits. The 511-spin simulation uses a different clock and a separately specified rate. The numbers must not be interchanged.

The observer still receives a special initial state and a designed coupling. A shared counter can track the crossing, but the local dynamics that would create and operate it between separated systems has not been derived. The result is a conditional existence statement. There is no demonstration that nature selects this operator, no eternal memory in an isolated finite system and no evidence here for a cosmological law or for subjective experience.

## Replay

- [17 dependency reports](Latch-log.txt), [comparison targets](Questions.in), [configuration](comparator.json), [comparison code](compare.py), [verification script](verify.py) and [checksums](SHA256SUMS.txt)
- [Finite graphs](echo.py) · [Results](echo.txt)
- [Reference clock](reference.py) · [Bounds](reference.txt)
- [Contact input from R556](contact.py) · [Bounds](contact.txt)
- [Spin clock bounds](clockbound.py) · [Results](clockbound.txt)
- [Spin simulation](clocknum.py) · [Ring implementation](pair.py) · [Short transcript](clocknum.txt) · [Extended transcript](clocknum-extended.txt)
- [Two gaps](arcs.py) · [Results](arcs.txt)

Only the finite walk and recording theorems in Latch are formalized. The clock perturbation estimates and spectral interpretations are on paper, with numerical checks. There has been no independent human review or physical experiment. Rooted signed walks and gate-labelled clock Hamiltonians have prior literature. The project builds on the parallel notes *Does pull hold it?* and *Do lumps part?*. Their contribution and the differences from the reduced calculation are identified in the papers.

Run in a trusted working tree with assertions enabled. The first command needs only Python. The next two reproduce floating-point transcripts and may differ in the last digits across systems. The extended run includes the larger spin clocks and the two-gap model. The reference environment used Python 3.11, NumPy 2.3.3 and SciPy 1.16.2.

~~~text
python -B verify.py --numeric
python -B verify.py --models
python -B verify.py --extended
python -B verify.py --lean PATH_TO_FORMAL --compare
~~~

The last command uses Lean 4.37.0-rc2 and Mathlib at 6ab08a033f29692d52a38863426c26b85ddbd89e as in the [formal project](https://github.com/thantiklermcirony/bounded-observer/tree/ed516a7d74aa1bb938a6b74c397c61a6c1f41e22/papers/one-law-2026-12-17/formal), with Mathlib built and leanexport, con-leche and con-ron available in the toolchain bin directory. Latch imports no earlier project theorem. The separate challenge file has proof placeholders. The solution has none. The control changes the stop order from $2R+1$ to $2R$ in the target. Both tools are expected to detect the change. The odd-cycle examples establish that the modified statement is actually false.
