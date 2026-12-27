[Reading edition](../README.md) · [R300 overview](../R300.md) · [Original source](../../../papers/relay-2026-12-28/Inside-R300/README.md) · [Experiment](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R300/index.html)

# R300 · When movement is the answer

Daniel John Murray · Bounded Observer · 27 December 2026 UTC · Research in progress

[Interactive comparison](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R300/index.html) · [Information theorem](Aim.md) · [Motion theorem](Motion.md) · [Lean](../../../papers/relay-2026-12-28/Inside-R300/Record.lean) · [Replay](Checks.md)

**Can the same mechanism that remembers the past determine how a signal moves?** In a specific finite quantum device it can. The most important condition is that the movement itself must answer an unpredictable question. We can test that condition separately.

## The experiment in one minute

Send three random bits through a device with four internal states. It must also be able to remove interference from three qubits exactly like a fresh device on each call. After all three bits have passed, pick a position at random. Ask the device which bit was there. It can use only its remaining internal state.

| How the record is made and read | Best mean accuracy |
|---|---:|
| [One common reading basis, one letter at a time](Classical.md) | 66.6667% |
| [One advance list, even with the whole word supplied together](Classical.md) | 75.0000% |
| [One fixed quantum gate, one letter at a time, measurement chosen late](Fixed.md) | 78.8675% |

The best quantum device has only a one-in-four chance of recovering the entire string. Its advantage is in answering a question it did not know in advance. A [proposed trial](Trial.md) accounts for failed returns and allows a finite statistical test of the advance-list explanation. No hardware measurements are reported.

## The link to physics

1. [A record](Aim.md). The best accuracy forces three mutually anticommuting readouts. The last letter must exchange two equally sized sectors. These facts follow from the finite tests.
2. [A route](Motion.md). Let the sign of a step in a selected direction supply the answer. A single homogeneous router on a periodic array then has the readouts as its leading velocity matrices. A simulation on 125 sites attains the optimum for every word and question.
3. [A spectrum](Motion.md). Take the calibrated continuum model with a generator linear in momentum plus a constant matrix. Complete frequency measurements at the origin and three independent displacements can certify one shifted Dirac dispersion within that family. Two rivals can agree over an entire plane. The [fourth reading](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R300/index.html) gives either a common absolute energy of $\sqrt2$ or two values, $0$ and $2$, for the specified example.
4. [The four signs](Motion.md). In this family the unbounded support condition of R225 is equivalent to anticommutation of the on-site term with every velocity, at fixed frequency and momentum origins. The finite experiment uses a distinct criterion. The limiting argument states which scales are controlled.

## Where this leaves the programme

The starting point here is finite quantum theory, with a specified memory, input supply and performance criterion. The construction does not derive the input supply, a universal desire to optimize, three spatial dimensions, the counter network or its relation to other matter. The first theorem also works with five or seven questions. A reader can attain the best score while sitting still if we let it answer by a direct measurement.

The decisive next question is whether reliable exchange between observers using the same finite resources can require this routing behavior or exclude the split alternative. The example gives both alternatives exactly the same score. Any claim that the score alone selects the law of motion already has a counterexample.

The [19 Lean statements](Checks.md) verify selected implications. The analytical work is open to independent review. Neither general relativity, the particle spectrum nor the emergence of experience is settled here.
