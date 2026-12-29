# Which laws could an observer inside the world actually tell apart?

**Daniel John Murray · Bounded Observer · 29 December 2026 · Local programme overview through R393**

[Main theorem](Draft-R393/Inside.md) · [Energy as a record](Draft-R393/Pointer.md) · [Reading guide](Draft-R393/README.md) · [Verification](R393-replay.txt) · [Previous overview](Where-we-stand-R392.md)

## What changed

Imagine two boxes of clocks. You watch one hand after another. They agree within the resolution of ordinary measurements, even between ticks. Their starting rates agree exactly. Now arrange for many hands to point the same way. One box can lift a weight. The other barely moves it.

In the model we can say how rare those arrangements are, how many different configurations an instrument needs to reach them, and how much energy the instrument can certify by **lifting a physical record into a higher-energy state**. An observer in the experiment has to find room for its own record. That changes which claims about the world it can support.

The [new theorem](Draft-R393/Inside.md) proves both directions. With too little memory, an entire class of finite observers can be fooled by a specific alternative law. Give the observer more internal states and it can force a quantitative lower bound on the cost of **any** law that still fits. It can do this with one fixed interaction, no switching during the observation, and a wide interval in which to read the result.

This is progress on a central problem in the programme. It also rules out a shortcut. Requiring accurate local clocks throughout time, at ordinary finite precision, does not by itself select the underlying dynamics. Additional assumptions about the interactions or the observer's interventions matter.

## One calculation links observation, motion and energy

Take independent two-level clocks as the reference. At launch their signs are uniformly distributed. An unusual imbalance of signs is exponentially rare. The logarithmic cost of reaching a fractional imbalance $q$ is
$$
 I(q)=\frac{1+q}{2}\log(1+q)+\frac{1-q}{2}\log(1-q).
$$
The imbalance makes a dimensionless energy drop of $Gq$ per clock possible, where $G$ is the half-frequency times the inverse temperature. But the record must have enough states to accommodate all the assignments of signs that lead to it. After allowing for that entropy, the best net rate at a budget $b$ is
$$
 \boxed{R_G(b)=\max_{0\le q\le1,\ I(q)\le b}\left[Gq-I(q)\right].}
$$

The same curve answers four questions, each with **different** premises.

| Question | Meaning of the budget per clock | What the curve gives |
|---|---|---|
| [How well do the individual clocks turn?](Draft-R393/Layers.md) | Negative log of the mean rotation error divided by clock count | Least initial excess free energy compatible with the accuracy in the large-system limit |
| [Can clever reversible tests find a difference?](Draft-R393/Access.md) | Log of the product of the blank workspace dimension and number of calls, divided by clock count | Least price of an alternative that passes every allowed test |
| [Can a reader inside the experiment find it?](Draft-R393/Inside.md) | Log of reader dimension divided by clock count | The same limiting price under a bound on interaction strength and with a growing, subexponential time allowance |
| [How much energy can go into a physical record?](Draft-R393/Pointer.md) | Log of available excited register states divided by clock count | Highest reliable energy drop less the log of the multiplicity used, in thermal units per clock |

At $G=1$ the full independent price is about **0.43378 nats per clock**. It first becomes unavoidable at a budget equivalent to about **0.47293 bits per clock**. That numerical threshold depends on $G$. It is not a constant of nature. The four answers share a counting argument and should not be counted as four independent observations.

For arbitrary finite source states, [the general transfer theorem](Draft-R393/Pointer.md) reduces the answer to an optimization over the destination energy populations. It explains when being out of equilibrium is enough to charge a record and when the surroundings must supply heat. A cold pure ground state is a particularly clear case. It can have positive excess free energy at a specified comparison temperature and still have no lower energy to give up in isolation.

## What would an experiment look like?

**The proposed first target is eight clocks and a register with 33 states at two energies.** The [resonant design](Draft-R393/Pointer.md) makes the record itself absorb the energy. For the reference model the probability of seeing the register charged exceeds 95.5% throughout the stated inspection window. Under the same conditions every admissible source with dimensionless initial excess free energy at most five has probability below 67.9% at any first inspection time. This includes arbitrary hidden source dynamics subject to the energy accounting.

For 256 independent trials the proposed rejection threshold is 210 charged records. With the specified additional one-percentage-point error allowance, the calculated false rejection bound is below 1.38 in a million. This is a prediction for a designed system. The interaction is collective and must be engineered. The test assumes an initially separate ready register, a known gap, a bound on the coupling, and no outside supply during a run. The numerical result has not been measured.

Three counterchecks matter.

* **Time can be misleading.** A [phase-based experiment](Draft-R393/Challenge.md) can be fooled by a source at equilibrium when no spectral limit is supplied. The charge test works at every time under its own physical assumptions. The reversed model's maximum charge probability there is below 0.000245%.
* **Many labels can share a much smaller device.** In the [1,024-label example](Draft-R393/Infer.md) the individual curves are exact, the cross-correlations vanish and the worst pair check fails less than 0.037% of the time. Write through the whole set and read back a randomly chosen label. The failure rate becomes 18.75%. Success on the longer test gives an information bound, with further premises needed to infer separate physical parts.
* **Allowing a new type of interaction changes the answer.** With a fixed maximum of $k$ sites per Hamiltonian term, a linear bound on energy span, and the specified treatment of hidden degrees of freedom, [the required precision](Draft-R393/Local.md) changes from exponential to polynomial. For two-site terms an error decreasing faster than $1/n$ forces the full independent price per site. At order $1/n$ a collective interaction can still reduce it. Matching the price alone cannot identify every term.

The [reader calculation](Draft-R393/Reader.md) also prices a clock with its record and program for a different task. It finds different orders of cost for reading ordinary product inputs and arbitrary quantum inputs. A small illustrative clock missed a 10% error target. A larger one met it at a single test setting. Both results are synthetic and both are retained.

## The whole programme

The central aim remains a single account of the universe in which an observer is made of the same things and subject to the same laws as the world being observed. Start with finite comparisons of possible journeys, their composition and reversal, and a positivity condition on copies. Ask what further structure follows, what can be observed and what had to be supplied.

| Area | What the programme can currently support | What still has to follow |
|---|---|---|
| Quantum foundations | The [finite representation work](https://github.com/thantiklermcirony/bounded-observer/blob/15f96dfe326a6c7d63c5ea7a9b3cbd4dfca117fe/papers/one-law-2026-12-17/formal/README.md) characterizes return data by matrix realizations under explicit conditions. [R391](Draft-R391/Rigidity.md) and [R393](Draft-R393/Infer.md) study when records justify distinct quantum parts. | Derive the physically available questions, preparations and interactions. Explain why these conditions apply in nature. |
| Time and dynamics | [R389](Draft-R389/Time.md) reconstructs a time coordinate from replay conditions. [R392](Draft-R392/Network.md) gives a particular coupling under least-cost calibration. [R393](Draft-R393/Inside.md) finds a whole range of costs consistent with apparent motion. | Explain why the same system supplies its reference clocks, and what selects its actual generator. Existence of a minimum is insufficient. |
| Observer, records and thermodynamics | [One history](Draft-R392/History.md) can supply a common calibration under stated limits. [R393](Draft-R393/Pointer.md) makes the record itself part of the physical exchange. | Account for making the reader and restoring or replacing the record with resources drawn from the same dynamics. The present result is a finite retention guarantee. |
| Space and gravity | [R390](Draft-R390/Permanent.md) infers interaction distances in specified networks. The [earlier geometry work](https://github.com/thantiklermcirony/bounded-observer/blob/15f96dfe326a6c7d63c5ea7a9b3cbd4dfca117fe/docs/programme-overview.md) contains conditional routes to causal cones and gravitational balance. | Derive a common causal geometry from finite physical interactions and show how it responds to matter. No ambient Euclidean metric enters the R393 price proof. No spacetime dimension follows from it either. |
| Matter and constants | [Shared measurements](Where-we-stand-R374.md) and [classification of motion](Draft-R388/Motion.md) expose relations that disappear when systems are studied separately. | Derive the particles, interactions, relative strengths and observed constants. No label count in the clock models is a particle prediction. |
| Cosmology | The programme distinguishes a law of motion from the records and resources required to observe it. | A quantitative cosmic history, origin of the required initial conditions and confrontation with independent data are missing. |
| Life and adaptation | [Adaptive records](https://github.com/thantiklermcirony/bounded-observer/tree/15f96dfe326a6c7d63c5ea7a9b3cbd4dfca117fe/branches/adaptation) provide examples where history changes future response. | Establish when a record's contents are necessary to maintain its carrier at matched resources. Derive the physical origin of such systems. |
| Self-models, emotions and experience | The work explains how finite systems can retain some distinctions and lose others. [IDA](https://github.com/thantiklermcirony/bounded-observer/tree/15f96dfe326a6c7d63c5ea7a9b3cbd4dfca117fe/branches/ida) separates available signals from personal reports. | Explain the emergence of self-models and experience. A physical memory bound alone cannot establish what anyone feels. |

## Where to press next

**Can a world with only small, bounded-strength interactions build the observer that proves the bound?**

The strongest enforcing reader recognizes a highly coordinated arrangement across many clocks. It is given that ability in its Hamiltonian. The strongest restriction on the competing laws, meanwhile, limits how many clocks any one term can involve. These two halves have to work under the **same** restriction. A decisive next calculation is to derive the detection threshold when both source and reader use only small interactions, pay for every control and have to create their own sequence of operations. No graph or distance should be inserted unless it is a justified part of the test.

A matching construction would connect thermodynamic cost to the spread of physical influence. A counterexample would tell us exactly which apparent observational powers came from giving the reader more than its own world could supply. Both outcomes would narrow the path to a theory of everything.

## Evidence and release status

The [replay report](R393-replay.txt) and [guide](Draft-R393/README.md) list eight calculation logs and 22 named Lean statements in four modules. The named statements cover supporting arguments. The full optimality proofs, constructions and limits are written mathematics awaiting independent review. There are no new experimental observations here. The programme remains open.

The [public research edition](https://github.com/thantiklermcirony/bounded-observer/tree/15f96dfe326a6c7d63c5ea7a9b3cbd4dfca117fe) and [profile](https://github.com/thantiklermcirony/thantiklermcirony/tree/06327e82a08b22030f38f0e1080e2b44f0dc7093) cover R362. R363 through R393 are local research drafts. For the previous programme review and earlier archives follow [R392](Where-we-stand-R392.md) and the [dependency review through R389](Where-we-stand-R389.md). Extract the full archive before following local links.
