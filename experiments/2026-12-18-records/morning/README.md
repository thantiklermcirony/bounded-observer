# What can a return measurement establish?

18 December 2026 · Exploratory notes on [the earlier public edition](https://github.com/thantiklermcirony/bounded-observer/tree/e88b4347f8107620b2e68c9223461f5ca2646c16) · [Current premises and limits](https://github.com/thantiklermcirony/bounded-observer/blob/4753353cbbaead0b7f61842c146f1b14f03e9bf1/docs/assumptions.md)

A clock records a round trip taking its reading from 1 to 9. The outward and return factors could be 3 and 3, or 1.5 and 6. Both explain the same observation. To infer the intermediate reading of 3 we need reciprocity in calibrated units. The three documents ask how far such extra assumptions reach.

- [Scientific review](Bounded-Observer-scientific-review.pdf) is a five-page AI assessment. It separates a conditional finite-matrix result from additional probability and gravity premises. Its historical scorecard has 4 passes, 9 failures and 8 unscored forecasts. Overlapping targets and selective scorability limit interpretation. It supplies no independent peer review.
- [Comparison protocol](Observer-comparison-protocol.md) asks how to compare assumptions, coding costs and performance on unfamiliar problems. The team experiment remains an unregistered proposal. The retrospective colour rankings vary with the permutation set. They measure no significance for the theory.
- [Lab notebook](Observer-Lab/README.md) develops working derivations **[D]** about return order, reciprocal clocks, memory, positivity at finite copy number and historical colour matches. Numerical examples test selected consequences. The new arguments have no Lean verification here. A proposed physical identification would fail if independently inferred records predicted a route order contradicted beyond calibrated uncertainty under the stated relay conditions. No such trial is reported.

## Local checks

With Python 3.12 and NumPy, run the following from this directory. The optional last argument points to the project's public dependency export.

```sh
python Observer-Lab/run_checks.py --basic
python Observer-Lab/run_checks.py
python check_context.py
python check_context.py /path/to/living-map/theorems.tsv
```

Both notebook runs passed. The context check reproduced a Brier score of 0.334936 and the illustrative transit times 1.5708 and 1.3508. For the 15 original theorem names, 14 are linked in either direction, four reach the law by following references and five reach the broader set. Later edits changed that list. The checker fixes the original names so changing the prose cannot change the target set. Connectivity alone cannot establish logical necessity. The protocol's two colour enumerations gave ranks 1/14,400 and 1/144 under all three stated coefficient choices.

## Original SHA-256 digests

The first two documents are unchanged. All 17 notebook files matched their source archive on extraction. Six Markdown pages were subsequently formatted for GitHub math display. The code and saved results keep their original bytes.

| Source | SHA-256 |
|---|---|
| Bounded-Observer-scientific-review.pdf | `f8217084b7f312a296a33fe6642afad382db9270446e0649f69e9dd54cea1f26` |
| Observer-comparison-protocol.md | `f44fdd6ca40c64267cd4dffceb37b87fd2510261941e123c079f74c4fab2151d` |
| Observer-Lab.zip | `9e2c3cb4c7196122d47ef9603aa54f6c5ea537271060b8e471c5154737a9edcf` |
