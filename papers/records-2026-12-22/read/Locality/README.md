[All studies](../../ORDER.md) · [Original source](../../collection/Locality/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# The clock, the record and the best place to predict

**Daniel John Murray · The Bounded Observer · Chapter 51 · Research in progress · 22 December 2026**  
[Interactive comparison](../../collection/Locality/index.html) · [All chapters](../00-GUIDE.md) · [Reproduce the work](Checks.md)

The basic question is easy to ask from inside the experiment. **If the system gets more ordered, does the present tell us more about the future?**

Think of 450 arrows. Each has a tendency to follow the crowd. At one extreme every arrow chooses again at random. At the other, nearly every arrow points the same way. In the first case the next picture is a surprise. In the second there is little left to predict beyond which way the crowd points. Between them, many degrees of alignment can survive from one picture to the next.

## The number in the old manuscript

The [October 2025 draft](../Collective/Sources.md) used 450 sites and strength 1.05. Its proposed switching time failed a direct calculation. Its equations also suggested a different question. Assume that all signs refresh independently given the current average, with the proposed conditional mean. Observe that process in its stationary regime. How much does seeing a complete record reduce the uncertainty of the next one?

| Alignment strength | Snapshot order | Shared information with the next snapshot |
|---|---:|---:|
| 1.043123, near the maximum | 30.83 bits | **2.42339 bits** |
| 1.05, the 2025 example | 36.21 bits | **2.41014 bits** |
| 1.1025, five per cent stronger | 82.24 bits | **1.90288 bits** |

Here order is the departure from 450 independent fair signs, measured by relative entropy. The [peak paper](Peak.md) locates the unique maximum at 450 sites and derives how it moves as the number of sites increases. The draft's setting retains about **99.45%** of the maximum for this particular measure. The comparison is retrospective. We chose the measure after seeing the manuscript. An independent test would vary the system size and the coupling, and measure the entire curve with the observation protocol fixed in advance.

## The clock can change the answer

Suppose the arrows are checked after every attempt but a clock ticks only when a comparison succeeds. We constructed a system with two distinctly different histograms. At ordinary checks the register looks like independent fair signs. At ticks the same register displays the two ordered peaks of the draft's reconstructed law.

There is a limit to this explanation. At 1.05 a clock that selects a fair register would have to tick at a rate below $1.26\times10^{-29}$ per opportunity to reproduce the target histogram within 0.01 total variation. At one tick in ten opportunities the exact target requires at least 3.23 bits of order in the ordinary distribution. A reference counter that keeps going through the failures can tell these explanations apart. This is a statement about two defined counters inside a system. It does not introduce an absolute time.

## What each result settles

1. [The predictive peak](Peak.md) gives a precise target and an independent interval calculation. At large size the optimal strength approaches one from above, with a leading shift of about 0.885 divided by the square root of the number of signs.
2. [The two clocks](Rates.md) recover the old drift and noise per successful update from local comparisons. They yield a sharp lower bound on the order that must exist between successes.
3. [One hidden spin](Kinetics.md) repairs the mean motion in a continuous process with a modified equilibrium. The manuscript's exact continuous noise fails a necessary finite-grid inequality, even with hidden memory.
4. [The thermal model](Thermal.md) builds the two-record statistics using finite local interactions. A third reading distinguishes them from a scheduled redraw under specified equilibrium assumptions.
5. [How far the signal must travel](Cones.md) bounds the error when part of the system cannot receive the fresh input. A local protocol approaches the target with a calculable number of comparisons.
6. [The moving reader](Walk.md) replaces the [previous apparatus's collective instructions](../Collective/Device.md) with local crossings and a uniform hopping rate. It has a finite interval during which the score is useful.
7. [Testing a leaky memory](Leakage.md) determines how much a change of prediction establishes when the writer can also disturb the sensor. The strongest conclusion depends on a separately defensible bound on that disturbance.

## What remains open

The same record law admits different ways of producing it and different physical waiting times. The peak measures information per recorded update. A system that must survive, obtain energy and rebuild its memory faces a different optimization problem. A full physical account would need to explain which clock, contacts, reference and error-correcting process arise together and why the surviving arrangements occupy the observed regime. The local reader demonstrates one possible instrument under supplied interactions. The results do not establish a universal force towards order or a biological preference for the historical value.
