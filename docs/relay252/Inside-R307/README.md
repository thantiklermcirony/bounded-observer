[Reading edition](../README.md) · [R307 overview](../R307.md) · [Original source](../../../papers/relay-2026-12-28/Inside-R307/README.md) · [Experiment](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R307/index.html)

# Seven of eleven

**Daniel John Murray · Bounded Observer · R307 · 27 December 2026 UTC · Local research edition**

[Try the three tests](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R307/index.html) · [Reproduce the work](Checks.md) · [Lean](../../../papers/relay-2026-12-28/Inside-R307/Record.lean) · [Dependency report](../../../papers/relay-2026-12-28/Inside-R307/Record-log.txt)

How much of the past must an observer keep to supply the quantum partner of a new piece? With one fixed new qubit and eleven others in a typical pure state, **seven** is enough for a 90% Bell score and **six** is too few. A separate test of a physical model shows precisely where that answer stops applying.

## Results in reading order

| Question | What is established |
|---|---|
| [Which inputs can work in principle?](Spectrum.md) | At a fixed spectrum of the unobserved remainder, the sharp best score follows from filling the largest eigenvalues first. Rank alone can mislead. |
| [Do the original examples really cross at seven?](Witness.md) | All **6,336** boundary placements on eight fixed states pass the integer checks. Any six score at most 82.6190% and any seven can achieve at least 92.6964%. [All placements](../../../papers/relay-2026-12-28/Inside-R307/witness-full.txt) |
| [How general is the crossing?](Typical.md) | For a pure complex Haar state the 90% input threshold is half the total qubit count rounded down plus one, with probability tending to one. This covers choosing a subset after seeing the state. |
| [Can we say anything at twelve?](Finite.md) | The chance that every subset lies on the specified side of the threshold exceeds **96.3%**. This bound comes from the distribution, independently of the eight examples. |
| [Does the same test survive a deterministic source?](Light.md) | No input of the specified four-particle source can reach 90% Bell probability at packet 13 or 17. For the four named starts, recovery of the actual biased purification rises from 92.93% to 95.76% on average, while Bell recovery falls. [Intervals](../../../papers/relay-2026-12-28/Inside-R307/light.txt) |
| [Can two independent readers hold the partner?](Partners.md) | With one output at 95% the second tops out at 46.375% for a qubit. Two representations both at 95% require a large commutator. Finite exchange tests bound recovery. |
| [Can a later reading preserve the earlier answer?](Bridge.md) | In the ideal interior-pair prescription, a unique most probable early Bell label rules out every informative later tag of the stated kind. A restricted parity test works on another preparation. The exact criterion depends on which systems reach the helper. |

## Why it matters for the programme

The reading rule, the choice of systems, the state preparation and the dynamics do different work. The reader may retain more correlation while becoming worse at reproducing equal Bell weights. The new packet can carry unequal weights that are recoverable only with a coherent record at the chosen accuracy. That is a concrete way to test a proposed observer model before interpreting its geometry.

The random calculation counts unprocessed input qubits. A large laboratory can compress its answer into one qubit before handing it on. The count alone gives no lower bound on the mass of a traveler. The deterministic source uses its own chosen Hamiltonian and port order. The interior calculation tests one continuation of an earlier measurement. None derives gravitational dynamics or establishes what a falling human would experience.

This work extends the parallel reader study and the R306 charge calculations. It uses standard finite quantum mechanics and named mathematical results in the linked proofs. The threshold is a paper argument with reproducible arithmetic. [Thirty selected Lean statements](../../../papers/relay-2026-12-28/Inside-R307/Record.lean) formalize supporting steps. Independent review and a physical test remain open.
