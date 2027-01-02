# The fifth reading, and the cost of seeing it

**Bounded Observer · R585 · 2 January 2027 · Local research draft**

[Try the experiments](R585-five.html) · [All notes and proofs](Draft-R585/README.md) · [Replay](R585-replay.txt) · [R584](Where-we-stand-R584.md)

Imagine five switches inside a sealed box. You have access to just the first. There are two ways the box could have been prepared. Their mean energies agree exactly. One preparation is thermal. The other could release about 2.64 units of energy if you could control the whole box.

**With four brief visits to the switch, even a laboratory with unlimited memory cannot tell which preparation it received. With five visits one sensor qubit is enough to do as well as a measurement on the entire box.** This is an exact result for a particular model. The fifth visit has to reach something the other four missed.

## What changes at the fifth visit?

The hidden difference concerns whether the total number of excitations is odd or even. In this model the motion of the chain brings a different combination of its internal modes to the end at different times. If the measurements miss even one independent mode, averaging over that unseen mode cancels the entire difference.

At one tick between visits the five observations sample five independent directions. Count the records containing an odd number of ones. The probability rises from just under 50% to just under 87.5%. At five ticks the switch keeps returning to the same direction, so both probabilities become about 49.12%. You can wait longer and learn less.

The [five-visit proof](Draft-R585/Five.md) allows memory and classical feedback in the shorter experiments. The [one-sensor proof](Draft-R585/Contact.md) uses fixed visit times, a limit on each pulse and a final sensor readout. It gives the best possible distinction under those conditions. Half the full pulse action at each visit cuts the best gap from 37.5 to 6.63 percentage points. The [numerical checks](Draft-R585/contact.txt) compare this with calculations that keep the whole chain and memory.

A continuously coupled observer can learn something arbitrarily early in this example. At fixed contact strength the leading distinction grows as the **25th power of short elapsed time**. At a fixed duration of five ticks the weak-contact limit instead scales as the fifth power of strength. The common quantity is a determinant measuring how fully the contact samples the independent directions. This links two experiments on the same preparation. These powers are model predictions, with no claim of a universal exponent.

## What a physical test would need

Decide between the two specified preparations using independent fresh specimens. With ideal unit spacing choose the preparation with stored work at 22 or more odd records in 30 trials. The two error probabilities are each below 1%. There is a separate rule for 90 trials if timestamps are within 0.05 tick of schedule up to a common shift and all other errors together move the whole trial probability by at most one percentage point. A per-bit calibration alone cannot establish that condition.

[Local Aer](Draft-R585/joined.txt) reproduced all 32 record probabilities for each preparation at both spacings. This is a simulation of the occupation protocol. There was no external hardware use. An independent physical test still needs preparation checks, time and pulse calibration, an error budget for the whole experiment and the repeated-mode control. Observing the effect would test this device model. Ordinary quantum mechanics also predicts it.

## When can the observer infer the underlying law?

The [positive result](Draft-R585/Balance.md) starts from identifiable quantum subsystems and a common evolution. Assume a full-rank state whose negative logarithm is a sum of terms involving at most a specified number of sites, at least two. Assume each site moves and every laboratory up to that size can extract no mean work by the specified cycles across any number of independent copies. For a nonuniform state, these assumptions determine all interaction terms up to a common scale and an irrelevant energy offset. No spatial geometry was specified. [Measure](Draft-R585/Measure.md) gives a test using two orders of measurement and an error bound under additional assumptions.

The preparation assumption is decisive. With [six different switches](Draft-R585/Switches.md) every single-switch laboratory can agree on temperature, yet joining two switches can release 0.52 units of energy in one case and cost about 0.293 in the other. In [larger systems](Draft-R585/Horizon.md), even experiments with continuous contact and arbitrary laboratory memory can miss extensive available work for a long time. [A constructed chain](Draft-R585/Chain.md) shows how access can be restored with enough time and ideal control.

An observer also has to pay for records, fresh systems and timing. The [resource studies](Draft-R585/README.md) give separate bounds for each. Their assumptions differ. A single physical observer achieving all the bounds together has yet to be constructed.

## Where the programme stands

Fifteen calculations and 28 supporting Lean declarations are included. The main operator and asymptotic arguments are written proofs for independent review. The package establishes no unique underlying dynamics from boundedness alone. It leaves the origin of the subsystem structure and the preparation unresolved. It does not select the particles, gravity, cosmology or subjective experience of our universe.

The next experimental question is particularly sharp. Can independent calibration establish the five-reading error budget without assuming the very hidden correlations the procedure is meant to detect?
