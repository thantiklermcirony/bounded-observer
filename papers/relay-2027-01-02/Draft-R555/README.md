# R555 · From common additions to one record model

**[Main result](Split.md) · [Finite counterexamples](Failures.md) · [Late tag calibration](Device.md) · [Lean source](Split.lean) · [Reports](Split-log.txt)**

What if a detector is allowed its own background count? Adding equal alternatives to each input can still reveal the structure of a quadratic score when it changes the second output by a repeatable amount. The score of a single input may contain an additive part too. Only the measured excess from pairing alternatives goes into the matrix representation.

## What has to hold

A single scale for the scores, composable lists, two nonnegative outputs with a specific response to redistributed and common additions, and access to arbitrarily large finite counts. To reconstruct one model across menus requires journey composition, reversal of labels, endpoint permutations, agreement on cycle scores, idle scaling and short duplicate tests. The assumed positive reading of one idle sets the dimension scale. No premise supplies a unique dynamics or a physical implementation.

## Verification

[31 targets](Questions.in) · [Comparator](compare.py) · [Configuration](comparator.json) · [Replay](verify.py) · [Checksums](SHA256SUMS.txt)

The solution imports the unchanged R553 chain [Base](Base.lean), [Relative](Relative.lean) and [Archive](Archive.lean), plus the [R554 certificate](Markers.lean). There are 129 prerequisite declarations in the reports. They are reused. The 31 new targets are extracted from the solution statements. The optional checks compare their types and proof dependencies and deliberately change a conjunction to a disjunction in the reconstruction target. Only the challenge side contains placeholders. The solution contains none. This checks proof validity against the supplied targets. It cannot validate the physical meaning of the targets.

Use Python 3.11 or later with assertions enabled. The numerical replays use the standard library. For proof replay, build InsideKernel.Law in the [pinned founding project](https://github.com/thantiklermcirony/bounded-observer/tree/ed516a7d74aa1bb938a6b74c397c61a6c1f41e22/papers/one-law-2026-12-17/formal) with Lean 4.37.0-rc2 and its pinned Mathlib. Run in a trusted copy.

~~~text
python -B verify.py --numeric
python -B verify.py --lean PATH_TO_FORMAL --compare
~~~

[Integer examples](lists.py) · [Results](lists.txt) · [Device examples](device.py) · [Results](device.txt)

Daniel John Murray · 1 January 2027 · AI-assisted research draft. No physical trial or independent scientific review.
