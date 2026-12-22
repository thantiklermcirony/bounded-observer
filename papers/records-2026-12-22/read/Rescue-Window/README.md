[All studies](../../ORDER.md) · [Original source](../../collection/Rescue-Window/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# A forecast the observer can check before the switch

**Bounded Observer · 21 December 2026 · Working research edition · Unpublished**

[Start with the particle experiment and the return polynomial](Exchange/README.md) · [Hyperbolic geometry and memory](Commands/README.md) · [Open the calculator](../../collection/Rescue-Window/index.html) · [Four pulses and a fifth check](Returns.md) · [How two signals can generate the flow](OneRecord.md) · [Reproduce everything](REPLAY.md)

**The most important change in Claude's assessment is the question it makes possible.** Can an observer predict a transition it has never seen by measuring only how a system comes back? The programme gives one answer in terms of three rates. We now have another using the times taken to return after four pulses. Both make quantitative commitments. We can test whether they agree before giving either method the actual switching boundary.

The original switching study below uses calculation and simulation. The linked geometry extension includes secondary analysis of measured data. No measured validation, clinical inference, public release or claim of priority is made. The work is based on [the checked public edition](https://github.com/thantiklermcirony/bounded-observer/tree/c6bf12fe34bd38f21261844b8117775915718c28).

## What Claude got right

* The blanket objection that the programme gives no measurable number is untenable. For one common scalar fold chart and one common mobility, initial, mirror and rescue return rates predict a critical pulse duration. At equal rates $\lambda$ it is $\pi/\lambda$. At unequal rates the general formula is in [the linked proof](https://github.com/thantiklermcirony/bounded-observer/blob/c6bf12fe34bd38f21261844b8117775915718c28/formal/RescueWindow.lean#L269). It uses no fitted passage times. Rates, the threshold, the mirrored condition and the interpretation of the sections still have to be measured or established.
* The product $\lambda_mT_c$ must lie strictly between 0 and $2\pi$ in that model. This is an exclusion test with a broad allowed range. Knowing only the mirror rate does not select a point in the range. The exponent band and asymptotes apply to fixed sections and constant mobility.
* I independently rebuilt all 19 Lean modules in the two cited targets from the local source tree identical to the public revision. The logs contain 150 and 170 axiom reports. All use at most the standard three named axioms, with four requiring none. The numbers count declarations audited, including intermediate mathematics. They are not independent predictions.

## What still needs correcting

**The logical direction matters.** The [flow proof](https://github.com/thantiklermcirony/bounded-observer/blob/c6bf12fe34bd38f21261844b8117775915718c28/formal/BoundedObserver/Flow.lean#L44) assumes the quadratic drift, then proves that its rapidity advances uniformly. It does not by itself force a physical apparatus to follow that drift through a parameter change. Bounded composition within each setting leaves freedom in how different settings identify the same physical state. Our shifted-origin model proves this point even with analytic coefficients and a perfect match to every positive return rate.

**The standard theory can impose the same preparation.** A conventional calculation with entry at the prepared stable point and exit on the recovery basin boundary makes the very same prediction. The framework earns credit for proposing physically specified observations and for making the restrictions explicit. Against an account that fits the two sections freely it saves parameters. Against an account that uses the same sections it has no exclusive numerical advantage.

**Noise has no general shortening sign.** The [diagnostic](https://github.com/thantiklermcirony/bounded-observer/blob/c6bf12fe34bd38f21261844b8117775915718c28/formal/RescueWindow.lean#L1792) uses a local variance, a reporter slope and a control distance, with assumptions about noise and readout. Three return rates alone do not determine it. The [first mean correction coefficient](https://github.com/thantiklermcirony/bounded-observer/blob/c6bf12fe34bd38f21261844b8117775915718c28/formal/RescueWindow.lean#L1830) is proportional to $(a+A^2)^{-2}-(a+B^2)^{-2}$. It vanishes at equal sections and has either sign otherwise. This derivative calculation does not establish the distribution of noisy switch times. The reported historical timing miss remains unverified here. The [public yeast note](https://github.com/thantiklermcirony/bounded-observer/blob/c6bf12fe34bd38f21261844b8117775915718c28/papers/one-law-2026-12-17/patterns/YEAST.md) tests a different prediction.

## What this investigation added

| Question | Result | Remaining cost |
|---|---|---|
| Can the finite trace law and the composition clock occur in one system? | [Yes, a worked two-level example](../../collection/Rescue-Window/SharedRecord.lean), including [a whole pulse](../../collection/Rescue-Window/Example.lean). The same two trace readings yield the rapidity and the rescue equation. | An explicit generator, control wiring, two ensemble estimates and sufficient contrast. This is a common realization. |
| Can the answer be selected without inserting the quadratic equation? | [Within an affine family of two-signal generators](../../collection/Rescue-Window/AffineFold.lean), equal squared return rates per unit control distance at two distinct levels force the original flow in one basis. | A shared, independently calibrated control and signal model across the fold. |
| What if the two settings quietly change coordinates? | [Four returning pulses](../../collection/Rescue-Window/FourReturns.lean) and one independent rescue rate recover the deadline and pulse clock. The method works even in the shifted example. | Fixed pulse and recovery dynamics, a repeatable marker, clock precision and no unobserved change of regime. |
| What if every observed trial agrees by accident? | The [slowdown counterexample](Returns.md) preserves the measured trials exactly while allowing arbitrarily long deadlines. A fifth trial detects the particular example we tested. | Finite agreement alone never proves a law on a region the trials have not reached. |

The existing project already has [projective measurements](https://github.com/thantiklermcirony/bounded-observer/blob/c6bf12fe34bd38f21261844b8117775915718c28/formal/BoundedObserver/Projective.lean), a [Riccati representation](https://github.com/thantiklermcirony/bounded-observer/blob/c6bf12fe34bd38f21261844b8117775915718c28/formal/RescueWindow.lean#L1632) and a [smooth counterexample](https://github.com/thantiklermcirony/bounded-observer/blob/c6bf12fe34bd38f21261844b8117775915718c28/formal/RescueWindow.lean#L945). An October local project note had also identified the need for the same coordinates. The additions above use those insights in a specific physical construction, a restricted converse and an independent timing calculation.

## What the literature search found

[Prior work recorded by the programme](https://github.com/thantiklermcirony/bounded-observer/blob/c6bf12fe34bd38f21261844b8117775915718c28/docs/prior-arrivals.md#L43) includes [Ritchie, Karabacak and Sieber](https://pmc.ncbi.nlm.nih.gov/articles/PMC6405451/) on overshoot duration and noise and [Enache and colleagues, Section II](https://arxiv.org/pdf/2401.07712) on the exact rectangular-pulse boundary with the same starting and rescue condition. These are real alternatives to an exclusive claim about the equation.

I followed the historical optics lead. Three different times occur in these papers. A switching delay after a step, the critical length of a pulse and the time from the end of a pulse to a particular detector crossing answer different questions.

| Lead | Evidence available | Decision |
|---|---|---|
| [1983 rubidium cavity study](https://www.sciencedirect.com/science/article/abs/pii/0030401883901098) | The abstract describes switching time versus a cavity-length offset. | Insufficient to identify a finite-pulse boundary and matching rates. |
| [1986 InSb study](https://opg.optica.org/josab/abstract.cfm?uri=josab-3-9-1157) | Critical slowing and pulse-dependent switching. | Relevant apparatus. No complete paired record verified. |
| [Segard and Macke, 1988](https://doi.org/10.1364/OBI.1988.ThE.1) | The abstract describes critical pulse duration separating a switch from a return, and logarithmic delay nearby. | Closest historical lead. I could read the abstract. I could not verify a dataset, trial design or all required rates from it. |
| [Cavity solitons, Fig. 25 and discussion](https://pureportal.strath.ac.uk/files/4838800/AckeFirth_DissipativeSolitons_2005_.pdf#page=37) | A 1.7 microsecond ignition pulse and a 25.4 microsecond switching time in one trace, plus switching times versus excess pulse area. | A useful illustration of two different times. Neither value can be silently substituted for the critical duration. |
| [Monitored qubit experiment](https://cas.minesparis.psl.eu/~leghtas/papers/Ficheux-al-arXiv_2018.pdf#page=2) | Under- and overdamped ranges of a driven dissipative qubit. | Related physical controls. The prescribed swap, drive and recovery comparison here has not been demonstrated in that apparatus. |

Searches covered optical and microwave bistability, switching versus pulse duration, noncritical slowing, electronic fold transients, overshoots and projective recovery timing. This was a targeted search, with incomplete access to several papers. I found no independently usable set of rates and matched thresholds, or four qualifying return traces with an independent rate. This does not establish absence of earlier work.

**The highest-value next observation is a withheld return trace.** In the simulated pair the same first four returns forecast a fifth delay of 2.29609. The unmodified system gave 2.29609. The hidden slowdown gave 2.17185. Then independently measure the switching boundary. The [test design](Returns.md) specifies the order of measurement and the outcomes to keep. The [separate gravity note](../Observer-Viability/README.md) records why the necessity of a memory does not settle the geometry.
