# What can an observer learn without starting the world over?

**Daniel John Murray · Bounded Observer · Programme overview through R392 · 29 December 2026**

[Reading guide](Draft-R392/README.md) · [Main result](Draft-R392/Network.md) · [Four-schedule test](Draft-R392/Compare.md) · [Limits](Draft-R392/Scale.md) · [Verification](R392-replay.txt) · [R391](Where-we-stand-R391.md)

## The part that matters for people

An observer lives through one continuous history. Every time we ask a question, we may change the very thing we ask about. Our instruments have memories of their own. When we agree that a pattern belongs to the world, how much of it could have come from those memories?

This edition gives a specific mathematical answer for finite quantum devices. It then asks a more ambitious question. Can the cost of being able to read a world determine the laws of its motion?

**The most important positive result is that a precise cost principle can select a specific interaction. The most important negative result is that this same principle can produce clocks whose hands barely move when we look.** Both results bear directly on the attempt to construct a single theory.

## 1. One history can supply a common calibration

R391 showed how an observer might infer separate quantum parts from their motion. A key assumption was a state that each individual measurement restores when we ignore its answer. Checking visible readings alone could miss a hidden reset.

[The new argument](Draft-R392/History.md) uses one continuing record. The apparatus has finite persistent memory, receives independently chosen questions and waits, and can write each answer to a fresh isolated label. If repeat errors vanish and it cannot keep exporting extra entropy into other resources, the long-run record gives a state that every unread command preserves. Different histories can occupy different parts of the same device. This identifies the recurrent part that the observer can actually reach.

[An explicit imitation](Draft-R392/Price.md) shows why the accounting matters. For two specified questions, a device that reads compatible switches and secretly refreshes its state can duplicate the rotating qubit record. But reproducing the ideal law requires at least **0.06629 bits per transition** of initial capacity or additional entropy export in this model. That is on top of the common answer tape. The ideal two-level measurement can run without the extra outlet when the controls are supplied. This is an entropy bound. Converting it into a heat measurement requires reservoir assumptions.

## 2. Two measured rates give a numerical prediction

Take two separately addressable pairs of questions with calibrated initial rates. The rates alone allow independent rotations. Impose the extra rule that the initial calibration stores the least possible free energy above a thermal reference at inverse temperature β.

The [network theorem](Draft-R392/Network.md) selects two quantum factors and predicts their coupling J from the half-rates g₁ and g₂ by

$$
\tanh(\beta J)=\tanh(\beta g_1)\tanh(\beta g_2).
$$

The rule supplies a number that an experiment could reject. For example at β = 1 and rates 0.7 and −0.9, the predicted coupling is about −0.46347 in the specified units. Giving independent clocks suitably chosen random local fields can reproduce all of the individual two-reading curves. A [four-schedule comparison](Draft-R392/Compare.md) distinguishes the models by asking a question at the second clock between readings of the first, sometimes discarding the answer and sometimes skipping the question entirely.

At matched waits near 1.695 the predicted contrast is one in the coupled model and zero in the independent model. With the specified timing, preparation and measurement guarantees, **560 or more positive scores in 1,000 independent trials** would flag transmission. The calculated false-flag and miss probabilities are below 0.086% and 0.072% respectively. A signal through the measuring hardware is still possible. This comparison measures the magnitude of coupling and cannot by itself fix its sign. No physical data have been collected.

## 3. Why the first version of the principle fails

Consider a growing number of clocks with the same nonzero starting rate.

| What is minimized or required | What happens |
|---|---|
| [Least initial free energy at the specified rates](Draft-R392/Scale.md) | Every subset interacts. An exponentially rare, high-energy configuration carries almost the entire starting rate. At every fixed finite delay the local signal disappears as the network grows. |
| [Smallest possible energy range](Draft-R392/Range.md) | The range grows only as the square root of the clock count, but even the best delay loses the directional signal at this threshold. |
| [A perfect quarter turn at one tick](Draft-R392/Ticks.md) | Four distinct energies with large degeneracies can imitate arbitrarily many independent clocks at all integer ticks. An intermediate reading can tell them apart. |
| [Both the specified rate and that quarter turn](Draft-R392/Both.md) | The minimum initial costs add in the large-system limit. Keeping that total initial price bounded still requires exponentially growing energy range. |

The conclusion is a constraint on the proposal. A law that rewards only the cheapest calibration at a prescribed instantaneous rate fails to ensure usable finite observations. It cannot on its own explain why real clocks keep working over a range of scales.

## Where the whole programme stands

The [founding law](https://github.com/thantiklermcirony/bounded-observer/blob/15f96dfe326a6c7d63c5ea7a9b3cbd4dfca117fe/papers/one-law-2026-12-17/THE_ONE_LAW.md) starts with comparisons of possible journeys, their composition and reversal, and positivity across copies. Under its stated assumptions the formal work relates the comparison data to finite matrix realizations. This gives mathematical structure to the words “go out, come back and compare”. A common matrix description leaves many physical rules of change available. Each row below separates the relevant mathematical result from the further step needed for a unified physical account.

| Part of the world | Strongest relevant foothold | Missing step |
|---|---|---|
| Quantum structure | The [representation theorem](https://github.com/thantiklermcirony/bounded-observer/blob/15f96dfe326a6c7d63c5ea7a9b3cbd4dfca117fe/papers/one-law-2026-12-17/formal/README.md) characterizes finite matrix realizations of return data under explicit assumptions. The [interference bound](Draft-R380/Frame.lean) makes that structure testable with given controls. | The [fixed generator result](Draft-R389/Motion.md) leaves the available states and the actual interactions to be explained. [R387](Draft-R387/Order.md) derives the rules of a particular clock from two additional demands on observations. Explain the origin of those demands and of the marks themselves. |
| Observers, instruments and shared facts | [Calibration](Where-we-stand-R368.md), [the measured boundary](Where-we-stand-R370.md) and [records that force an explanation](Where-we-stand-R375.md) distinguish what a bounded observer can recover from what remains hidden. | [R391](Draft-R391/Rigidity.md) can identify parts on a single system with a trusted calibration condition. [R390](Draft-R390/Inside.md) provides a finite reader given access. The [one-history result](Draft-R392/History.md) supplies calibration in a specific limit. Derive reusable clocks, independent controls and record restoration from the same dynamics. |
| Time, information and thermodynamics | [Event clocks](Where-we-stand-R376.md), [prediction](Where-we-stand-R377.md) and [memory disturbance](Draft-R378/Quantum.md) quantify the benefit of memory and the cost of reliable reuse. | Explain why the [replay assumptions](Draft-R389/Time.md) should hold for physical instruments and derive preparation, operation, correction and restoration in a common dynamics. The [R380 reader](Draft-R380/Reader.md) counts its initialized memory. [Conserved marks](Draft-R388/Bank.md) impose a cost in one hardware model. Derive a general supply and cost of reliable records. |
| Space, gravity and horizons | [Distance](Where-we-stand-R365.md) and [clocks responding to a source](Where-we-stand-R371.md) locate missing physical information. The [R382 bound](Draft-R382/Onset.md) and [R383 fast model](Draft-R383/Waves.md) separate mechanisms with similar spatial patterns. | Explain why a [recovered interaction graph](Draft-R390/Permanent.md) should admit a shared causal geometry and how that geometry responds to matter. [Distinct interaction graphs](Draft-R387/Boundary.md) can survive even perfect recovery of the clock order. The continuum cone argument and the balance premise in the gravity work remain conditional. |
| Matter, interactions and constants | [Matter as a reference](Where-we-stand-R373.md) and [shared particle experiments](Where-we-stand-R374.md) show why comparing across systems can reveal dynamics hidden within each. | [Shared motions](Draft-R388/Motion.md) are now classifiable for specified families. [Calibration pricing](Draft-R392/Network.md) can select a logarithmic interaction, given rates and temperature. Derive a physically justified selection rule and the actual particle spectrum, interactions and constants. |
| Cosmology | The [programme map](https://github.com/thantiklermcirony/bounded-observer/blob/15f96dfe326a6c7d63c5ea7a9b3cbd4dfca117fe/docs/programme-overview.md) records conditional geometric results and counterexamples. | Reconstruct a quantitative cosmic history, account for the initial conditions required by the observer models and check predictions against independent measurements. |
| Life and adaptation | [Adaptive records](https://github.com/thantiklermcirony/bounded-observer/tree/15f96dfe326a6c7d63c5ea7a9b3cbd4dfca117fe/branches/adaptation) give examples in which history changes response. | Demonstrate when the content of a record is necessary for the carrier's persistence at matched resources, then explain its origin. |
| Experience, language and other people | A person can retain a compressed account of past events, model alternatives and exchange evidence. [IDA](https://github.com/thantiklermcirony/bounded-observer/tree/15f96dfe326a6c7d63c5ea7a9b3cbd4dfca117fe/branches/ida) distinguishes reports from physiological signals. | Explain the origin of a self-model, emotion and subjective experience. Quantum fidelity makes no claim about consciousness. |

## The next decisive question

The programme aims to explain how a universe can contain observers who learn its laws, build instruments and correct their own mistakes. The new results reach from a continuing record to a conditional choice of dynamics. They also show why the choice needs a stronger physical basis.

A sharp next test is to require the **same** finite observer to maintain a known contrast throughout an interval of time resolutions, with limited energy range, limited preparation and no unobserved stream of resets. Price the clock, control, source and reusable record together. Determine the least possible total cost, or show that distinct physical laws continue to meet precisely the same requirements. Measurements between ticks are especially informative because they expose what a single clock schedule can hide.

The existence of a mathematical minimum does not demonstrate that nature adopts it. No step here derives all matter, a common spacetime, cosmological history or subjective experience. The human significance lies in learning which claims observers can justify about their position and what their records leave undecided.

## Evidence and version

[The replay report](R392-replay.txt) lists eleven calculation logs and sixteen named Lean checks. The [guide](Draft-R392/README.md) explains exactly what is formalized. The main network proof, the entropy argument from a continuous record and the asymptotic results are written mathematics requiring independent review. Numerical examples are synthetic.

The [public GitHub research edition](https://github.com/thantiklermcirony/bounded-observer/blob/15f96dfe326a6c7d63c5ea7a9b3cbd4dfca117fe/docs/programme-overview.md) and [profile](https://github.com/thantiklermcirony/thantiklermcirony/tree/06327e82a08b22030f38f0e1080e2b44f0dc7093) cover R362. R363 through R392 are local research drafts. Extract the complete archive to preserve the links.
