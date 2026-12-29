# What can a device tell us about its own parts?

**Daniel John Murray · Bounded Observer R396 · Local research draft · 29 December 2026**

[Programme overview](../Where-we-stand-R396.md) · [Previous result](../Draft-R395/Memory.md) · [Deadline law](../Draft-R394/Pairs.md)

A pair of independent systems can reproduce an entire timing curve associated with two controls on one quantum bit. Asking a question halfway through the motion distinguishes the mechanisms. The central result identifies the algebra responsible for changing the answers on the space reachable by the observer. The model is finite quantum mechanics. No laboratory data were taken.

## Read the main result in four steps

1. [Controls](Controls.md) begins with a table of returns and flips at one waiting time. A minimum spectral spread or an independently calibrated strength bound gives a rule for the size and structure of the device. Tripling the strengths exposes the limit of the one-time test.
2. [Fringes](Fringes.md) removes the strength condition using two exact time intervals and a question in the middle. Section 5 gives the rival that reproduces every uninterrupted curve.
3. [Delays](Delays.md) allows an unknown faithful initial state. The observer chooses when to ask the first question. The correlations between different times yield a recurrence.
4. [Reachable](Reachable.md) starts even from a pure state. A random preliminary sequence replaces the full-support assumption on exactly the accessible subspace. Its last example proves why the mean duration of the sequence can be misleading.

For measurement errors see [Random times](RandomTimes.md) on high-frequency alternatives and [Robust](Robust.md) on algebraic errors and dimension bounds. These results concern different assumptions. There is no uniform finite-data reconstruction of every reachable generator.

## Two related questions

**What is the free motion?** [Agreement](Agreement.md) compares clocks when no common motion is supplied. [Fields](Fields.md) tests additivity using two known local field patterns. [Speed test](SpeedTest.md) challenges a proposed law with a counterterm and two pulse axes. These studies require their own controls. A binary table by itself supplies neither a SWAP interaction nor the ability to cancel a Hamiltonian.

**What can be learned if only memory remains?** [Return](Return.md) solves the disjoint-contact version of R395 with one reader bit inspected at the deadline. [Contact](Contact.md) supplies its perturbation estimate. [Rigidity](Rigidity.md) obtains exact identification by a different single exchange, with sample bounds under bounded interaction order. [Schedule](Schedule.md) and [its extension](ScheduleReturn.md) count the different preparations and contacts required. [Fluctuations](Fluctuations.md) studies a single count over many reader bits for a particular family of alternatives.

## What is formalized?

The six Lean sources contain 88 named theorem reports. These are components of the reasoning above. The experiments, general reconstructions, thermodynamic estimates and interpretations remain written arguments pending review.

| File | Reports | Scope |
|---|---:|---|
| [Delays](Delays.lean) | 13 | Exact and approximate Gram recurrences, transfer under an injective weighting |
| [Fringes](Fringes.lean) | 23 | Sign extraction for a pair of commuting questions given acceleration, half-period and parity identities |
| [Controls](Controls.lean) | 28 | Splitting, commutant, dimensions and inner products given the sign relations |
| [Fields](Fields.lean) | 8 | Two-axis gap and absorption inequalities |
| [SpeedTest](SpeedTest.lean) | 4 | Geometric inequality and scalar estimate from action and variance inputs |
| [Contact](Contact.lean) | 12 | Norm, averaging and sign estimates used in Return |

## Replay

Extract the whole edition, keeping the sibling folders and the programme overview. From this folder run the following commands in a trusted environment.

```text
python -B verify.py
python -B verify.py --numeric
python -B verify.py --numeric --lean PATH_TO_FORMAL
```

[The verifier](verify.py) first checks [file digests](SHA256SUMS.txt), internal links and the declared Lean reports. The second command adds 14 synthetic calculations with single-threaded numerical libraries. Each Python source has a same-name text log. For example, [the graph enumeration](graph.py) checks [all 1,099 labelled graphs through five controls](graph.txt). The last command recompiles all six Lean files with warnings as errors and compares each named report. Each Lean file has a corresponding log with the suffix -log.txt.

The reference environment used Python 3.11.9, NumPy 2.3.3 and SciPy 1.16.2. Exact text comparisons may be sensitive to platforms and library builds. Use an already built checkout of the [formal project](https://github.com/thantiklermcirony/bounded-observer/tree/15f96dfe326a6c7d63c5ea7a9b3cbd4dfca117fe/papers/one-law-2026-12-17/formal) at Lean 4.37.0-rc2 and Mathlib revision 6ab08a033f29692d52a38863426c26b85ddbd89e. The verifier checks the pins and kernel sources. No network fetch is part of the calculation.
