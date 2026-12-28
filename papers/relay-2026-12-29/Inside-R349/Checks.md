# Reproducing R349

[Guide](README.md) · [Programme overview](Overview.md) · [File manifest](SHA256SUMS.txt) · [Verifier](verify.py)

Extract the complete archive. Keep Inside-R341 through Inside-R349, Two-copies-R343 and Input-R344 beside one another. This preserves the linked results and their original sources. Avoid changing byte order or line endings. The verifier pins all ten reference folders. Commands run from Inside-R349 unless otherwise stated. Run Python with assertions enabled.

| Command | Coverage |
|---|---|
| **python -B verify.py --portable** | Python 3.11 standard library. Checks file hashes, local links, stored Lean reports and the exact arithmetic duration study. |
| **python -B verify.py** | Also replays the six NumPy studies. Reference Python 3.11.9 and NumPy 2.3.3. |
| **python -B verify.py --browser PATH** | Adds [the offline viewer](index.html) via Playwright using a Chromium executable at PATH. BROWSER_PYTHON can specify a second Python executable. [Test](check_view.py) · [Results](view.txt) |
| **lake env python -B PATH/verify.py --lean** | From the [reference formal project](https://github.com/thantiklermcirony/bounded-observer/tree/0fdb27c6de50bc2a17bbd9c55c30078ebb478dbc/papers/one-law-2026-12-17/formal), with Mathlib built, replace PATH by the absolute Inside-R349 directory. Recompile each source with warnings as errors and compare all dependency lines. |

The build used Lean 4.37.0-rc2 and Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e. Scripts compare output text with outer whitespace stripped. Other numerical libraries may differ in the final printed digits. The verifier compiles the local Lean modules in a temporary directory.

## What Lean verifies

Seven files contain **69 checked statements**. The number includes intermediate lemmas. Each log prints every named theorem's axioms. The verifier checks the names, rejects unfinished proof markers and compares the rebuilt logs. The dependencies are restricted to standard Lean axioms.

| Source and log | What is formal |
|---|---|
| [Counts](Counts.lean) · [11](Counts-log.txt) | Local plate factorization, recovery of coherent products and connections through nonzero settings. |
| [Phases](Phases.lean) · [8](Phases-log.txt) | Pairwise compatibility and a single unit complex root on a finite support, including the precise ambiguity. |
| [Moment](Moment.lean) · [10](Moment-log.txt) | Products from shorter words, comparison at common durations, a consistent phase and the quadratic bound. Imports Counts and Phases. |
| [Span](Span.lean) · [8](Span-log.txt) | Column dependence, recurrence and equality of all later Gram entries from finite data. |
| [Port](Port.lean) · [7](Port-log.txt) | The combined theorem **Port349.predict** imports Moment and Span. Given two isometries, equal initial squared norms, a dependence at n in one system and equal probabilities through the bound, all three-setting programs agree in probability. A list of H settings represents H+1 steps. |
| [Ready](Ready.lean) · [3](Ready-log.txt) | Norm identity for the projected notebook vector, orthogonal records and perfect return criterion. Complex notebooks can be viewed as real inner product spaces. The circuit reduction is on paper. |
| [Contact](Contact.lean) · [22](Contact-log.txt) | Algebraic reachability, attainable matrix units, remaining commutant and supplied swaps. Multiplicity counts and the generic assignment argument are on paper. |

The combined implication is about the specified mathematical models. Neither physical access to the exact probabilities nor the emergence of the apparatus is a Lean conclusion. The inference from the founding representation to an actually prepared ray uses the additional input in [section 2 of the paper](Port.md). The formal proof does not take the founding law as its only premise.

## Executable checks

| Script and result | Scope |
|---|---|
| [horizons.py](horizons.py) · [log](horizons.txt) | 97 exact examples checking the shorter [duration bound](Horizons.md), recurrence and weighted translations. |
| [port.py](port.py) · [log](port.txt) | 25 fixtures, 1,250 later forecasts, optional exhaustive checks at short depths. [Adaptive derivation](Algorithm.md). |
| [limits.py](limits.py) · [log](limits.txt) | Regression tests for premature rank termination and a tiny comparison. A longer sequence separates two particular alternatives. [Bounds](Limits.md). |
| [room.py](room.py) · [log](room.txt) | Fixed clock, pointer, retained bit and two wirings. Also 29,644 short programs on cyclic shifts. [Model](Room.md). |
| [contacts.py](contacts.py) · [log](contacts.txt) | Exact assignments, numerical contact ranks, hidden phases and examples of failed coverage. [Counting proof](Contacts.md). |
| [web.py](web.py) · [log](web.txt) | Local trace comparisons, determinant changes, aliases and the ring where separation disappears. [Derivation](Web.md). |
| [local_web.py](local_web.py) · [log](local_web.txt) | All 216 wait triples for each marking, exact tails, hidden frequency, invisible bond and recovery of principal minors. [Inverse theorem](Local.md). |

The probability examples use simulated devices with known truth. The displayed tolerances are regression thresholds, with no interpretation as confidence intervals. The duration improvement, optimal order examples, sparse learner, amplification, programmed circuit and network inverse have mathematical arguments and calculation checks. They are outside the complete formal implication in Port.lean. No independent physical experiment or external referee report is included.
