# Can a world make its own measuring instrument?

**Daniel John Murray · Bounded Observer · R345 · 28 December 2026**

[Programme overview](Overview.md) · [Interactive measurements](index.html) · [Source and test proposal](Experiment.md) · [Proof and replay guide](Checks.md)

Put a bit on one site. Give the machine one extra occupied site to work with. Can that same bit be read in two places at once after the machine runs? The extra site is the beginning of a measuring instrument. It obeys the same microscopic rules as the thing being measured.

**The answer depends on how the sites meet.** On a line, an input retained at one end leaves no distinguishable record anywhere else under the exchange dynamics below. Connect a fourth site to form a fork and eight identical pulses suffice. Connect four sites into a square and a fixed repeating rule supplies a record and a clock. All three answers are possible before any distances, angles or spatial coordinates are assigned.

## Where the instrument sits inside the theory

The [original return law](https://github.com/thantiklermcirony/bounded-observer/blob/0fdb27c6de50bc2a17bbd9c55c30078ebb478dbc/papers/one-law-2026-12-17/THE_ONE_LAW.md) gives a finite matrix description under explicit conditions. The new [Lean example](Return.lean) puts the measured bit and the instrument inside one such matrix algebra. In the square example we can follow their joint state all the way from preparation to the two final readings. No external act of copying is inserted in that evolution. The preparation, allowed contacts and timing rule are supplied.

| What can change? | What follows in the specified model? | Where to check |
|---|---|---|
| Which sites can meet | A chosen sequence of the same exchange pulse can make a perfect local record exactly on connected graphs with a branch or an even cycle. The blank is fully separable and the output may carry the complement. With occupation-diagonal blanks the worst-case joint error on paths and odd rings is at least one half. | [Classification](Graph.md) · [Shortest fork](Fork.md) |
| What can be compared | At an endpoint the distinguishability of the rest is exactly the sum of the two bit-return errors. With the input in the middle, the two sides together can hold a perfect record while every individual occupation is silent. | [Sharp bounds and counterexamples](Line.md) |
| Who keeps time | On the square, the bit returns with a second copy on step six. By step twelve the apparatus has undone the record. Other copies of the same system can mark which moment to read under a synchronized preparation. | [Internal clock](Clock.md) · [Prepared return](Return-log.txt) |
| Whether anyone switches the contacts | Uniform, always-on positive exchange on a path or ring never writes perfectly in finite time from the specified blank. A precise family of rings can approach a complementary record arbitrarily closely. | [Static networks](Static.md) |
| What two particles do when they meet | On a different square with a negative bond, perfect recording requires $|\Delta|T\ge\sqrt2\pi$. Infinitely many settings attain equality. Single-particle tests see none of this interaction. | [Derivation](Square.md) · [Formal price](Price.lean) |
| What the instrument can know about its maker | Opposite signs of the interaction give identical histories from occupation preparations and readings, even with feedback. An independent relative phase can separate the signs. At an exact recording time one such test goes blind and another still gives about 10% versus 90% on the optimal family. | [Sign tests](Square.md) · [Numerical results](square.txt) |

These are different experimental rules. The contact sequence allowed in the first row cannot be imported into the fourth. A bit is a choice between two orthogonal states. The device does not copy an arbitrary quantum state. Reading a transient correlation is only one part of creating a durable, correctable memory.

## What can already be checked against a laboratory?

[Martinez and colleagues](https://doi.org/10.1126/sciadv.adj7195) measured motion on two four-site circuits. We recovered 846 numerical marker values from [Figures 2 and 4](https://arxiv.org/pdf/2303.02170v2#page=4). At a point selected after inspecting the plots near 44.18 ns, the printed means suggest a joint success probability of at least 92.1% for input zero and about 95.2% for input one **if** the separate measurements represent compatible readings of the proposed experiment. The [interactive plot](index.html) lets you inspect every sampled time and the other device.

The corresponding three means miss a necessary inequality for a common free-fermion transfer model by about 0.873. A candidate exact recorder also fails a different test. The fastest member of the signed family predicts at least 50% where the plot reads about 3.66%. One good-looking time point cannot identify a mechanism.

This is a retrospective analysis of corrected plot values. Trial data, common joint measurements and independent confirmation are lacking. [The proposed replay in a laboratory](Experiment.md) specifies fresh randomized inputs, a fixed time, both outputs together and a failure criterion. The original authors did not test the Bounded Observer programme.

## The next physical question

The [previous comparison](../Input-R344/README.md) needs access to actual occupation records. We have now constructed transient versions and found when they fail. The new square still receives its blank and a common preparation. Can the state of the physical environment itself supply the missing reference? An important test is to let both versions of the square settle under the same rule for energy ordering, then ask whether readings made from inside can distinguish them.

[Full scope and open problems](Overview.md) · [Checks and limitations](Checks.md)
