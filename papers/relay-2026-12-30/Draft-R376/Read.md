# What changes when the observer looks?

**R376 · A proposed intervention · [Exact computation](read.py) · [Report](read.txt)**

There is a simple reason to avoid using passive pair agreements as a model-independent certificate of quantum motion. A four-state machine can reproduce every one. A change in when the observer looks distinguishes two concrete mechanisms and simultaneously shows where the distinction stops.

## A classical rival for all the pairs

Place a hidden pointer at a uniformly random position on a cycle of four slots. The signs on the slots in order are $+,+,-,-$. At each counted event advance one slot with probability one half and stay put otherwise. Use fresh independent choices. A passive reading reveals the sign without moving the pointer.

Shifting the sign sequence by $j$ slots gives normalized overlap $\cos(\pi j/2)$ with itself. After $n$ events the number of advances has binomial law, giving correlation
$$
 \sum_{j=0}^{n} 2^{-n}\binom nj\cos(\pi j/2)
 =\mathrm{Re}\left[\left(\frac{1+i}{2}\right)^n\right].
$$
This agrees for all $n$ with the [saturated sign theorem](Sharing.md). Both signs are fair at the start. The full set of passive two-time probabilities agrees. [The code](read.py) also enumerates these correlations through 40 steps.

This is a discrete event model. If each step is implemented as an actual jump that sometimes changes the sign, the jump does not commute with the detector. That puts it outside an explicit premise of the theorem. Ignoring that distinction would turn an accurate conditional result into an unsupported inference about nature.

## A different question with the same apparatus

Read at a counted event. Toss a fair independent coin **after** the first read. Make a final read three more events later in both cases.

* On heads, read at both intervening events too. Keep the records but use only the first and final signs in the score.
* On tails, do nothing at the intervening events.

The ideal rotating sign matches with probability $3/8$ on tails. On heads the successive conditional mean sign products are $1/2$ independent of the earlier history, so the net product has expectation $(1/2)^3$. The chance of agreement is $9/16$. The difference is **18.75 percentage points**. After the first read these predictions hold even for an unknown spectator state, under the exact theorem. The timing orders are fixed by event count.

Award one point for agreement on heads or disagreement on tails. For any passive model in which the choice leaves the joint process of signs and event occurrences unchanged, even conditional on prior history, the conditional chance of a point is $1/2$. This cancellation does not require a stationary sign path. For the ideal quantum mechanism it is $19/32$.

**Predeclared decision rule for a future trial.** Use 768 consecutive trials, without overlapping intervals, and favour the predicted intervention response at 420 or more points. Each trial can start with the previous final read. With the conditional probabilities stated above, the error is at most 0.519% under the passive model and 0.380% under the ideal rotation. The [integer checks](read.txt) include a second design allowing a conditional point chance up to 51% under the passive comparison or at least 58% under the alternative. That design uses 1,536 trials and threshold 840. Error in either direction is below 0.405%. For a conditional upper or lower bound at every history, couple successive successes to fresh uniforms and dominate by the corresponding binomial tail. Marginal probabilities alone are insufficient.

The primary design can use a finite controller. The trial counter and point total each need ten bits, together with the starting sign, coin and a two-bit event counter. This describes logical storage. It does not supply the randomness, memory reset, energy, detector calibration or protection against a choice changing the clock. All trials and invalid records must be accounted for. A rule for missing or delayed readings requires an additional error model.

## The limit of the intervention

Modify the classical device by redrawing the pointer uniformly among the two slots of the sign just reported after every read. Each reading is repeatable immediately. The next conditional probabilities now depend only on that last sign and the number of intervening events. They match the target for every such gap by the same overlap calculation. By induction the entire law of adaptive strings of sign readings agrees, including the intervention test. This is an explicit invasive classical implementation with fresh randomness.

A successful test can therefore reject the specified noninvasive explanation. It cannot establish a unique microscopic implementation or distinguish quantum measurement from every invasive mechanism. This distinction is related to the noninvasiveness assumption in [Leggett and Garg (1985)](https://doi.org/10.1103/PhysRevLett.54.857) and comparisons of measurement schedules in [Kofler and Brukner (2013)](https://doi.org/10.1103/PhysRevA.87.052115). No data were collected. A third-event frequency near the lower bound alone does not grant the conditional probabilities needed by this design.
