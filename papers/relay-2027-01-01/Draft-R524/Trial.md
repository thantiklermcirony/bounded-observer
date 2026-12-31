# An experiment a finite observer could fail

**R524 · Proposed protocol, no device data**  
[Derivation](Arrow.md) · [Calculations](arrow.py) · [Output](arrow.txt)

## A threshold without choosing a temperature

Use a device with at most **16 total quantum levels** affecting the evolution, with at least three pointer labels arranged cyclically. Take the maximally mixed reference $I/d$, where $d\le16$. This reference always commutes with a fixed unitary and all pointer projectors. The preparation cost is $\log d-S(\rho)\le\log16$. No temperature measurement or estimate of the initial entropy is required for that upper bound.

The null model uses one unitary, an antiunitary reversal taking it to its inverse, a preparation invariant under that reversal, and time-even pointer projectors measured by the Lüders rule. Each trial begins with an initial reading followed by **16** repetitions of the unitary and the same reading. Success requires all 16 increments to be $+1$ modulo the number of labels. No start position is discarded.

By [the preparation bound](Arrow.md), for any success probability $p$,

$$
(2p-1)\log31\le\log16,\qquad
p\le p_{\rm ent}=\tfrac12(1+\log16/\log31)=0.90369817\ldots .
$$

The linear inequality remains valid on the upper branch by the same dual score. The [stronger overlap estimate](Capacity.md) with $\mathrm{tr}(\rho^2)\le1$ gives $p\le p_0=(1+1/\sqrt 2)/2=0.85355339\ldots$. Use this latter bound below. The bound at fixed dimension need not be attainable. For a test it is enough that it holds for every device satisfying the null assumptions.

## A possible decision rule

1. Before the test identify all memory retained by the apparatus, justify the dimension ceiling, specify the physical reversal, and check the reading operation independently. A readout controller feeding a count into the device belongs in the model.
2. Fix the trial count and positions of the readings in advance. Require whole-trial success probability inflation of at most 0.01, conditional on every prior trial record. A raw one-percent error **per reading** is insufficient. A bound in total variation on the whole record or a sum of certified per-operation error bounds can justify the allowance.
3. Run 21 trials. Count timeouts, faulty starts and unreadable sequences as failures. Reject this joint null only if all 21 are successful. Under the assumptions the probability of that event is bounded by $(p_0+0.01)^{21}<0.04593$ by iterating conditional probabilities. With ideal readings, 19 trials give a bound below 0.04937. No independence is necessary if the conditional guarantee is established.
4. Preserve complete raw trajectories, preparation tags, resets and readout settings. Do not retry until a favorable batch appears. The error guarantee applies to one prespecified test. A failed rejection is inconclusive.

The alternative of a three-position ring with a hidden direction bit fits in six levels and attains perfect progress when launched in the positive sector. As a control choose the opposite direction and then a fair mixture of the two. The same device then gives probabilities zero and one half respectively. The ideal time-symmetric 32-phase turn with a single starting label is a second control, outside the dimension ceiling. Uniform initial phase on that orbit gives only $1/32$ for 16 positive moves.

## Interpretation

A rejection challenges a **combination** of dimension, initialization, symmetry, controls, noise budget and measurement assumptions. A chosen direction hidden in an uncounted register, a time-dependent drive, a measurement that prepares the next state, postselection or an incorrect reversal assignment can all account for a violation. Distinguishing these explanations requires independent controls, particularly the result of deliberately reversing the preparation while keeping the pointer and subsequent operations fixed.

The observer could also choose at a randomly selected step to request a repeat reading with no intermediate unitary. The ideal projective device returns the previous value with certainty. An autonomous tape that advances on every query and receives no information about this choice fails that control. The hidden tape and the physical device must receive exactly the documented inputs, including the presence or absence of a step. A tape that senses the operation or has an independent move trigger is a different alternative. Keep such controls separate from the primary 21 trials.

This test can discriminate a resource promise within known quantum mechanics. It cannot by itself establish the Bounded Observer programme or an irreversible law of nature. The protocol consumes a sequence of interventions, a way of recording them and a preparation for each trial. The [internal display calculation](Latch.md) addresses a separate autonomous model with no externally timed decision to stop.
