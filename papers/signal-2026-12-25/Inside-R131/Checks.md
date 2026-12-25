# Verification and proof map

[Guide](README.md) · [Offline page](index.html) · [Verifier](verify.py) · [Manifest](SHA256SUMS.txt)

Extract a clean copy. Run one command from Inside-R131 with Python assertions enabled.

~~~text
python -B verify.py --portable
python -B verify.py
python -B verify.py --lean
python -B verify.py --lean --browser "path to Chromium executable"
~~~

The portable check compares file digests, local Markdown links and 60 saved theorem reports. The default adds eight standard-library Python transcript replays. The third also compiles six Lean files with warnings treated as errors. The fourth adds the interactive page at four screen widths via Python Playwright and an installed Chromium-family browser. The check needs no network or earlier research folders.

The reference run uses Python 3.12.14, Lean 4.37.0-rc2 and precompiled mathlib at revision 6ab08a033f29692d52a38863426c26b85ddbd89e. Set LEAN_PATH to include mathlib and its compiled dependencies. Logs compare as text. Each printed result is checked for names and dependencies restricted to the standard propext, Classical.choice and Quot.sound or subsets.

| Source | Reports | Scope |
|---|---:|---|
| [Sign](Law/Sign.lean) | 7 | Local logarithmic identity, weighted comparison, gain elimination and matched sign |
| [Power](Law/Power.lean) | 8 | Convex perspective, local midpoint comparison, exponent inequality, strict exclusion and least feasible reciprocal exponent |
| [Echo](Echo/Echo.lean) | 9 | Band errors, clock arithmetic, inversion and interval contraction |
| [Gate](Gate/Gate.lean) | 10 | Transfer, rotation, acceptance and filter inequalities |
| [Flow](Flow/Flow.lean) | 11 | Taper partition, local weighting, calibration, phase lifting and brackets |
| [Blind](Blind/Blind.lean) | 15 | Projector, matching, branch, exposure and resonant inequalities |

The [power theorem](Law/Power.md) explains which integrated response and equality hypotheses enter the Lean result. The [echo](Echo/README.md), [clock](Echo/Clock.md), [join](Echo/Join.md), [finite sweep reader](Flow/Clock.md), [gate](Gate/README.md), [sweep](Flow/README.md) and [near-dark example](Blind/README.md) include analytical arguments outside Lean. The numerical and measurement premises are separate.

The calculation transcripts cover [time profiles](Law/check.txt), [continuous control gaps between samples](Law/power.txt), [clock resources](Echo/bounds.txt), [junctions](Echo/join.txt), [stationary filters](Gate/check.txt), [random sweeps](Flow/check.txt), [finite frequency estimates](Flow/clock.txt) and [hidden channels](Blind/check.txt). Rational bounds are accompanied by floating-point demonstrations where stated. The large trial and register sizes are analytical budgets. The replays do not allocate those registers or perform those trials. No data are transmitted by the offline experiment.
