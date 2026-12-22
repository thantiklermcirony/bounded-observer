# What can a meter learn and return?

**Daniel John Murray · Bounded Observer · 23 December 2026 · R26 · Working paper**

[13-page paper](Inside-answer.pdf) · [Explore the meter](index.html) · [Endpoint theorem](Answer.lean#L46) · [General criterion](Meter.lean#L82) · [Proof guide](Checks.md)

## A meter that can answer and put things back

Start with three sites at 111. An unknown ordered pair of sites can change between 11 and 02. In the first device a third site is idle. In the second it can reverse the motion. Under the fair hidden sign of page 2, every ordinary sequence of readings of the number of middle labels agrees. The previous working paper *What one interruption reveals* showed a statistical difference after changing a label.

Here the comparison is made with an explicit charge carrier and a record bit. The only quantity exchanged between the sites and the meter is one unit of the conserved label sum. The same control sequence works for all six addresses and both hidden signs. The address must stay fixed.

| Access to the interaction | What the specified observer can achieve |
|---|---|
| Preserve the visible charge at every step | No experiment of this class can tell the two devices apart. |
| One contact with arbitrary independent preparation and a reference | Optimal equal-prior success of 78.87% at the full contact. Starting directly at 111 gives only 50%. |
| Two contacts starting directly at 111 | Determine the answer with certainty while retaining the pair address. A reversible clean return is impossible under the conditions on page 4. |
| Three full contacts | Return the visible sites to 111, restore the charge cell and leave one answer bit. Four meter states are necessary and sufficient for the specific architecture on page 6. |

A definite initial charge of the cell is unnecessary for the construction. The same phase multiplies both of its amplitudes, so a mixture or a reference entangled with that cell also returns. An initially blank output bit and controlled operations are supplied. The 2,854 operations implementing the two controls are an upper bound, separate from the unknown contacts.

## A second way to read it

[Ground.one](Ground.lean#L89) and [Answer.one](Answer.lean#L46) describe a single fixed finite Hamiltonian through its nonnegative quadratic form. At zero energy its hand has six positions of equal weight. At the exit the answer is certain in the model. There are 648 coordinates per hidden block. The [matrix calculation](reader.txt) checks all 24 combinations of address, sign and device and gives finite-temperature errors. The [control schedules](local.txt) implement the pulsed version. We have not synthesized the complete stationary Hamiltonian from two-body terms.

## The general rule for calibrated signs

When each sector has a known two-direction motion with an unknown sign held fixed during the trial, the distinguishable correlations are precisely the products of signs that fit **one common total charge** and involve **at most twice as many signs as contacts**. This statement assumes the coherent controls and charge constraints on pages 9–10. A two-level meter with charges 0 and 5 can read a sign product that a meter with levels 0 through 4 can never access in a single trial. The smaller device pays for a larger charge difference.

The [six-sector calculation](windows.txt) counts the independent moments visible at each resource limit. It tests all 4,096 combinations of sign vector and target sign product. The [interactive example](index.html) lets you choose either resource and shows what remains invisible.

## What remains open

This is a designed quantum model. The existence of the register, the exchange controls, the low-energy preparation and the allowed interactions still enter the construction. No experimental data, universal selection of the dynamics or full physical closure are claimed. The [public programme through R22](https://thantiklermcirony.github.io/bounded-observer/records.html) supplies the earlier clock and memory context. The new work is local.
