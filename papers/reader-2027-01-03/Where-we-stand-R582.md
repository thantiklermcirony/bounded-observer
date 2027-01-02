# Can a quiet world carry a message?

**Bounded Observer · R582 · 2 January 2027 · Local research edition**

[Try the comparison](R582-clocks.html) · [Read the transfer proof](Draft-R582/Transfer.md) · [All ten notes and calculations](Draft-R582/README.md) · [Replay](R582-replay.txt) · [Previous edition](Where-we-stand-R581.md)

Imagine three tiny switches. An observer sees the same resting pattern of probabilities in two devices. Each switch is twice as likely to be off as on. The devices have the same energy range. Neither device gives up work when you try every possible cyclic operation on one copy or even two copies of its resting state.

Then you load a message and wait. The first device leaves the receiver blank. The second can deliver an entire unknown qubit perfectly. The difference is an interaction hidden inside groups of configurations with equal probability. With three copies of the second device there is a specific operation that extracts work. The first device remains passive for any number.

**That gives an observer a way to learn about one experiment by doing another.** A sufficiently fast message can rule out passivity at a specified number of copies, even without attempting to extract the work.

## The price of a message

Take $n$ equally biased qubits with the stated kind of independent preparation. Let $m$ count the copies on which no cyclic unitary can lower mean energy. With one fixed Hamiltonian of spectral width $B$, a blank receiver and every possible spectator string, the sharp lower bound for perfect transfer in time $T$ is

$$
 BT/\hbar\ge\pi(nm-1).
$$

The proof starts without a notion of distance. It does assume finite quantum mechanics, a specific product state, access to all unitaries in the work criterion, and undriven time evolution during transmission.

For three cells with $BT/\hbar=5\pi$, two passive copies allow perfect transfer. Three passive copies cap the worst spectator setting at 69.1342% for sending an excitation. In a fixed, calibrated, independent-trial experiment, 13 successes out of 13 in each of two settings would have probability at most 0.008242 under the three-copy hypothesis and the stated conditions. This is a proposed test. The [24 local simulated circuits](Draft-R582/message.txt) check implementations of the endpoint gates. A gate matrix alone cannot determine the actual energy span.

## What changes when a route is required?

Require the correct bit at the far end for every initial string, including an occupied receiver. A direct interaction can still meet the same bound for this bit test. In a specific chain model hopping reaches only a neighbor. In this model, demanding the correct final occupation at the far end forces the entire chain to reverse its occupations. Every intervening site has to play its part.

| Ten cells, two passive copies | Least $BT/(\pi\hbar)$ |
|---|---:|
| Direct interaction allowed | 19 |
| Neighbor hopping, arbitrary diagonal energies | 461 |
| Neighbor hopping with site fields alone | 495 |

The middle case can still use energies depending on the whole chain. The last case has a more restrictive interaction law. The comparison fixes total energy span, so these numbers are neither spatial speeds nor universal constants. [The chain paper](Draft-R582/Route.md) gives the optimizing designs and the restrictions.

## The point for the programme

[Reproducible short comparisons](Draft-R582/Duration.md) can supply an elapsed-time coordinate in a finite model. [Mixed readings across laboratories](Draft-R582/Common.md) can decide if one fixed generator accounts for their clocks. [Two copies of the preparation](Draft-R582/Weights.md) can test whether its weights generate that motion. [A balanced message](Draft-R582/Signal.md) can rule out the weight-based clock at every possible time scale. With the product preparation the interacting device guesses the label with probability 5/6 where that clock predicts 1/2. A different, correlated preparation can support communication under its own weight-based evolution.

These are distinctions one can test. The observer needs evidence for the interaction law, the allowed preparations and the route. The same record of equilibrium admits incompatible answers about how messages move. This is a concrete obstacle to choosing universal dynamics from equilibrium alone.

The next physical question is whether a route can be inferred from controlled exchanges when distant interventions are restricted. Compare devices matched on passive-copy depth, measured energy span and simple endpoint outcomes. Look for observations on intermediate cells that force different accessible interactions. A fit to the endpoint alone is insufficient.

The calculations and selected Lean statements are reproducible locally. The complete arguments still require outside scrutiny. Nothing here selects the particle spectrum, derives gravity or cosmology from the record law, or establishes a mechanism of subjective experience.
