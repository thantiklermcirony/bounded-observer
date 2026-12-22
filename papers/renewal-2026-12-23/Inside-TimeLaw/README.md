# Can a shared record define time?

**Daniel John Murray · Bounded Observer · 23 December 2026 · R33 · Working paper**

[20-page paper](Inside-time-law.pdf) · [Interactive comparisons](index.html) · [Proposed two-qubit trial](Trial.md) · [Proof and replay guide](Checks.md) · [Public R22 starting point](https://thantiklermcirony.github.io/bounded-observer/records.html)

## Start with a record and two laboratories

Each laboratory holds one half of a pure quantum state. Give them as many independent copies as they like, and let each act on its own side. Suppose their actions barely disturb the original joint record. Which other joint records must they also leave almost untouched, even as the number of copies grows?

**Every correlated answer is on the same curve.** In matching bases the starting record has amplitudes √pᵢ on the matching labels ii. The allowed records have those same amplitudes multiplied by phases exp(it log pᵢ), with one common t. The input to the test includes no Hamiltonian. The candidate can initially be mixed. Requiring a correlated answer is important. Under all product channels, independent copies of the two marginals also pass.

This is the modular time family associated with the chosen record. What has been derived here is an operational classification in finite quantum mechanics. The physical origin of the record, the division into laboratories and any actual progression along the curve remain open.

## What a clock can recover

The largest ratio K between the square roots of the two failure probabilities measures how vulnerable the second record is. The bound includes private local memory and its disposal.

| Shared probabilities, normalized | What time looks like under this test |
|---|---|
| 3, 2, 1 | A line. From the sharp uniform gain recover the absolute separation as (K − 1/K)/2. |
| 2, 1 | A circle. Records repeat every 2π/log 2. |
| 1, 1 | One point. The shared state supplies no progressing clock. |

The sharp uniform gain is a supremum over finite experiments. Exact agreement alone can miss incompatible phases. A sufficiently late common time can imitate a rival in a finite comparison. See pages 11–12.

## What changes when one laboratory can send a message

With unlimited independent uses of a fixed memoryless channel, a distinct shifted record remains protected exactly when the channel's output is independent of its input. A single classical bit suffices to destroy the uniform protection for the 2-to-1 example, using enough spare shared pairs. The paper gives a finite bound for that cost. This argument assumes the laboratories have no uncounted shared quantum resource.

**A smaller experiment tests the finite inequality.** Prepare one pair per trial with amplitudes 5 and ±1, normalized by √26. Keep the sign hidden and run the same procedure in both cases. A verifier then checks whether the original input survived.

| Failure probability | Calculation |
|---|---:|
| Plus input, transmitting a bit with 10% error | 5.269% |
| Maximum compatible minus rate for separate operations at that plus rate | 11.854% |
| Minus input, transmitting a bit with 10% error | 16.648% |

A leaked preparation sign or a spare entangled pair can also violate the bound. The [blind trial](Trial.md) gives controls, conditional error estimates and a calibration budget. No hardware trials have been run. All predictions follow within conventional quantum theory.

## Where this fits

The [R17 paper](https://github.com/thantiklermcirony/bounded-observer/blob/f37e6b11d740dbf4be793412d338a82ace1d63e8/papers/memory-2026-12-23/Inside-Pace/Invisible-swap.pdf) starts with a generator and asks which generators pass a comparison of two operation orders. Here the test starts with joint states. It recovers the same logarithmic dependence from a different requirement. The preceding local paper, *When good clocks mislead together*, explains why successful single-clock calibration need not justify a joint time assignment.

The [proof guide](Checks.md) distinguishes 66 compiled formal results from the remaining written arguments. The strongest results to challenge are the product-channel estimate on page 8, the comparison with a communicating pair of laboratories on pages 13–17, and the one-use result on pages 18–19.
