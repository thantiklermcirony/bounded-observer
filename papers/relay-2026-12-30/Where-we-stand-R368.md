# Who checks the observer's instruments?

**Daniel John Murray · Bounded Observer · Programme overview through R368 · 29 December 2026**

[Research paper](Draft-R368/Detector.pdf) · [Evidence and reproduction guide](Draft-R368/README.md) · [Check record](R368-replay.txt) · [Full cross-disciplinary overview](Where-we-stand-R366.md) · [Public edition through R362](https://github.com/thantiklermcirony/bounded-observer/blob/15f96dfe326a6c7d63c5ea7a9b3cbd4dfca117fe/docs/programme-overview.md)

## What changed

To understand our position in a world we can only study from inside, we have to account for our instruments. A ruler can be mislabelled. A measurement can disturb whatever it touches. If nobody outside the system can calibrate the instrument, how can we learn what came from the world and what came from the act of measuring?

The [R367 model](Where-we-stand-R367.md) needed either phase comparisons or a specially behaved ideal detector. The new argument allows a biased, imperfect detector whose disturbance is unknown. In the specified class of quantum networks, the observer can learn how the instrument works by studying what happens between its readings.

1. **Measure twice at many settings.** Vary the switches and waiting sequences. Compare the pairs of readings with the pair obtained when nothing happens in between. The unknown strength of the instrument cancels. For generic networks in the model these correlations determine the number of active qubits, the links, their strengths and the relative duration of the waits, up to stated conventions.
2. **Insert an extra reading.** A sufficiently rich interaction with another qubit lets the observer disentangle what the instrument detects from the state it leaves behind. Both outcome maps become identifiable.
3. **Let the same source continue.** With suitable random choices and no hidden conserved sector on the active register, a single ongoing experiment supplies the required probabilities in the long run. This removes the need to deliver a fresh source for every trial. The detector still needs to work consistently and its results must go somewhere.

Two readings means two readings per setting. The theorem requires exact probabilities for many settings. The four reconstructions use simulated probabilities. A separate [finite run](Draft-R368/Run.md) distinguishes two specified models from one synthetic sequence of 200,000 blocks. It does not recover the whole network from noisy data.

## What if the instrument has a past?

The [memory analysis](Draft-R368/Memory.md) goes a step further for the network correlations. A detector may carry an arbitrarily large finite memory unknown to the observer, even entangled with the source. If that memory is isolated and idle between reads, there is a test for a whole family of rival dynamics that does not require a bound on its size. On the same simulated record the discrepancy was 0.32303 against a 1% test radius below 0.02427 for the specified null. This calculation uses the example that motivated the proposal. It still needs an independent experiment.

Let that memory rotate during the wait and an idle source can appear to oscillate. The open question is whether the observer can locate which part is moving when both sides of the detector boundary have their own dynamics.

## The limit matters as much as the success

Two connected networks, one with two qubits and one with three, can agree on **every** record made with a particular instrument. Adding the ability to read a different axis yields predicted correlations of about **0.231 and 0.043** at the same time. Both descriptions were compatible with all previous readings. The new question distinguishes them. See the [explicit models](Draft-R368/rival.py) and page 11 of the paper.

There is a second limit even for generic systems. If an added interaction has strength at most η in operator norm, a total waiting time T changes any event probability by at most ηT in first-wait units. No finite exposure rules out every arbitrarily weak extra link. A practical result therefore needs to say what strength it can see.

## How far this takes the whole programme

| Dependency | Where it stands |
|---|---|
| Finite quantum description | The earlier One Law supplies a finite matrix representation under its stated axioms. This work begins in that model. |
| Which parts exist and how they evolve | Conditional identification under one physical root, pairwise qubits, two trusted switches and stationary dynamics. Exact observational equivalences remain outside the generic regime. |
| The observer and its records | A local instrument can be calibrated from within this model. A reset of the source is avoidable under the single-stream assumptions. [One kind of reversible counter](Draft-R368/Resources.md) has an exact memory cost. |
| A common spacetime and gravity | A graph is not a spacetime. The continuum limit, a common physical geometry and the dynamical balance that selects its response remain to be derived. |
| Matter, constants and the history of the universe | Identifying a Hamiltonian from data leaves open which one nature realises and why. |
| Life and experience | These calculations describe a measurement interface. They do not establish how living observers arise or why observations feel like anything. |
| Empirical standing | No physical measurement is supplied here. The formal files cover 22 supporting statements. The main arguments remain written research drafts. |

## The most useful next test

Put the detector and the source inside one finite evolving system. Allow its private memory to evolve between reads, record the resources needed to make choices, and ask exactly when an apparent extra site belongs to the observer rather than the observed network. A successful result has to specify an intervention that separates the two assignments or prove they are indistinguishable. Otherwise one can move the boundary by relabelling invisible parts.

This is a step toward a theory that accounts for the observer using the same dynamics as the rest of the world. It does not yet select those dynamics from first principles.
