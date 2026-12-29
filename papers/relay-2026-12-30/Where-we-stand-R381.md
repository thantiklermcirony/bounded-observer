# What could an observer inside the world actually find out?

**Daniel John Murray · Bounded Observer · Whole-programme overview through R381 · 29 December 2026**

[New gravity and time supplement](Draft-R381/README.md) · [Paper argument on time](Draft-R381/Delay.md) · [R381 checks](R381-replay.txt) · [Programme and quantum study through R380](Where-we-stand-R380.md)

## The result that connects the last two studies

The goal is a theory of everything that explains both the universe and the people trying to describe it. Imagine two worlds in which every measuring instrument eventually settles on the same reading after a change. Could an observer tell them apart? In a pair of local models we can now give an exact answer. **Keep a clock beside the instrument and watch how it gets there.**

We constructed two rules that give exactly the same final response to every fixed source on a connected graph. The first rule redistributes a conserved quantity between neighbours. The second also remembers a current. In the first model, doubling the wavelength makes the wait about sixteen times as long at large sizes. In the second, it multiplies the wait by about four. The same final picture can hide very different physics.

| What we asked | What changed | What is still required |
|---|---|---|
| Can a fixed local change in the network imitate a lasting gravitational signal? | [In stable periodic networks](Draft-R381/Patch.md) it leaves a bounded directional trace while the proposed mass reading tends to zero. | This argument assumes a three-period network, a calibrated reading and stability. Random and evolving backgrounds remain open. |
| Where must the balancing response go? | [In a scalar model](Draft-R381/Field.md), nearby compensation disappears from the longest wavelengths. A distributed compensation can survive when the field is unscreened and the two measurement effects do not cancel. | Explain why such a field and coupling arise. The coefficients used to reproduce the target normalization were inputs. |
| Can a local rule produce the distributed balance? | [Yes, in the two specified exchange models](Draft-R381/Delay.md). A conserved initial total fixes the reference. Their different settling times give a test. | Determine whether a microscopic model supplies the current, the clock and the source. Neither rule derives Einstein's equations. |
| Could the observer retain the evidence? | [Matching an exact exponential return](Draft-R381/Return.md) through N ticks needs N+1 dimensions in the stated unitary amplitude model. The second curve cannot be that kind of return even at two ticks. | Specify how a real measurement couples to those dynamics. Finite precision changes the inference dramatically. |

The calculations and 15 selected Lean results in R381 are available for inspection. The principal network analysis is a written proof. There is no observed gravitational signal in these studies. The promising common thread is that what a world looks like after it settles can leave its physical laws undecided. How it responds in time, and whether an observer can afford to measure that response, put further restrictions on those laws.

## How to read this edition

The R381 archive includes the preceding R380 edition in full. Extract the archive before opening relative links. The public GitHub edition remains separately versioned.

---

[R380 paper](Draft-R380/Question.pdf) · [Methods and code](Draft-R380/README.md) · [R380 replay](R380-replay.txt) · [R379 paper](Draft-R379/Six.md) · [R379 replay](R379-replay.txt) · [Public edition through R362](https://github.com/thantiklermcirony/bounded-observer/blob/15f96dfe326a6c7d63c5ea7a9b3cbd4dfca117fe/docs/programme-overview.md)

## One goal across the programme

A theory of everything from inside the world would have to explain how we can know anything about that world. The matter that makes stars must also be able to make a clock, a living body, a memory and a person who asks whether the clock can be trusted. We want one mathematical account in which those things coexist, and in which the observer can find the limits of their own account.

The strongest progress here is that the theory can now put a price on a particular kind of doubt. When an instrument gives us the same reading again, did we learn something twice? We can construct mechanisms where any chosen short test is fooled. We can also specify when an observer with enough control **must** be able to expose reuse, even without knowing the mechanism.

The central missing result remains a law of physical change that makes the instrument, the observer and the world they measure consequences of the same premises. There is no defensible completion percentage. A single open choice of dynamics can affect every discipline below.

## From one rule to a question someone can ask

1. **Specify what comparisons mean.** Actions can follow one another and have a formal reverse. The [founding law](https://github.com/thantiklermcirony/bounded-observer/blob/15f96dfe326a6c7d63c5ea7a9b3cbd4dfca117fe/papers/one-law-2026-12-17/THE_ONE_LAW.md) imposes positivity across comparisons of many copies. The Lean representation theorem characterizes traces of finite matrix actions. Ordinary boundedness by itself would say much less.
2. **Find what an observer can infer.** A [record of returns](https://github.com/thantiklermcirony/bounded-observer/blob/15f96dfe326a6c7d63c5ea7a9b3cbd4dfca117fe/papers/relay-2026-12-29/Inside-R348/Returns.md) may determine every future comparison of one kind. Physically different instruments can still agree on every such record. A new intervention can make their difference visible.
3. **Test the source of the evidence.** In [R378](Where-we-stand-R378.md), a hidden sign can make a long run of votes agree. In a quantum model the best way of preserving information while limiting one kind of false agreement depends on how the memory transforms under reversal.
4. **Ask the same question of every mechanism.** [R379](Draft-R379/README.md) finds a six-use minimum for two tightly calibrated models. [R380](Draft-R380/Timing.md) removes the guarantee of four perfect initial uses and allows any starting state. Lean checks both an inequality directly from the founding law and a second result applying to arbitrary starting matrices. Turning these inequalities into experiments requires specified physical controls.
5. **Include the experimenter.** A [finite reversible reader](Draft-R380/Reader.md) can supply its questions from prepared registers, count the answers and emit a verdict. The observer needs independent settings, a clock, isolation and a store of usable initial states. The theory still owes an account of how those resources arise and persist.

## The quantum experiment in plain language

Suppose a box claims to erase certain differences every time it is used. A researcher can move a sequence of flips earlier or later and bring the different histories together. Truly independent erasure destroys their interference. In a reversible box with a limited place to hide the information, enough histories have to overlap.

For a memory that holds at most the equivalent of two qubits, any one yes-or-no test through four uses can be fooled by some box. In a known basis, a test checking every returned bit works within **14 uses** for dephasing. A version working also for complete replacement uses **30**. The exact earliest possible tests between those limits remain unknown.

Detection and confidence are different. A longer monitored version uses up to 30 calls per round. At eight or more hits in 63 rounds, the risk of falsely identifying independent dephasing as finite reuse is about 4.20%. The worst risk of missing reuse is about 4.73%. These are [exact model calculations](Draft-R380/rounds.txt), with no reset of the hidden memory. If the conditional hit rates could be off by a percentage point, 11 hits in 86 rounds would suffice. A one-sided [collective test](Draft-R380/Prior.md) can instead use enormous coherent storage. No laboratory results are reported for these tests.

## What the whole programme can and cannot explain

| Part of the world | Strongest relevant foothold | Missing step |
|---|---|---|
| Quantum structure | The [representation theorem](https://github.com/thantiklermcirony/bounded-observer/blob/15f96dfe326a6c7d63c5ea7a9b3cbd4dfca117fe/papers/one-law-2026-12-17/formal/README.md) characterizes finite matrix realizations of return data under explicit assumptions. The [interference bound](Draft-R380/Frame.lean) makes that structure testable with given controls. | Identify the available states, actual physical evolution and interactions. Finite records alone do not prescribe them. |
| Observers, instruments and shared facts | [Calibration](Where-we-stand-R368.md), [the measured boundary](Where-we-stand-R370.md) and [records that force an explanation](Where-we-stand-R375.md) distinguish what a bounded observer can recover from what remains hidden. | Construct the interventions and trusted references inside one physical system, including the observer's own resources. |
| Time, information and thermodynamics | [Event clocks](Where-we-stand-R376.md), [prediction](Where-we-stand-R377.md) and R378 quantify the benefit of memory and the cost of reliable reuse. | Derive preparation, operation, correction and restoration in a common dynamics. The [new reader](Draft-R380/Reader.md) counts its initialized memory. Derive its physical supply and cost. |
| Space, gravity and horizons | [Distance](Where-we-stand-R365.md) and [clocks responding to a source](Where-we-stand-R371.md) locate missing physical information. Two transfers differing by a factor of two can agree on every first-order clock change, yet differ under a local pulse. A local defect can also be nearly invisible to distant signals in finite web examples. | Supply the finite origin of a shared causal geometry and its response to matter. The continuum cone argument and the balance premise in the gravity work remain conditional. |
| Matter, interactions and constants | [Matter as a reference](Where-we-stand-R373.md) and [shared particle experiments](Where-we-stand-R374.md) show why comparing across systems can reveal dynamics hidden within each. | Select the actual particle spectrum, interactions and parameter values by the same law. |
| Cosmology | The [programme map](https://github.com/thantiklermcirony/bounded-observer/blob/15f96dfe326a6c7d63c5ea7a9b3cbd4dfca117fe/docs/programme-overview.md) records conditional geometric results and counterexamples. | Reconstruct a quantitative cosmic history, account for the initial conditions required by the observer models and check predictions against independent measurements. |
| Life and adaptation | [Adaptive records](https://github.com/thantiklermcirony/bounded-observer/tree/15f96dfe326a6c7d63c5ea7a9b3cbd4dfca117fe/branches/adaptation) give examples in which history changes response. | Demonstrate when the content of a record is necessary for the carrier's persistence at matched resources, then explain its origin. |
| Experience, language and other people | A person can retain a compressed account of past events, model alternatives and exchange evidence. [IDA](https://github.com/thantiklermcirony/bounded-observer/tree/15f96dfe326a6c7d63c5ea7a9b3cbd4dfca117fe/branches/ida) distinguishes reports from physiological signals. | Explain the origin of a self-model, emotion and subjective experience. Quantum fidelity makes no claim about consciousness. |

## How reality can push back

A result can recover part of an experiment and still give the wrong explanation. In the [archived circuit analysis](https://github.com/thantiklermcirony/bounded-observer/blob/15f96dfe326a6c7d63c5ea7a9b3cbd4dfca117fe/papers/return-2026-12-24/R101/Map/README.md), the contact reconstruction recovered 520 of 520 contacts. The proposed zero reverse covariance failed in every layout. The [photon comparison](Draft-R376/Exposure.md) likewise shows why testing an assumption about the detector matters. The new R379 and R380 calculations have no laboratory data.

## What changes for a human observer?

Imagine learning that five witnesses all got their story from the same person. Their agreement is real. The number of independent observations has changed. A similar caution applies to instruments, simulations and AI accounts of a paper. What matters is how evidence was made and which possible explanations the observer could actually rule out.

A coordinate grid can be a good tool. The mistake would be to assign a property of the grid or the instrument to the world without asking which other mechanisms give the same reading. The new result shows one way to resolve that ambiguity experimentally. For gravity we need to know what forces a local change to be visible far away. For a human account we need to know how an observer acquires, protects and corrects their own records, including the records from which they construct a model of themselves.

A convincing final theory must meet all three tests together. Derive the physical dynamics with its assumptions exposed. Show that those dynamics can produce the observers and controls used in the derivation. Then show where independent evidence favours that account and where it fails. We have precise pieces of the second test and a better way to carry out the third. The first is open.
