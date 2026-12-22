# Reproducing the reader and its limits

[Research guide](README.md) · [New entrance](../00-INSIDE.html) · [Verification script](verify.py) · [Checksums](SHA256SUMS.txt) · [Prior build](../One-Proof/Checks.md)

## Scope

The edition preserves every file in the preceding Whole Law bundle. The SHA-256 of that ZIP is af61035e31d8e86c4de2d158a9ba5b2fe87b38b614f8f920eae8b36f5f6d6354. This edition adds the entrance and this directory. The cumulative manifest uses paths from the extraction root and omits itself. It provides a consistency check. It is unsigned.

The 17 sources in [InsideKernel](../One-Proof/InsideKernel/Law.lean) are the pinned public import tree from [GitHub](https://github.com/thantiklermcirony/bounded-observer/tree/c6bf12fe34bd38f21261844b8117775915718c28/papers/one-law-2026-12-17/formal). Their [original notice](../One-Proof/LICENSE) is included. The prior local results and this continuation have their own dates. The scripts operate locally. The archive is a research edition, with no private manuscript PDFs or execution caches.

## From the ZIP

Extract the **whole** archive. Open 00-INSIDE.html in a browser. The replay reads the same fixed 2,048 integer phase indices as [precision.py](precision.py) and recomputes the complex mean by direct summation at the selected step. The guide line marks 0.1 on the magnitude axis. The numerical error uses the full complex difference. The switch points in the text come from a full scan.

The test environment was Windows, Python 3.12.14, NumPy 2.3.5, SciPy 1.17.0 and python-flint 0.9.0. With Python assertions enabled and those packages installed, run in Internal-Paths

    python -B verify.py

This checks all file hashes in the cumulative manifest, new document links and exact text output from every calculation below. Last digits or line formatting can differ on other platforms. The source-level tolerances, independent integer calculations and interval checks are more informative in that case. Do not change expected output to clear an unexplained discrepancy.

For Lean use leanprover/lean4:v4.37.0-rc2 and Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e. With built Mathlib and dependencies on LEAN_PATH and the pinned toolchain active, run

    python -B verify.py --rebuild

This builds the 17 dependencies, the earlier [WholeLaw](../One-Proof/WholeLaw.lean) and all ten new modules in order. The temporary build takes precedence over existing project modules and excludes external InsideKernel directories. With only the 17 precompiled dependencies already on the path, use --lean instead. The alternative Lake environment setup is in [the prior checks](../One-Proof/Checks.md). Add --previous only to rerun the prior verifier and the older Selection-Clock calculations with their additional dependencies.

## What Lean covers

| Module | Checked declarations | Substance |
|---|---:|---|
| [Heat](Heat.lean) · [log](Heat-log.txt) | 5 | A strict endpoint contrast from one positive returning walk |
| [Inside](Inside.lean) · [log](Inside-log.txt) | 11 | Observable completeness test, two-path traces and reference cancellation |
| [Sectors](Sectors.lean) · [log](Sectors-log.txt) | 10 | Exponential of the full two-sector matrix in the transported frame and the terminal comparison |
| [Realize](Realize.lean) · [log](Realize-log.txt) | 10 | Contractions, coisometric output ports and existence of comparison reports for valid models |
| [Capacity](Capacity.lean) · [log](Capacity-log.txt) | 8 | Exact span, indefinite replay obstruction and [the combined equivalence](Capacity.lean#L172) |
| [Precision](Precision.lean) · [log](Precision-log.txt) | 2 | Compactness forces an excessively large real overlap eventually along a fading direction |
| [Central](Central.lean) · [log](Central-log.txt) | 8 | Opposite signs at the centre and the overlap of the character tables |
| [Holonomy](Holonomy.lean) · [log](Holonomy-log.txt) | 11 | General eigenphase identities, exact exception and eight thermal readings |
| [Select](Select.lean) · [log](Select-log.txt) | 3 | [The single reconstruction, memory and candidate selection statement](Select.lean#L33) |
| [Blind](Blind.lean) · [log](Blind-log.txt) | 9 | Sign without an absolute phase or determinant, scalar obstruction and example arithmetic |

The 77 new declarations each have an axiom report. The allowed list is propext, Classical.choice and Quot.sound. The check treats warnings as errors on the ten modules and WholeLaw, compares every report and rejects proof placeholders. The combined theorem imports the exact chain, including Capacity, Central and Holonomy. Precision builds on Capacity as a separate result. Blind imports Select and gives the phase-independent test under a smaller set of access assumptions. The quantitative logarithmic bounds, construction attaining the exact rank bound, physical implementation and numerical experiments remain outside the formal theorem.

## Calculations

| Source | Transcript | Independent check |
|---|---|---|
| [gauge.py](gauge.py) | [values](gauge.txt) | Compare finite menu criteria with enumeration |
| [transport.py](transport.py) | [values](transport.txt) | Full Hamiltonian transfer versus ordered branch products |
| [ledger.py](ledger.py) | [values](ledger.txt) | Return dynamics, conditional entropy and blank counts |
| [equilibrium.py](equilibrium.py) | [values](equilibrium.txt) | Full thermal matrices versus scalar path spectra and a mismatched field |
| [stationary.py](stationary.py) | [values](stationary.txt) | All three readout probabilities, conservation, isometry and Gibbs return |
| [segments.py](segments.py) | [values](segments.txt) | Product Gram rank versus constructed gates on all subintervals |
| [power.py](power.py) | [values](power.txt) | Binomial error versus 192-bit interval matrices and a signed random walk |
| [channel.py](channel.py) | [values](channel.txt) | Two-use witness, six-mode common carrier and binomial error for the shuffled pair |
| [loops.py](loops.py) | [values](loops.txt) | Central grid, general eigenphases and thermal operators for both candidates |
| [precision.py](precision.py) | [values](precision.txt) | Full interval scan by length, direct phase sums and a varying matrix test |

The interval certification applies to the four cold schedule examples through 31 steps. The phase-grid experiment uses floating point. The return at the grid period follows exactly from integer phases. No external observational data were acquired for this edition.
