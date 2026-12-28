# Can a clock do more than report a number?

**Daniel John Murray · Bounded Observer · R315 · 28 December 2026 · Working study for review**

[Try the test](index.html) · [146-level proof](Gate.md) · [Protocol](Test.md) · [Passive dynamics](Passive.md) · [Active circuit](Active.md) · [Reproduce](Checks.md)

A clock is part of a physical theory when its reading can govern what happens to another system. We had a rule for sampling one of two clocks with the right average rate. We now ask the clock to rotate an unknown quantum state, including when that state is entangled with a reference.

**Sampling the right clock is insufficient.** If two rotations are applied in random order, their average can give exactly the requested result at the end of an uninterrupted flight. One intervening spin flip can make the actual result perfectly distinguishable from the ideal result. [Example and calculation](Phase.md)

## Three distinct jobs for the same original record

The continuous two-cell model uses weights $1\le w\le4864/3375$. Only after a message is stored does the reader learn the neighbour weight $q>0$. The target rate is $1+q/(q+w)$. The sender and reader have independent resources, no shared seed and no further access to the original input. The component studies use the same numerical tolerance $10^{-7}$ on the indicated task. Their error measures and operational requirements differ.

| Job | Minimum quantum message dimension | What is required |
| --- | ---: | --- |
| Sample once, R313 | 3 | One binary answer with the right probability within tolerance |
| [Drive the spin once](Gate.md), R315 | **146** | One coherent rotation of unit duration within tolerance in half diamond distance |
| Reuse indefinitely, R313 | 456,833 | Accurate binary probabilities after every previous history from the same original message |

These are dimensions, equivalent to capacities of 2, 8 and 19 qubits if rounded up to whole binary registers. The costs count only the information sent. They exclude physical setup, computation and synthesis precision. The first and last rows are earlier results, in R313, Scale. The [middle result](Gate.md) matches a constructive upper bound with an obstruction for every smaller general quantum processor in the stated class. Classical random rounding between 146 labels attains it. It is a new calculation for this model, without a claim of priority.

## A smaller experimental question

[The three-setting test](Test.md) allows a longer rotation and puts the two-level limit under a more accessible test. It accepts 54 or more successes in 57 private randomized challenges. Even with shared classical randomness, a two-level message passes the full test with probability below 1% under the resource restrictions. A device within channel error 0.01 at all three settings misses with probability below 0.26%. A trusted reference and absence of hidden communication are essential. The [interactive page](index.html) shows the probability calculation. No trials have been performed.

## If the physical clock remains in the room

The R314 carrier can also keep its original controls. This changes what can be done.

* [Leave it running](Passive.md). A time-independent coupling with an isolated ground state can drive a spin through a prescribed finite schedule without resetting the carrier. A bound on the three-site example guarantees outside error below $7.91\times10^{-8}$ with total time $160000m^2$ for $m$ unit calls, in inverse penalty units. A resonance example shows why the energy splitting alone cannot promise unlimited reuse.
* [Actively reverse and reuse the controls](Active.md). One circuit uses 18 controlled clock reflections, 17 reflections involving preparation of the common state and three address qubits. It returns the auxiliary systems approximately clean with joint error below $4.34\times10^{-8}$ for one unit. A second design bounds the error across 1,000 intervals. The input-dependent controls must remain available. Physical controller construction and gate precision are additional costs.

Both implementations start with the projected clock fraction $\mu$ in $[0,1]$. To use the target rate $1+\mu$ add the known commuting unit rotation. Neither scheme derives the coupling of that rate to every other physical field.

## Evidence and boundary

[24 Lean statements](Checks.md) verify supporting bounds, scalar inequalities and tail arithmetic. The finite-dimensional quantum arguments are paper proofs with numerical and integer checks. The R314 gravity obstruction remains. A device that can drive a spin by a weighted clock still needs an independent explanation of the response to a change of shape.
