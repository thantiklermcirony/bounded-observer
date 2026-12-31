# Which records survived?

**Daniel John Murray · Bounded Observer R533 · 1 January 2027 · Local research in progress**

[Four-page paper](R533-Which-records-survived.pdf) · [Move the acceptance rate](R533-which-records.html) · [Technical guide](Draft-R533/README.md) · [Proof replay](R533-replay.txt) · [Archive replay](R533-data-replay.txt)

## What changed the direction

An outside reader asked whether we can explain how people inside a world establish a fact without quietly giving them a reliable clock, independent questions and a trustworthy account of the past. This is a more demanding test than asking whether a familiar equation appears somewhere in the mathematics.

**The most useful distinction is between agreeing on a record and knowing why that record survived.** Imagine a writer and a reader who share a random digit. The writer only accepts a two-digit message when its first digit matches the shared one, then sends just the second digit. Every possible message survives half the time. The reader gets both digits right. Checking that all four messages are represented equally would never uncover the trick.

That observation gave us an exact calculation. It also changed the interpretation of real measurements.

## The six questions to put to the whole programme

| What could the mathematics be taking for granted? | What R533 actually needs | What remains to explain |
|---|---|---|
| Space | The ordered scan needs no coordinates, spatial distance or distinct sites. The ion example is given directions in quantum state space. | Why a network of physical interactions has a particular spatial dimension, locality or metric. |
| Time | We are allowed to ask one question before another and keep the answer. | Why that order exists, what a clock costs, and how clocks compare in motion. |
| Objects and distinctions | Labels, controllable operations and a way to recognize repeated preparations enter the definitions. | When two histories amount to the same physical object for every accessible continuation. |
| Common reality | We can derive agreement of future response statistics from identities between histories. Two different underlying accounts can give exactly the same selected table. | Which interventions can break that equivalence without privileged access to the original. |
| Quantum structure | The [One Law](https://github.com/thantiklermcirony/bounded-observer/blob/main/papers/one-law-2026-12-17/formal/InsideKernel/Law.lean) quantifies over finite families, arbitrary complex coefficients, composition, reversal and permutations of copies. Its theorem derives a finite quantum trace representation from that condition. | Whether ordinary record consistency forces the full exchange and positivity tests. The complex scalars and ability to model composite histories are already present. A stable classical notebook alone does not establish this law. |
| Our world | A specified instrument model gives numbers we can confront with a public dataset. | Selection of physical dynamics, particles, constants, spacetime evolution, the origin of self-maintaining observers and subjective experience. |

The reader's change of perspective helps us judge the questions. Its enthusiasm does not change the evidence. We must keep both directions of the argument in view. A record of a possible world has to be produced by processes allowed in that world. Consistency of a record alone need not identify which of several processes produced it.

## Three results that belong together

1. **A question can come from the system being tested.** R532 needed independent challenges. With specific sharp operations and a protected record, R533 derives conditional independence from cancellation of two paths. In one example, testing each pair on a fresh system gives zero chance. Putting them in order on the same system gives 7/16. [How the scan works](Draft-R533/Switch.md)
2. **An actual approximation failed a planned check.** Among 153,120 selected changes, 49.61% had a bright middle answer. The sharp rule predicts exactly 50%. Repeated and orthogonal settings also changed when the ideal predicts zero. The apparatus and filtering need to be understood before interpreting the discrepancy. The two other analyses of this archive were exploratory. [Counts and controls](Draft-R533/Ion.md)
3. **An observation can be identical while its usable past differs.** Four preparations still gave different later responses after exactly the same dark answer. A fixed three-state classical model cannot match eight signed means. A two-level quantum system can. If the reader also gets free shared information, the comparison changes. On a different set of directions one bit with selective acceptance matches all eight measured frequencies. At equal rates the precise limit for simulating the 16 ideal probabilities is nine accepted trials per eleven. [Memory](Draft-R533/Memory.md) · [Exact selection theorem](Draft-R533/Seed.md)

## How much advance knowledge would explain the result?

Even keeping every trial leaves the question of what was already shared. For the specified ideal table, a one-bit message plus only **0.073679 bits of average prior information about the input** suffices to match all sixteen cells. This is an exact minimum up to the rounding shown. Matching the overall score alone takes just 0.035921 bits. Two further probes reveal more about a hidden dependency than more repetitions of the same score. These are model costs. We have not measured the correlation in the apparatus. [Proof and limits](R533-Prior.md) · [Rational checks](R533-prior.txt)

## One experiment that joins the results

Here is a proposal to test the memory comparison with questions generated inside a specified physical model. It has not been run or publicly registered. There is a conflict of assumptions to resolve before using it as evidence about the source itself.

1. Fix 1,000 attempts. For each try 13 alternating readings on the source. Group the 12 transitions by their number of changes, in a fixed lexicographic order within each class. Take position modulo eight in complete groups of eight only. [Order](Draft-R533/Order.md) proves fairness conditional on release and allowed public information.
2. The first two bits choose one of four preparations. Keep the third bit isolated until the writer commits a message or declines. It chooses probe 7 or 8. In the one-bit comparison the writer and reader share any advance randomness independent of the generated choices. Only one binary message reaches the reader. No other channel including timing, raw logs or prior disclosure of the third bit is allowed.
3. On a source failure or an explicit pre-probe decline, give half a point. On an answer give one for a hit, zero for a miss. Count any missing answer after the probe as a miss. Record every attempt and all reasons for failure. A source failure ends an attempt before the writer receives an input.
4. At full independence the average conditional score of the classical model is at most 3/4. The fixed decision rule below needs **792 points out of 1,000** for nominal risk at most 1%. A win challenges this memory model under its stated conditions. It cannot by itself validate the source, certify all quantum dynamics or favor Bounded Observer over ordinary projection theory.

**Why the threshold works.** Given the past, for credit $X$ in $[0,1]$ with conditional mean at most $h$, the factor $(a/h)^X ((1-a)/(1-h))^{1-X}$ for $a=4/5$ and $`h<a`$ has conditional expectation at most one. Weighted geometric mean is bounded by arithmetic mean. The product has expectation at most one. Require it to reach 100 at the fixed horizon. Squaring the product clears half-powers for exact integer comparison. Crucially the bound covers adaptive classical strategies. For nonzero leakage suppose, on each release given the past, the joint law of the three choices and all the comparator's advance information is within total variation $\eta$ of independent uniform choices times the same information marginal. Since credit lies between zero and one, $h=3/4+\eta$ suffices. The assumption concerns what the device knows. A sign histogram cannot establish it.

**Design calculation.** A balanced source releases with probability $507/512$ by summing the complete groups of eight. Under ideal independent launches, successful preparation and the supplied table the predicted score per attempt is $4931/6144$ including source failures. The following are probabilities of passing under that particular alternative. These are design estimates, not observations.

| Assumed maximum leakage in total variation | Required score | Probability of passing under the ideal independent model |
|---:|---:|---:|
| 0 | 792 | 80.74% |
| 0.01 | 800.5 | 57.67% |
| 0.02 | 811.5 | 24.49% |

Choose a leakage bound before a run, supported by independent evidence. The three alternatives are a sensitivity study. [Exact calculation](R533-prospective.py) · [Transcript](R533-prospective.txt)

## Where the next proof has to bite

The source theorem protects against all continuations **represented in its model**. A classical rival allowed a private tape outside that model can predict a sign that looks fair to everyone else. It would be circular to assume that the rival obeys the sharp quantum source model in order to exclude it. A better comparison must either enforce the independence boundary by a separately justified intervention or include the rival's extra dependence in the resource budget. An explicit impossibility result counts as progress if it identifies an assumption no inside observer can test with the allowed operations.

The question for a reviewer is concrete. Can two complete implementations have identical records for every allowed intervention, but give different answers about who knew the next question? If so, identify the weakest new intervention that separates them. Until then, this is a conditional piece of the foundations programme. The technical guide marks what is formal, what is argued on paper and what is measured. No new laboratory run or independent peer review took place.
