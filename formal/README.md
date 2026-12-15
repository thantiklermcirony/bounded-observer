# Finite rescue windows: machine-checked core

Supplementary File S1 to D. J. Murray, "Finite rescue windows in NRF2-active cancer: an exact
relation between recovery and commitment", Advances in Redox Research, manuscript
ARRES-D-26-00128.

> **Two libraries live in this folder.** This page describes the first, `RescueWindow.lean`, which
> is the supplementary file of the manuscript named above and is kept byte-for-byte as checked.
> The second, [`BoundedObserver/`](BoundedObserver/README.md), is the machine-checked spine of the
> wider programme: it proves that the four conditions of the composition capstone force a
> rapidity to exist, and it is where proposed extensions are judged. It has its own page.

## What is here

| File | What it is |
| --- | --- |
| `RescueWindow.lean` | The formal statements and proofs: 150 theorems in Lean 4 with Mathlib. |
| `lean-toolchain`, `lakefile.toml`, `lake-manifest.json` | Build files that pin the exact Lean and Mathlib versions. |
| `../.github/workflows/lean.yml` | Rebuilds the file on GitHub's servers on every change to this folder, audits the build log, replays the proofs through the kernel, and shows the result as a tick or a cross. |
| `provenance/` | The configuration files exactly as served by the checking server, with checksums. |

## What the file establishes

`RescueWindow.lean` states the exact deterministic relations of the manuscript as theorems and
proves them. The header of the file lists, equation by equation, which theorems prove which
statement. The file ends with an audit (`#print axioms`) of every theorem.

The Lean proof checker accepts the whole file with no errors and no warnings. Every theorem
depends only on Lean's three standard axioms (`propext`, `Classical.choice`, `Quot.sound`). No
theorem uses `sorry`.

## Where each statement is proved

The table repeats the map in the header of `RescueWindow.lean`. Section and equation numbers are
those of the manuscript. The last row covers the exact expressions added in revision (Section 4.3,
Appendix B.2 and Appendix C.3). The file's other theorems are supporting lemmas.

| Statement in the manuscript | Lean theorems |
| --- | --- |
| Section 3.1, rescaling of the coordinate | `scaling_invariance` |
| Eq. (4), passage time T_c = C / (M sqrt a) | `traj_zero`, `traj_hasDerivAt`, `traj_passageTime`, `traj_gt`, `integral_passage`, `normal_form_passage_time` |
| Section 3.3, shallow and deep asymptotes | `passageTime_shallow`, `passageTime_deep` |
| Eq. (5), effective exponent, its bounds and its limits | `passageTime_hasDerivAt`, `div_lt_arctan`, `effExponent_mem`, `effExponent_tendsto_half`, `effExponent_tendsto_one`, `effExponent_not_monotone` |
| Eq. (6), return rate lambda = 2 M sqrt mu | `drift_eq_zero_iff`, `drift_hasDerivAt_stable` |
| Eq. (7), product, ceiling and limit | `product_eq`, `mirror_product`, `product_mem`, `product_tendsto_two_pi` |
| Eqs. (8) to (10), (B1), (B2), affine criterion | `affine_identity`, `affine_admissible`, `sections_of_line`, `sections_unique`, `affine_converse`, `affine_criterion`, `line_of_two_points` |
| Eq. (11), error amplification | `transform_hasDerivAt` |
| Eq. (12), interval and sharpness | `passageTime_bounds`, `passageTime_sharp`, `same_rate_different_time` |
| Eq. (13), held-out forecast | `passageAngle_eq_atan2`, `forecast_eq_atan2`, `passageAngle_eq`, `forecast_eq` |
| Eq. (14), three-rate forecast and its line | `three_rate`, `line_of_rates`, `three_rate_line` |
| Eq. (15), transit offset | `passageTime_offset_bound`, `passageTime_offset` |
| Section 4.4 | `rate_sq_linear`, `rate_sq_not_identifying`, `product_unequal_mobility`, `product_linear_mobility`, `product_tendsto_two_pi_of_mobility`, `product_kink`, `kink_example` |
| Section 4.5, Eq. (16) | `riccati_ratio`, `riccati_eigen`, `riccati_rotation`, `gap_mul_half_turn` |
| Section 5.1 and Appendix B.3, calculus steps only | `rescaled_flow`, `reporter_branch_slope`, `slope_sq_scaling`, `noise_diagnostic`, `cubic_reporter_rate`, `backward_first_order`, `mean_correction_coefficient` |
| Section 5.3, rescue latency | `product_latency`, `product_latency_tendsto` |
| Appendix B.2, rescue basin, Eq. (B3), time-dependent mobility | `rescue_coordinate`, `rescue_relaxation`, `rescue_drift_sign`, `known_mobility`, `clock_hasDerivAt`, `clock_passage` |
| Appendix B.2, counterexample and speed bound | `counterexample`, `contDiff_mult`, `mult_flat`, `counterexample_smooth`, `counterexample_arrives_early`, `positive_region_trajectory`, `modified_shallow`, `passage_speed_bound` |
| Appendix C.2, derivative used in the section fit | `product_hasDerivAt_section`, `log_product_hasDerivAt` |
| Appendix D, pulse order | `generator_sq`, `pulse_det`, `pulse_solves`, `pulseL_eq`, `pulseC_eq`, `pulseH_eq`, `endpoint_LCH`, `endpoint_LHC`, `endpoint_ratios`, `pulse_summaries`, `LCH_never_crosses`, `LHC_ends_below`, `LHC_crosses`, `rev_rev`, `rev_mul`, `rev_pulse`, `rev_prod`, `crossing_neg_iff`, `crossing_rev`, `crossing_reverse` |
| Expressions added in revision | `mobility_bias`, `product_threshold_error`, `three_rate_threshold_error`, `two_effExponent`, `three_rate_sensitivity`, `product_sensitivity` |

## What it does not establish

* Everything is conditional on the model: the local normal form dx/dt = M (mu - x^2) with constant
  positive mobility M and common positive sections A and B. Each theorem states every hypothesis
  it uses. Nothing in the file says that cells, or any other system, obey that model. That is an
  experimental question.
* Not covered: the stochastic statements themselves (Section 5 and Appendix B.3; only the calculus
  steps inside them are checked), the approximate phase integral of Eq. (20), the simulations and
  benchmarks (Appendix C), the data reanalysis (Appendix A), and the decimal values quoted in the
  paper, except the 9.54 percent of Section 4.4 and the fractions of Appendix D.
* A proof checker confirms that each formal statement follows from its hypotheses. It cannot
  confirm that a formal statement says what the corresponding equation in the paper says. That
  comparison is for a human reader, and the header of the file is laid out for it.

## The check that was run

* Lean 4 v4.37.0-rc2 (toolchain `leanprover/lean4:v4.37.0-rc2`, Lean commit
  `97c12b4b3a30da846df0acb6ea9bedffa21428ea`)
* Mathlib commit `6ab08a033f29692d52a38863426c26b85ddbd89e`
* Where: the public Lean server live.lean-lang.org, project `MathlibDemo` ("Latest Mathlib")
* When: 7 December 2026, 22:25:54 to 22:26:12 UTC (the morning of 8 December 2026 in Sydney)
* Result: 150 messages, all informational (the axiom audit, one per theorem, in file order);
  0 errors; 0 warnings
* The server's `lake-manifest.json` and `lean-toolchain` were read immediately before and
  immediately after the run and were identical. Copies are in `provenance/`.
* SHA-256 of `RescueWindow.lean`:
  `53c3c9300ecce08831222679b13ae149135c3f6bdbdf06661e264de938c61223`

## Re-running the check

### In a browser, with nothing to install

1. Open https://live.lean-lang.org/#project=MathlibDemo
2. Replace the contents of the editor with the contents of `RescueWindow.lean`.
3. Wait for the file to finish checking. It took under 20 seconds on 8 December 2026.

Expected: no errors or warnings, and 150 informational messages of the form
`'RescueWindow.<name>' depends on axioms: [propext, Classical.choice, Quot.sound]`.

That server follows the newest Mathlib, so in time the file may need small adjustments to check
there. The pinned build below does not change.

### Pinned build on your own machine

Requires `git` and `elan`, the Lean version manager. From this folder:

    lake exe cache get
    lake build

`lake exe cache get` downloads Mathlib's prebuilt files for the pinned commit, which take several
gigabytes of disk space. `lake build` then checks `RescueWindow.lean`. Expected: the build
completes, printing the same 150 informational lines, no line that begins `error:`, and no
warning that carries a line number in `RescueWindow.lean`.

One line beginning `warning:` is printed, twice, by the build tool and not by the proof checker:

    warning: RescueWindow.lean: imports `Mathlib` from package `mathlib`, which is designed for
    use with the module system; consider adding `module` to the start of this file

It is a packaging advisory. It has no line number and concerns no theorem. Because of it,
`lake build --wfail`, which turns every warning into a failure, fails at this pinned version.
As first written on 8 December 2026, this README said to expect no line beginning `warning:`
from this route. That expectation was written before the route had been run, and the first run
(below) showed the advisory. A copy of the README that still carries the earlier wording is out
of date on this one point only.

Do not run `lake update`: it is not needed, and the pinned versions are already recorded.

These build files reproduce the configuration of the server used for the check above. As of
8 December 2026 the check had been run on that server only, and not yet through this local route.
The pinned build was first run on 15 December 2026, on GitHub's servers (next section).

### On GitHub

This folder is checked by [`.github/workflows/lean.yml`](../.github/workflows/lean.yml) in the
repository root, on GitHub's servers, on every change to `formal/`. It shows the result as a tick
or a cross. Each run:

1. installs the pinned Lean, fetches Mathlib's prebuilt files for the pinned commit, and builds
   `RescueWindow.lean` from scratch with `lake build`;
2. audits the build log with
   [`.github/scripts/lean_audit.py`](../.github/scripts/lean_audit.py) (until 15 December 2026
   this script was named `audit_lean_build.py` and covered this file alone). The audit
   fails unless the file's SHA-256 equals the checksum above, the file contains no `sorry`, no
   `native_decide` and no declared axiom, the log has no error and no warning other than the
   packaging advisory quoted above, and each of the 150 audited theorems has a report listing
   only `propext`, `Classical.choice` and `Quot.sound`;
3. replays the compiled file through the Lean kernel with `leanchecker`, the checker shipped
   with Lean.

Record of runs:

| Date | Run | Result |
| --- | --- | --- |
| 15 December 2026 | [49439336004](https://github.com/thantiklermcirony/bounded-observer/actions/runs/49439336004) | First pinned build. The file compiled and all 150 axiom reports were printed, each listing only the three standard axioms. The run was marked failed because it used `--wfail` and the build tool printed the packaging advisory. |
| 15 December 2026 | [49459863273](https://github.com/thantiklermcirony/bounded-observer/actions/runs/49459863273) | Passed: build, log audit (150 of 150 reports, 0 errors, 0 warnings from the file) and kernel replay. |

This section and the note on the advisory were added in this repository on 15 December 2026.
`RescueWindow.lean` is byte-for-byte the file checked on 8 December 2026.

## How the proofs were written

The formal statements and proofs were written with AI assistance (Anthropic Claude) under the
author's direction. The Lean kernel checks every step, and its verdict does not depend on how a
proof was written.

## Two results stated more sharply than in revision R1

* Eq. (15). `passageTime_offset_bound` makes the remainder explicit. For every a > 0,
  0 < T_c - [2 pi / lambda - (1/M)(1/A + 1/B)] < (a / (3 M)) (1/A^3 + 1/B^3).
* Section 3.3. `effExponent_not_monotone` proves that for A = 100 and B = 1 the effective exponent
  at a = 64 is smaller than at a = 1. The decimal values quoted in the paper remain numerical
  evaluations.
