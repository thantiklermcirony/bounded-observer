# R189 · The energy cost of copying a clock

**Daniel John Murray · The Bounded Observer · Main physics · 26 December 2026 · Ongoing research**

[Interactive comparison](index.html) · [Core equations](Budget.md) · [Readout](Readout.md) · [Reproduce](Checks.md) · [Lean](LoadClock.lean) · [Public R182–R187](https://github.com/thantiklermcirony/bounded-observer/blob/main/papers/relay-2026-12-25/R182-R187.md)

Imagine a clock that could reproduce every signal you thought came from gravity. Give it an extra internal part and decide which parts feel the measured energy. In a specific quantum model, it can copy the entire wave at one energy, even when the apparatus contains a program, probes and a memory. A beautiful signal alone cannot settle its origin.

**Now require every part of the clock to carry the same matter load, and count how much energy the clock has before the detector arrives.** There is a price for a perfect copy. We can calculate that price, put the test settings in one quantum bit, and give the observer a way to read that bit inside the model.

## The main result in three steps

1. **Find the best imitation.** In a two-label ring example, the target matter record is certain. At 3.75 units of internal energy the best positive clock gives 80%. At 5 units it can give the exact same record. [The budget law](Curve.md) gives the sharp optimum everywhere between those values.
2. **Put the alternatives in one device.** A bit selects between two energy loads. In the target state the alternatives recombine perfectly. At the base budget the probability of a plus reading is at most 90% for every stationary state of the comparison, even with unknown internal channels. [The selector proof](Selector.md) uses two rows of a stationary equation.
3. **Read the result without an externally timed gate.** A moving probe reflects from a fixed coupling and writes into a memory. The calculation includes the energy exchanged at contact. In the density-coordinate version the specified input flips the memory with probability above **95.5%**. Every positive clock in the comparison with the specified incident window gives below **87.5%**. [The readout proof](Readout.md) sums every outgoing channel.

The probabilities are **model predictions**, with different observables at each step. The numbers use the stated units, operator normalization, input and energy window. The detector has a separate and much larger energy supply. Knowing only the total energy of the combined device is insufficient. A floor, a common loading law and a calibrated incident channel are essential. We have no experimental evidence for this separation.

## Which question does each paper answer?

| Read in this order | Result and limit |
|---|---|
| [1 · Static](Static.md) | Changing a single energy by a function can leave every accessible history unchanged. A two-cell comparison escapes by changing the composition rule. Includes a sharp cost for a supplied drive. |
| [2 · Positive](Positive.md) | A finite graph admits an exact energy shift. A positive auxiliary channel can imitate the whole two-way wave at one energy if it escapes the load. |
| [3 · Budget](Budget.md) and [Curve](Curve.md) | Two matter labels suffice to force a price for imitation with universal loading. An explicit clock attains it. |
| [4 · Selector](Selector.md) | An internal setting bit turns the cost into an interference ceiling for arbitrary hidden clock states. |
| [5 · Density](Density.md) | A pressure inequality rules out an exact normalizable zero mode for two scale-preserving boundaries. A long finite packet still works in a spectral window. |
| [6 · Readout](Readout.md) | A stationary detector discriminates the specified incoming channels. Its preparation and contact law are inputs. |
| [7 · Scan](Scan.md) | An alternative test uses a single bare label, 64 settings and all spectral weight. It assumes access to a calibrated spectral filter. |
| [8 · Three](Three.md) | A sharp loss bound using three energy settings if the clock has a globally positive quadratic symbol. This route uses bandwidth information. |
| [9 · Constraint](Constraint.md) | A reflecting scale with zero net current can still leave a relational record. An unrestricted inner wall can fake it. A reference bit limits a selector-independent wall. |
| [10 · Local](Local.md) | A separate linearized quantum field model gives a strong spatial signal and an exact angular zero with unchanged individual vacuum noise. The complete detector stress has yet to be included. |

### How this changes the larger programme

R188 asked what two independent probes would show if every controller also contributed to a homogeneous energy constraint. Its discrimination between a spectral law and a mean trajectory used a marked endpoint. R189 asks when a distinction reaches an internal record and what other dynamics could copy it. The common-rate alternative in Constraint, the positive clock in Budget and the local field in Local are **three different comparisons**. Their scores cannot be pooled as evidence for a single physical law.

The central open question is now very specific. Can a system governed by the proposed common dynamics prepare the incident joint state and certify its internal energy allowance using resources subject to those same dynamics? An unknown scalar shift, an uncalibrated head or a hidden selector-dependent term can change the answer. The energy test is meaningful only if those possibilities are constrained independently. The next experiment must include that calibration in the record.

This edition supplies no derivation of a universal Hamiltonian from bounded observation, no selection of particles or constants, and no empirical confirmation of a theory of everything. It identifies a mathematical distinction that an internal observer could try to measure under explicit hypotheses.

[Checks and limitations](Checks.md) · [File inventory](SHA256SUMS.txt) · [Replayer](verify.py)
