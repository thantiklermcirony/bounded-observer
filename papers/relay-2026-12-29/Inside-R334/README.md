# What must a record keep for a question nobody has asked yet?

**Daniel John Murray · The Bounded Observer · R334 · 28 December 2026 · Research in progress**

[Choose a question](index.html) · [Compare two recording rules](records.html) · [Main theorem](Ratio.md) · [Reproduce the work](Checks.md) · [Programme overview through R333](https://github.com/thantiklermcirony/bounded-observer/blob/0fdb27c6de50bc2a17bbd9c55c30078ebb478dbc/docs/programme-overview.md)

Imagine two laboratories receiving the same three possible outcomes. One keeps the original label. The other writes down only whether the requested label appeared. A future scientist asks whether a single yes-or-no message could have produced the entire experiment.

**For some of these experiments the laboratories can give different, provably correct answers.** A single bit can account for everything in the second notebook. The first notebook rules that explanation out. The missing information was present at the moment of observation.

## Three results that fit together

**1. Two readings predict a third.** In the [three-report test](Ratio.md) measure two probabilities, transform them to $X$ and $Y$, then predict a third probability $u$ without choosing a free coefficient.

$$
\cos^2(\pi u/2)=X^2+XY+Y^2.
$$

If this holds at every scale, consistent triangular comparisons force the entire normalized rule $\ell(a,b)^2=ab+k(a-b)^2$. No continuity, derivative or assumed limiting shape is necessary. An extra order condition gives $1/4\le k\le1/2$. One coefficient remains. A deliberately constructed rival passes **every** test using only powers of two and fails at a ratio of three halves. A new setting can tell us more than any number of repeats.

**2. Subdivision and memory meet.** In that calibrated family [one threshold](Threshold.md) decides both whether a new site can fit without changing the three old readings and whether some finite late-choice experiment can beat the best one-bit recovery score. The connection holds for a particular binary record. Keeping the [unedited outcome](Loss.md) changes the conclusion.

For effective scale at least 512, the [exact classical costs](Classical.md) below apply to the four preparations and two choices, with independent shared randomness. They count possible messages crossing the handoff, including every route by which the reader could learn the input.

| Average bit recovery | Yes-or-no record | Full record |
|---|---:|---:|
| Up to 75% | 2 symbols | 3 symbols |
| Above 75% through 87.5% | 3 | 3 |
| Above 87.5% | 4 | 4 |

The [15-command example](Witness.md) reaches 97.57% in the tangent model. A quantum system of dimension three can reach at most 90.45% on this task under the stated conditions. Four classical symbols suffice. A [reversible simulation](Room.md) exposes the central experimental problem. A hidden second route to the original input produces precisely the same ordinary results. Changing the source and changing the stored record in separate trials distinguishes these two mechanisms.

**3. Later choices change how much history has to survive.** Let $T$ be the longest run. With a single repeated command a closed unitary device needs [dimension proportional to $`T`$&#8203;](Deadline.md) for exact endpoint reports. At fixed small error it needs only logarithmic dimension. Allow [arbitrary changes of command](Switch.md) and exact cost becomes quadratic. With fixed positive error below two thirds the cost still grows at least as a positive power of $T$. The [rank lemma](Rank.md), [precision bounds](Rates.md) and [construction at several resolutions](Scales.md) explain the proof and the remaining gap. Dimension counts distinguishable orthogonal states. The number of qubits is its base-two logarithm, rounded up.

## What has been established?

The study connects calibration, geometry and memory **within one specified set of experiments**. The calculations are synthetic. Eight computational checks and 80 supporting Lean statements accompany the written proofs. [Which parts Lean covers](Checks.md) matters as much as the count.

The geometric representation, independent late choice, physical availability of the controls and integrity of the information boundary are inputs. No physical data have been collected. The world still has to supply the apparatus. An externally programmed display can pass these tests by construction. The next question is whether one independently specified law can build a reader, let a second observer change the question and predict the held-back readings without putting the angular answer into a gate.
