# When two clocks have to agree

**Daniel John Murray · Bounded Observer R402 · 30 December 2026 · Local research draft**

[Short paper](TwoClocks.pdf) · [Interactive comparison](index.html) · [Programme overview](../Where-we-stand-R402.md) · [Previous study](../Draft-R401/README.md)

A controller and a receiver can see a perfect switch at one time and disagree completely about its underlying motion. In a specific finite quantum model, two kinds of economy force a relation between their local clocks. An experiment with only forward waits can test the relation. We give a case that violates it, a second route to it with no frequency-count assumption and an explicit statistical test.

## Read the argument in four parts

1. [Price](Price.md) derives a sharp preparation cost from a control reading and a joint reading. At the absolute minimum two noisy averages can require perfect operator reversal. [Cost checks](price.txt) include counterexamples to reading the raw averages alone as proof of influence.
2. [Route](Route.md) starts with that reversal. At the fewest frequencies for the observed response order, it determines the Hamiltonian on the signal's orbit up to a commuting part. It compares both clocks and gives the converse construction. [Matrix checks](route.txt) include a nonuniform spectrum.
3. [Echo](Echo.md) tests that constraint using an extra unread question. Section 5 gives a prespecified comparison for 2,048 independent preparations. [Computations](echo.txt) cover synthetic examples and statistical design bounds. No experimental data were collected.
4. [Joint](Joint.md) optimizes the order needed for a specified measured route, including boundary targets. It gives a second condition forcing a Clifford orbit even at partial response. [Checks](joint.txt) cover residuals, boundary means and alternative hidden sectors. The general infimum fixes the order of the first nonzero commutator. Physical graph separation is a stronger constraint for some mixtures.

## Four further tests of the premises

| What can go wrong? | Written result | Numerical check |
|---|---|---|
| A readout silently groups different states | [Cause](Cause.md) uses a local intervention to test influence without bounding detector rank. Its fixed generator toggles a remote answer exactly. | [Seven switches and 5,050 frequency triples](cause.txt) |
| A switch can hide different internal machinery | [Minimum](Minimum.md) finds a faster switch. Exact coherent return at the minimum spectral width forces paired hidden levels and a timing curve. | [24 devices and a weaker return](minimum.txt) |
| Two records could be prearranged | [Word](Word.md) gives exact ceilings with limited persistent memory, including a receiver with no fresh source of choices. | [Ordered protocols](word.txt) |
| Cancellations can hide physical links | [Paths](Paths.md) uses controlled rotations, forward waits and a local clock reference to count shortest interaction steps, given control of the parts. | [Timing and path checks](paths.txt) |

These are separate experimental contracts. The first switch is no longer the fastest known realization in this collection. It remains useful because its fixed coupling family illustrates the role of a spectator input. A new proof does not convert a control assumption into a measured fact.

## What was formalized

* [Cause](Cause.lean) checks three scalar statements for the frequencies, timing margin and spectator obstruction. [Compiler log](Cause-log.txt)
* [Orbit](Orbit.lean) checks six operator identities for the reversed component, the Clifford relation and trace factorization. [Compiler log](Orbit-log.txt)
* [Echo](Echo.lean) checks four residual, stability and polynomial statements. [Compiler log](Echo-log.txt)
* [Joint](Joint.lean) checks five chord, equality, last-vector and curvature steps. [Compiler log](Joint-log.txt)

The full operator arguments, analytic continuation, statistics, variational reasoning and physical interpretations are written mathematics. These checks do not constitute a Lean derivation of the programme. No independent physical confirmation is claimed.

## Replay

Extract the whole edition, keeping the sibling folders and the programme overview. From this folder run the following commands in a trusted environment.

```text
python -B verify.py
python -B verify.py --numeric
python -B verify.py --numeric --lean PATH_TO_FORMAL
```

[The verifier](verify.py) first checks [file digests](SHA256SUMS.txt), internal links and the declared Lean reports. The second command adds eight calculations with single-threaded numerical libraries. Each calculation has a same-name text log. The last command recompiles all four Lean files with warnings as errors and compares each named report. Each Lean file has a corresponding log with the suffix -log.txt.

The reference environment used Python 3.11.9, NumPy 2.3.3 and SciPy 1.16.2. Exact text comparisons may be sensitive to platforms and library builds. Use an already built checkout of the [formal project](https://github.com/thantiklermcirony/bounded-observer/tree/15f96dfe326a6c7d63c5ea7a9b3cbd4dfca117fe/papers/one-law-2026-12-17/formal) at Lean 4.37.0-rc2 and Mathlib revision 6ab08a033f29692d52a38863426c26b85ddbd89e. The verifier checks the pins and kernel sources. No network fetch is part of the calculation.

The [paper source](paper_source.py) is a separate optional build. In a working copy run Python 3.12 with ReportLab 4.4.9 and pass a directory containing the Cambria and Calibri font files listed in the source. It writes TwoClocks.pdf in the current directory. The packaged PDF is covered by the manifest. Layout and file identity can vary with fonts and versions.
