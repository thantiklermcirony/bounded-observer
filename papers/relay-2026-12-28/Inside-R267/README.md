# A clock made of positions

**Daniel John Murray · The Bounded Observer · R267 · 27 December 2026 UTC · Local research edition**

[Interactive experiment](index.html) · [Two-tick reconstruction](Counts.md) · [Position-clock theorem](Parity.md) · [Verification](Checks.md)

Suppose the only facts available about a signal are where it started, where it ended and how many ticks passed. The signal has no extra clock register. Can its positions tell us how much time a moving clock would have accumulated?

In the two-direction quantum walk studied here, the answer is **yes for a particular statistical reading**. Normally a signal that moves one site per tick alternates between even and odd sites. A pause can disrupt the pattern. Quantum interference changes how often the pattern survives. Measure just that one bit at the end of many flights.

## The shortest route through the result

1. **Measure three numbers.** Start each signal at a single site with its two directions equally mixed. Measure the chance $p$ of staying on the first tick. In a separate trial let it travel for two uninterrupted ticks. Measure the chances $f,o$ of ending two sites and one site away.
2. **Calibrate the clock.** Set $c^2=f/(1-p)^2$ and $d^2=o/[4(1-p)]-pc^2/2$. The second number gives the squared magnitude of the normalized one-step return amplitude. The probability of a stay alone misses this information.
3. **Watch two signals meet.** Start them $2L$ sites apart. Record the first time they occupy the same site or neighbouring sites. For each signal compare the parity of its displacement with the parity of the tick.
4. **Test the relation.** Write $\tau=t/L$ and let $h$ be the limit of $2L|d|/\sqrt{1-c^2}$. At a selected limiting velocity $v$, the probability of keeping the alternating pattern is

$$
\frac{1+\cos(h\tau\sqrt{1-v^2})}{2}.
$$

The strength is calibrated before using the meeting data. The two signals can have different updates. No common pulse generator is required for this measurement. [The proof](Parity.md) specifies the scaling, detector and velocity selection. The model already supplies a tick. The parity bit cannot tell us the sign of the phase or count whole turns. Other kinds of clock can disagree.

## Three surprises worth testing

* **Every individual position experiment can agree while the first joint experiment disagrees.** In the example the chance of a particular second-tick meeting changes from 1.98% to 2.52%. [Three probabilities per carrier and a connected set of comparisons](Counts.md) then suffice for all finite histories in the stated measurement class.
* **A detector can hide the difference.** If a pair counts only when both signals occupy the same site, the signs always agree. The neighbouring channel is where the disagreements went. [The simulation](parity.txt) keeps paths that cross and can return.
* **A long observation can save many repetitions.** Under two known alternatives a short test requires order $L^3$ launches. Using a reference improves this to order $L^2$. An uninterrupted flight of $L$ ticks has bounded trial cost for fixed decision error. [The proof and sample budgets](Precision.md) count launches and state the different resources.

## What if a physical clock has to move between carriers?

That stronger question is still important. The present position rule gives another way to read a time scale. It does not force every material system to realize the same operation.

| Question | Result |
|---|---|
| Why a line and two directions? | [The return law and a sparse support test](Basis.md) give one finite route. Homogeneity and conservation of norm are additional premises. |
| Can we test a common pulse even for distinct conserved species? | [Exchange](Exchange.md) uses a coherent order comparison with one of each species. The apparatus must address the two lanes separately. |
| Can a conservation law force the pulse? | [Charge](Charge.md) gives a sufficient symmetry and a counterexample with a hidden actuator. |
| Can near agreement hide a large discrepancy? | [Noise](Noise.md) gives rigorous bounds and a common generator passing all shared-speed tests within $10^{-5}$ while departing by 0.293 at one endpoint. |
| When should an observer stop a flight? | [Cost](Cost.md) gives a second trial theorem and an example where the most informative readout precedes the deadline. |

The [earlier arguments](Three.md) and the [first-contact spectral law](Meet.md) are included for checking the dependencies. [Record.lean](Record.lean) checks 28 selected statements, including a direct call to the one-law reconstruction. The spectral, statistical and physical arguments include work outside Lean. These are model results with numerical replays. They contain no experimental confirmation of the framework as a theory of nature.
