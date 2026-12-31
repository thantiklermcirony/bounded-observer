# What if nobody knows when to look?

**Daniel John Murray · 31 December 2026 · R478 · Local research edition**

[Try the clock test](Draft-R478/Together.html) · [Read the paper](Draft-R478/Main.md) · [Browse the checks](Draft-R478/README.md) · [Review all 27 studies](R452-R478.md)

Imagine two places in a tiny world. The first is marked positive. Is the second marked the same way? In [the previous experiment](Where-we-stand-R477.md) one device could answer very accurately at a carefully chosen moment. Take away the timestamp and, over a sufficiently long uniform range of times, even the best reading of both displays loses the answer.

**What can several devices see together?** The surprise is how little information about time can be enough.

## One equality changes the answer

Let one device run for a hidden count T, another for an independent count U and a third for T + U. In the long run no pair of displays can tell the two possible worlds apart. The three together can. If instead the devices run for T, 2T, 4T and 8T, all four together lose the answer, even though the same clock drives all of them.

The [exact rule](Draft-R478/Clock.md) is to make a list of the total times of all groups, using each device at most once in any group. If two different groups have the same total for **every** value of the hidden counts, some choice of preparation and readout can retain a difference. If all totals are distinct, no display measurement can recover the difference in the limit. The model assumes zero extra delays, a specified finite quantum step and independent counts drawn from increasingly long uniform windows.

A difference can be tiny. For the three times above one simple test at equal odds succeeds about **50.0022%** of the time.

## What reliable reading costs

There is a stronger answer when the groups can start a tick apart. Give each of 384 labelled groups eight independent devices. Each sees the same fixed mark. Each is read once. A [fixed calculation on the signs](Draft-R478/Read.md) gets the answer with probability above **99.9% for either mark, for every common starting tick**. The reader never needs to learn that tick.

The calculation assumes a calibrated local rule and allows the spin to be entangled with one display inside each device. One tick of uncertainty per device raises the sufficient count from 3,072 to 7,680. Two ticks raise it to 36,864. The present bound runs out at three. These counts are sufficient. Smaller arrangements may work.

## Turn the question around

Now supply a known mark. Can we discover which clocks the devices share? Given controlled relative delays and repeated preparations, [the answer](Draft-R478/Inverse.md) is precise. In the long-run data we can test every proposed integer equality between the clocks. Multiplying all rates by the same positive whole number leaves those equalities unchanged. An absolute unit of time is missing even from perfect data.

A relationship can be observable while each of its ingredients remains hidden. A further question is how a finite world could supply the required timing, preparation and stable mark from its own interactions. The study assumes those resources. It does not derive the quantum step, establish a spacetime geometry or test a physical device.

The [replay](R478-replay.txt) covers eight calculation transcripts and 38 selected Lean statements. The general arguments are written proofs for review.
