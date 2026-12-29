# One bit before the first message

**Daniel John Murray · Bounded Observer R400 · 30 December 2026 · Local research draft**

[Interactive experiment](index.html) · [Whole programme](../Where-we-stand-R400.md) · [Main theorem](Main.md) · [Previous study](../Draft-R399/README.md) · [Verification](verify.py)

A device is unable to convey the chosen letter when the rest is fully random. Prepare just one bit of joint order along the route, before anyone has chosen a message. With the same physical motion the receiver can now read the letter perfectly. In the examples, replacing any necessary share of the pattern by a random qubit silently destroys that ability.

We ask what the observer can infer about this preparation from successful delivery. Exact entropy efficiency forces a particular relation between the original sign, the final read and the stored order. Counting how many distance layers participate gives a frequency and timing test. The conditions include finite quantum mechanics, one fixed generator, a specified division into parts, a particular source and a silent reference. A different alphabet, auxiliary records, active control and reusing a preparation are genuine changes to the question.

## Routes through the argument

| Read | What it establishes | Check |
|---|---|---|
| [Main](Main.md) | Joint bound on preparation, distance, visible frequency span and time, with an entire response curve at equality | [Entropy proof support](Cost.lean) and [layer count](Grade.lean) |
| [Layers](Layers.md) | Spin models attaining each intermediate exponent and the additional cost of independent supplies | [Matrix tests](layers.py) and [log](layers.txt) |
| [Margins](Margins.md) | Error allowance, nonzero reference and a stronger cost when the receiver spectrum limits arrival | [Tests](margin.py) and [log](margin.txt) |
| [Prepare](Prepare.md) | Circuits, the cost of assembling a parity state and a pulse with controlled local interactions | [Simulations](prepare.py) and [log](prepare.txt) |
| [Repeat](Repeat.md) | Two observers facing a persistent unknown sign, including a code for coherent transmission | [Tests](repeat.py) and [log](repeat.txt) |
| [Context](Context.md) | Related discoveries, alternative encodings and the coherent one-link counterexample | [Endpoint checks](repeat.txt) |
| [Contrast](Contrast.md) | An exploratory comparison of phase estimates in a published six-qubit experiment and a proposed follow-up | [Coordinates and extraction](phase.py) and [log](phase.txt) |

## Three distinct experiments

The [two-string construction](Layers.md) gives the adjustable distance-layer example and powers the [interactive page](index.html). The [exchange mirror](Context.md) is another model with a different choice of sender and receiver. The [published experiment](Contrast.md) measured the phase of transferred states with individual settings of the interior sites. It supplies a comparison for the parity mechanism. Its data do not establish the proposed entropy optimum or the validity of a theory of everything.

## Scope of the checks

[Cost.lean](Cost.lean) verifies [six declarations](Cost-log.txt) including the logarithmic estimate and row rigidity. [Grade.lean](Grade.lean) verifies [three](Grade-log.txt) for the occupied layers and matrix powers. [Records.lean](Records.lean) verifies [four](Records-log.txt) for counting distinguishable cases, the bias bound and cancellation through a reply. These are supporting steps. The operator reductions, spectral theorem applications, construction, pulse estimates and empirical interpretation remain written mathematics and analysis.

The phase calculation uses published estimates digitized from Figure 3c of the cited preprint. The other four calculations are synthetic. Test counts measure computation, with no new laboratory trials. The programme remains open.

## Replay

Extract the whole edition, keeping the sibling folders and the programme overview. From this folder run the following commands in a trusted environment.

```text
python -B verify.py
python -B verify.py --numeric
python -B verify.py --numeric --lean PATH_TO_FORMAL
```

[The verifier](verify.py) first checks [file digests](SHA256SUMS.txt), internal links and the declared Lean reports. The second command adds five calculations with single-threaded numerical libraries. Each Python source has a same-name text log. The last command recompiles all three Lean files with warnings as errors and compares each named report. Each Lean file has a corresponding log with the suffix -log.txt.

The reference environment used Python 3.11.9, NumPy 2.3.3 and SciPy 1.16.2. Exact text comparisons may be sensitive to platforms and library builds. Use an already built checkout of the [formal project](https://github.com/thantiklermcirony/bounded-observer/tree/15f96dfe326a6c7d63c5ea7a9b3cbd4dfca117fe/papers/one-law-2026-12-17/formal) at Lean 4.37.0-rc2 and Mathlib revision 6ab08a033f29692d52a38863426c26b85ddbd89e. The verifier checks the pins and kernel sources. No network fetch is part of the calculation.

For the optional figure extraction use the separate command in [Contrast](Contrast.md). The local check used Python 3.12 with pdfplumber 0.11.9, Pillow 13.0.0 and NumPy 2.3.5. The document is identified by version and digest. The default offline replay works from the listed marker positions.
