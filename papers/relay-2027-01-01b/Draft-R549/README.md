# Can two laboratories use the same reference?

**Daniel John Murray · Bounded Observer R549 · 1 January 2027 · Research in progress**

[Main paper](Reference.md) · [Exact calculation](reference.py) · [Transcript](reference.txt) · [File digests](SHA256SUMS.txt)

The first lab records how two operations behave together. A second lab has a reference that works perfectly by itself. Can the two laboratories combine their operations without changing the rules that gave meaning to the first lab's records?

For a specific two-level example, the best possible joint score is −½. The reference in isolation can reach −1. One careful distinction does much of the work. Performing a turn twice in sequence and applying it separately to two targets in one batch are different tests.

The paper gives the precise assumptions, the proof of compatibility with a perfect reference, a sharp error bound at every size and a limit on joint use that the first laboratory can obtain from its own records. It assumes the R548 mixture result and gives the exact decomposition required at the start. The full argument for that decomposition is in Draft-R548/Mixture.md in the combined edition.

## Reproduce

Run **python -B reference.py** with Python 3.11 and enabled assertions. It uses only the standard library. Compare the output to the transcript. The cases include repeated labels, distinct settings giving the same reference score and the sharpness constructions. The finite searches illustrate the argument. They do not certify its general form.

These are written mathematical results with exact arithmetic checks. No additional Lean theorem is claimed here. There are no laboratory measurements. The criterion applies to an extension preserving the score laws even on joined words. An experimenter could instead discover that those laws fail, the claimed common calibration is absent, or the two sets of records cannot be combined.
