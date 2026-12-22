# Where does a blank record come from?

**The Bounded Observer · Daniel John Murray · 23 December 2026 · R27 · Working paper**

[18-page paper](Inside-supply.pdf) · [Try the five comparisons](index.html) · [Lean statements and checks](Checks.md) · [Public starting point](https://thantiklermcirony.github.io/bounded-observer/records.html)

Imagine the observer has to build the starting conditions for a measurement out of what is already inside its world. Can it write an answer if every bit of its memory starts scrambled?

In this model, yes, provided it has access to the right kind of order. Each starting position of the clock and each clean working bit is accounted for within a collection of three-level sites. The physical interaction stays fixed. The order of the source and the design of the interaction both matter.

## The smallest example

Pages 16–17 solve a related measurement exactly with two three-level sites and one scrambled tag. A sign is encoded in how the sites are correlated, or in the sign of a calibrated pair exchange. A fixed interaction between pairs gives a correct result with probability **(1 + c sin⁴ t) / 2**, where c measures the strength of the correlation. At t = π/2 this is 100% for c = 1 and 90% for c = 0.8. At that instant the information about a fair sign in the tag is exactly the earlier negentropy function J(c) in nats. This receiver needs a timed read. [Full matrix results](swap.txt)

## A different task with a clock inside the source

Two sources have the same state on every group of up to three sites. All 192 sites also have identical joint probabilities when read individually in the charge basis. The difference is in how the coherence varies between runs. A comparison between two pairs in the same run reveals it.

| 192 source sites, 16 answers | Mathematical probability of all answers correct together |
|---|---|
| Common phase, strength always 0.8 | At least 99.944% with the design on pp. 4–6, throughout a finite interval |
| Common phase, strength 0.9 on 64/81 of runs and zero otherwise | Below 79.013% for every allowed design |
| Fresh independent phase at each site | Exactly 1 in 65,536 |

The numbers are bounds obtained from the specified quantum states. [Source spectra](supply.txt) and [measurement checks](checks.txt) give the calculations. The proposed four-site measurement is a way to challenge the assumed family in a future experiment.

## Three questions with different answers

1. **How many answers can order buy?** For repeated copies of a fixed, full-rank, three-level state, the sharp asymptotic rate is the entropy deficit from the geometric state at equal mean charge, in bits per source site. A single design at each size can serve all such states. The earlier negentropy potential becomes a record rate of 2J(c)/(3 ln 2) in the common-phase example. See pp. 7–9. The rate counts source sites only. The device sites and output registers are additional resources.
2. **Can small samples certify the absence of order?** No. A 192-site source exists that is exactly uniform on any 32 sites. A matched design can use it to get all 64 answers right with probability above 99.9998%. Randomly translating each site's label hides that structure from any single fixed design on average. The mean success then equals guessing the whole word. Pages 12–13 distinguish this existence proof from the explicit four-letter block source. [Exact certificates](hidden.txt)
3. **How soon can one bit respond to a hidden correlation?** In a separate experiment with charge-preserving one-site and pair terms, the first possible response of a neutral mixed bit is of order max(4, h+2) in time when all source tests through h sites agree. Pages 14–15 give chains attaining the bound. A leading term in a time expansion can be very small. It does not guarantee a reliable stored answer. [Chain check](arrival.txt)

## What this adds to the previous work

The companion study *What can a meter learn and return?* supplied a blank and a prepared word, or a selected low-energy state. This construction trades those preparations for a specified source and an engineered interaction. The measurement task still uses the previous hidden devices. It does not follow from boundedness alone.

The capacity proof allows many-site couplings. The pair models establish a first signal and a perfect timed transfer for a different question. Whether restricted local interactions can store reliable answers at the same rate remains open, as does a derivation of those interactions themselves. No physical confirmation, biological application or completed theory of nature is claimed.
