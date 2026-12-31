# When do matching answers prove a shared record?

**Daniel John Murray · Bounded Observer R531 · Local research draft · AI-assisted analysis**  
[Main proof](Repair.md) · [Counterexample](Complex.md) · [Allowance for errors](Robust.md) · [Causal limit](Origin.md)

Give three isolated readers one question each. Only one of them gets asked about a particular bit. They always pass. Could any reader have given an entire answer sheet in advance, and would the sheets agree?

**The answer can change even when the observed answers are identical.** In a three-bit example, both the full transcript and the checking device's own quantum state agree with those of an honest shared random record. Yet no two readers can locally extract even one nonconstant perfectly matching label. Add a single comparison asking two readers about the same bit. Under the stated assumptions, a perfect result now forces a common word and fixes the checker state conditional on that word.

For length n the sharp fixed schedule has max(0, n − 2) extra settings in this comparison family. It requires zero population loss for exact recovery. The quantitative extension allows imperfect answers but assumes exact calibration capability. No laboratory measurements or independent scientific review are claimed.

## The short route

| Question | Argument |
|---|---|
| What can a checker do? | [Inside](Inside.md) defines the trial, compatible tables and an exact error cost. |
| When do two readers fall short? | [Quantum](Quantum.md) derives simultaneous readability for three readers using a specified checker and an exact two-reader prediction limit. |
| Can the checker mislead us? | [Complex](Complex.md) gives identical evidence without a common variable. [Boundary](Boundary.md) proves all minimal real realizations work and extends the failure to every length from three onward. |
| Which extra comparisons are necessary and sufficient? | [Repair](Repair.md) gives both directions. [Robust](Robust.md) gives a second proof by constructing the readouts with errors. |
| Did the record come from the event? | [Origin](Origin.md) shows why no final-state measurement alone answers this. It proposes a separate intervention. |

## Where the assumptions enter

[Height](Height.md) starts with linear questions, ordered faces of operational states and separating outcomes. The count needs neither space nor quantum amplitudes. The internal comparison still needs distinguishable settings, a stable instrument and constraints on what each reader can receive. For incompatible questions the analysis uses finite quantum systems, tensor separation and the specified calibration. These are premises in this edition. The record has no implied entropy or meaning.

[Character](Character.md) classifies real minimal measurements by trees and gives the complex phase test. [Optimal](Optimal.md) derives the star by maximizing the worst loss for a disputed column in the compatible-table problem. [Extraction](Extraction.md) and [Faster](Faster.md) give success guarantees at nonzero loss for that specified star when readers may use incompatible measurements. The stronger estimate grows quadratically with word length at fixed anchor weight.

## A separate experiment with a fresh external word

[Small](Small.md) gives the exact capacity for a small question set, quantitative stability and failure examples. [Separation](Separation.md) allows joint preparation and uses a spectral test to bound simultaneous recovery. [Examples](Examples.md) supplies five numerical designs. [Counter](Counter.md) tests the uniform protocol of R530 and shows how an exactly calibrated alternative can conceal missing information. These questions concern a source supplied before a delay.

## What Lean checks

| Source | Statements | Checked portion |
|---|---:|---|
| [Support](Support.lean) | 7 | Rank drop, induction over linear questions, calibrated height, rigidity and agreement from shared subfaces. |
| [Readers](Readers.lean) | 5 | Two sign equations, exchange of remote copies, obstruction, approximate commutator estimate and advance-score arithmetic. |
| [Repair](Repair.lean) | 5 | Preservation under transfer, lifting through an injection, dimension argument and exact condition for meeting every triple. |
| [Ports](Ports.lean) | 6 | Split signs, squared sums, real spectral inequality, anchor optimization, averaging and a sixteen-bit interval. |
| [Separation](Separation.lean) | 6 | Scalar and finite sum inequalities behind the externally labeled experiment, including the 32-label example. |

**The 29 statements are components.** The measurement models, conditional states, algebra of the central projections, classification, maximin proof, counterexample, operator inequalities, complete readouts and finite-error argument are on paper. The test schedule theorem as a whole is not formalized. The control targets the last integer implication of Support, with 1 changed to 2.

## Relation to existing work

The broad link between redundant records and compatible alternatives has precedent in [Riedel on spatial redundancy](https://arxiv.org/abs/1608.05377). Consistency checks involving three separated respondents have precedent in [Kempe and colleagues on entangled games](https://arxiv.org/abs/0704.2903). Predicting a sign before learning a setting is related to [Gopal and Wehner on post-measurement information](https://arxiv.org/abs/1003.0716). The phase constructions are related to [quantum fingerprinting](https://arxiv.org/abs/quant-ph/0102001) and [sampling matching](https://arxiv.org/abs/1811.09154). These references supply context. The claim to examine here is the particular combination of a minimal checker, indistinguishable transcript and sharp fixed schedule. No priority claim or exhaustive literature survey is intended.

## Synthetic checks

The scripts below are finite examples and arithmetic checks. They neither establish the universal statements nor supply empirical evidence.

| Script | Result |
|---|---|
| [ports](ports.py) | [Transcript](ports.txt) |
| [quantum](quantum.py) | [Transcript](quantum.txt) |
| [complex_test](complex_test.py) | [Transcript](complex_test.txt) |
| [extension](extension.py) | [Transcript](extension.txt) |
| [character](character.py) | [Transcript](character.txt) |
| [optimal](optimal.py) | [Transcript](optimal.txt) |
| [repair](repair.py) | [Transcript](repair.txt) |
| [robust](robust.py) | [Transcript](robust.txt) |
| [extract](extract.py) | [Transcript](extract.txt) |
| [faster](faster.py) | [Transcript](faster.txt) |
| [origin](origin.py) | [Transcript](origin.txt) |
| [counter](counter.py) | [Transcript](counter.txt) |
| [small](small.py) | [Transcript](small.txt) |
| [examples](examples.py) | [Transcript](examples.txt) |
| [separation](separation.py) | [Transcript](separation.txt) |

## Commands

From a trusted copy of this directory, run

~~~text
python -B verify.py --numeric
python -B verify.py --numeric --lean PATH_TO_FORMAL --compare
~~~

Recorded numerical environment used Python 3.11.9, NumPy 2.3.3 and SciPy 1.16.2. Results rounded near a numerical boundary may vary with platform. The full command uses the built [formal project](https://github.com/thantiklermcirony/bounded-observer/tree/main/formal) with Lean 4.37.0-rc2, Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e and both comparison executables. The source modules import Mathlib. They do not assume a founding physical law.

The checker verifies digests, rebuilds source files with warnings as errors, compares reports and checks solutions against [the exported questions](Questions.in) via con-leche and con-ron. Only the separate question export fills empty proof positions. The negative control changes the conclusion of Support.oneLine. The comparator must reject the mismatched statement.

[Verification script](verify.py) · [Manifest](SHA256SUMS.txt)
