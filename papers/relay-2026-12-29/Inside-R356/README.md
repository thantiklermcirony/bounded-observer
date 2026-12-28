# What can one detector learn about the whole network?

**Daniel John Murray · Bounded Observer · R356 · 29 December 2026 · Research in progress**

[Illustrated paper](Return.pdf) · [Text](Return.md) · [Try both experiments](index.html) · [Whole programme](Overview.md) · [Replay and formal scope](Checks.md)

Suppose you can send a signal out from one point and ask whether it came back. A bell rings at unpredictable times. At each bell you can reverse the sign of the wave at one labelled site. You never read a stopwatch or look inside the network.

**In this model you can work out what detectors at every other site would see.** The clocks and switches are real resources the model must supply. The theorem needs exact return probabilities over repeated preparations. A single yes or no is just one trial.

The data do something else. Make a table with one column for each history and one row for each follow-up question. Its rank counts the independent ways the past can affect those answers. On three connected sites the full probability table has rank six or nine. That difference tells us what motions the switches can generate, and whether some of those motions can remember the order in which their local clocks were adjusted under a specified fitting rule.

## Read one argument from end to end

1. **Which network is the clock measuring?** [Order](Order.md) shows that an energy in an inaccessible part of the system can change a proposed graph without changing any allowed observation. [Sector](Sector.md) uses only accessible controls. The price is that local energies disappear from the first comparison.
2. **Get the lost differences back.** [Signs](Signs.md) reconstructs the Hamiltonian up to site phases, energy origin and one global reflection. The sharp worst-case order is twice the site count. [Hidden in Lean](Hidden.lean) checks the lower-order obstruction. With extra detectors and oriented phase controls, [Panel](Panel.md) gives a signed comparison from sixteen settings and [Interfere in Lean](Interfere.lean) links it to the original return law.
3. **Remove the stopwatch.** [Events](Events.md) uses the bell alone. The wait is exponential, independent and has a fixed rate. In five simulated examples the learner takes only scalar return probabilities at a single site, a size and a rank bound. It predicts every entry of the hidden position transition matrix. [Window in Lean](Window.lean) checks the finite-word argument after the waiting rule is specified.
4. **Fit the clocks.** [Curvature](Curvature.md) solves the two successive derivative fits. It proves when local rate changes commute and gives a square where the same final rates leave different energy gaps. This order effect concerns changes of clock parameters.
5. **Join the results.** [Symmetry](Symmetry.md) proves that the history rank, the generated motions and the order test on all those motions pick out the same two cases for at least three sites. [Integer replay](symmetry.txt) covers all 770 labelled connected supports on three through five sites, with one assignment per support and 21 extra examples.
6. **Ask for a distinct prediction.** [Travel](Travel.md) predicts what a second observer would find by measuring position at every bell. For four diamonds at unit rate, each negative loop adds exactly 26 readings to the average round trip. All 16 layouts have the same link strengths and clock resistance.
7. **Keep the failure.** [Self](Self.md) includes a field's own energy in the proposed coupling. Two preparations of the same calibrated star refute the identification of its mean response with the assigned mean energy. Subtracting a common background cannot fix this discrepancy.

## Three decisions a laboratory could test

| Test | What is supplied | Proposed cost | Ideal risk bound |
|---|---|---:|---:|
| [Two sites](Witness.md) | One detector, sign control, separate controllers and random waits | 10,240 reset trials | Below 2.4% for the target or a fixed table of rank at most three |
| [Three sites](Symmetry.md) | The same access on a triangle, at a different rate | 156,800 reset trials | Below 3.9% for the target or a fixed table of rank at most six |
| [Thirteen sites](Travel.md) | Full position readout at each bell, four diamond cells | 1,000 round trips with stated caps | Below 4.86% including timeout |

These are different protocols and prospective error bounds. The first two require independent trials, no information leak across a controller handoff and no unmodelled clock drift. Their total time is random. A rank certificate rules out a specified memory bound. By itself it cannot identify a unique physical implementation. No new laboratory data, universal spacetime metric or theory of subjective experience is claimed.

## What comes next

Build a timing source and memory inside the same finite motion. Determine which predictions survive when that source can run down, correlate with the traveller and leave a record of when it acted. The answer must include the physical cost of restoring the apparatus. For the field, the paired preparations in [Self](Self.md) give a concrete test any proposed repair must pass.

[Previous study](../Inside-R355/README.md) · [File-by-file checks](Checks.md) · [Study manifest](SHA256SUMS.txt)
