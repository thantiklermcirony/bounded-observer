[All studies](../../ORDER.md) · [Original source](../../collection/Internal-Paths/Checks.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Reproducing the reader and its limits

[Research guide](README.md) · [New entrance](../../collection/00-INSIDE.html) · [Verification script](../../collection/Internal-Paths/verify.py) · [Checksums](../../collection/Internal-Paths/SHA256SUMS.txt) · [Prior build](../One-Proof/Checks.md)

## Scope

The edition preserves every file in the preceding Whole Law bundle. The SHA-256 of that ZIP is af61035e31d8e86c4de2d158a9ba5b2fe87b38b614f8f920eae8b36f5f6d6354. This edition adds the entrance and this directory. The cumulative manifest uses paths from the extraction root and omits itself. It provides a consistency check. It is unsigned.

The 17 sources in [InsideKernel](../../collection/One-Proof/InsideKernel/Law.lean) are the pinned public import tree from [GitHub](https://github.com/thantiklermcirony/bounded-observer/tree/c6bf12fe34bd38f21261844b8117775915718c28/papers/one-law-2026-12-17/formal). Their [original notice](../../collection/One-Proof/LICENSE) is included. The prior local results and this continuation have their own dates. The scripts operate locally. The archive is a research edition, with no private manuscript PDFs or execution caches.

## From the ZIP

Extract the **whole** archive. Open 00-INSIDE.html in a browser. The replay reads the same fixed 2,048 integer phase indices as [precision.py](../../collection/Internal-Paths/precision.py) and recomputes the complex mean by direct summation at the selected step. The guide line marks 0.1 on the magnitude axis. The numerical error uses the full complex difference. The switch points in the text come from a full scan.

The test environment was Windows, Python 3.12.14, NumPy 2.3.5, SciPy 1.17.0 and python-flint 0.9.0. With Python assertions enabled and those packages installed, run in Internal-Paths

    python -B verify.py

This checks all file hashes in the cumulative manifest, new document links and exact text output from every calculation below. Last digits or line formatting can differ on other platforms. The source-level tolerances, independent integer calculations and interval checks are more informative in that case. Do not change expected output to clear an unexplained discrepancy.

For Lean use leanprover/lean4:v4.37.0-rc2 and Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e. With built Mathlib and dependencies on LEAN_PATH and the pinned toolchain active, run

    python -B verify.py --rebuild

This builds the 17 dependencies, the earlier [WholeLaw](../../collection/One-Proof/WholeLaw.lean) and all ten new modules in order. The temporary build takes precedence over existing project modules and excludes external InsideKernel directories. With only the 17 precompiled dependencies already on the path, use --lean instead. The alternative Lake environment setup is in [the prior checks](../One-Proof/Checks.md). Add --previous only to rerun the prior verifier and the older Selection-Clock calculations with their additional dependencies.

## What Lean covers

| Module | Checked declarations | Substance |
|---|---:|---|
| [Heat](../../collection/Internal-Paths/Heat.lean) · [log](../../collection/Internal-Paths/Heat-log.txt) | 5 | A strict endpoint contrast from one positive returning walk |
| [Inside](../../collection/Internal-Paths/Inside.lean) · [log](../../collection/Internal-Paths/Inside-log.txt) | 11 | Observable completeness test, two-path traces and reference cancellation |
| [Sectors](../../collection/Internal-Paths/Sectors.lean) · [log](../../collection/Internal-Paths/Sectors-log.txt) | 10 | Exponential of the full two-sector matrix in the transported frame and the terminal comparison |
| [Realize](../../collection/Internal-Paths/Realize.lean) · [log](../../collection/Internal-Paths/Realize-log.txt) | 10 | Contractions, coisometric output ports and existence of comparison reports for valid models |
| [Capacity](../../collection/Internal-Paths/Capacity.lean) · [log](../../collection/Internal-Paths/Capacity-log.txt) | 8 | Exact span, indefinite replay obstruction and [the combined equivalence](../../collection/Internal-Paths/Capacity.lean#L172) |
| [Precision](../../collection/Internal-Paths/Precision.lean) · [log](../../collection/Internal-Paths/Precision-log.txt) | 2 | Compactness forces an excessively large real overlap eventually along a fading direction |
| [Central](../../collection/Internal-Paths/Central.lean) · [log](../../collection/Internal-Paths/Central-log.txt) | 8 | Opposite signs at the centre and the overlap of the character tables |
| [Holonomy](../../collection/Internal-Paths/Holonomy.lean) · [log](../../collection/Internal-Paths/Holonomy-log.txt) | 11 | General eigenphase identities, exact exception and eight thermal readings |
| [Select](../../collection/Internal-Paths/Select.lean) · [log](../../collection/Internal-Paths/Select-log.txt) | 3 | [The single reconstruction, memory and candidate selection statement](../../collection/Internal-Paths/Select.lean#L33) |
| [Blind](../../collection/Internal-Paths/Blind.lean) · [log](../../collection/Internal-Paths/Blind-log.txt) | 9 | Sign without an absolute phase or determinant, scalar obstruction and example arithmetic |

The 77 new declarations each have an axiom report. The allowed list is propext, Classical.choice and Quot.sound. The check treats warnings as errors on the ten modules and WholeLaw, compares every report and rejects proof placeholders. The combined theorem imports the exact chain, including Capacity, Central and Holonomy. Precision builds on Capacity as a separate result. Blind imports Select and gives the phase-independent test under a smaller set of access assumptions. The quantitative logarithmic bounds, construction attaining the exact rank bound, physical implementation and numerical experiments remain outside the formal theorem.

## Calculations

| Source | Transcript | Independent check |
|---|---|---|
| [gauge.py](../../collection/Internal-Paths/gauge.py) | [values](../../collection/Internal-Paths/gauge.txt) | Compare finite menu criteria with enumeration |
| [transport.py](../../collection/Internal-Paths/transport.py) | [values](../../collection/Internal-Paths/transport.txt) | Full Hamiltonian transfer versus ordered branch products |
| [ledger.py](../../collection/Internal-Paths/ledger.py) | [values](../../collection/Internal-Paths/ledger.txt) | Return dynamics, conditional entropy and blank counts |
| [equilibrium.py](../../collection/Internal-Paths/equilibrium.py) | [values](../../collection/Internal-Paths/equilibrium.txt) | Full thermal matrices versus scalar path spectra and a mismatched field |
| [stationary.py](../../collection/Internal-Paths/stationary.py) | [values](../../collection/Internal-Paths/stationary.txt) | All three readout probabilities, conservation, isometry and Gibbs return |
| [segments.py](../../collection/Internal-Paths/segments.py) | [values](../../collection/Internal-Paths/segments.txt) | Product Gram rank versus constructed gates on all subintervals |
| [power.py](../../collection/Internal-Paths/power.py) | [values](../../collection/Internal-Paths/power.txt) | Binomial error versus 192-bit interval matrices and a signed random walk |
| [channel.py](../../collection/Internal-Paths/channel.py) | [values](../../collection/Internal-Paths/channel.txt) | Two-use witness, six-mode common carrier and binomial error for the shuffled pair |
| [loops.py](../../collection/Internal-Paths/loops.py) | [values](../../collection/Internal-Paths/loops.txt) | Central grid, general eigenphases and thermal operators for both candidates |
| [precision.py](../../collection/Internal-Paths/precision.py) | [values](../../collection/Internal-Paths/precision.txt) | Full interval scan by length, direct phase sums and a varying matrix test |

The interval certification applies to the four cold schedule examples through 31 steps. The phase-grid experiment uses floating point. The return at the grid period follows exactly from integer phases. No external observational data were acquired for this edition.
