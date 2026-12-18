# Lean verification receipts

[Proof directory](README.md) · [How to check the new model](echo/README.md)

## Existing libraries · GitHub Actions

The public [commit aafa40b12ab9e91af06878f4d6e6476261b8ecda](https://github.com/thantiklermcirony/bounded-observer/commit/aafa40b12ab9e91af06878f4d6e6476261b8ecda) has three successful proof runs. The GitHub job records show successful fresh builds, axiom audits, checks of the ledger at that commit, and replay through the Lean kernel.

| Scope | Public declarations in the matched audit lists | Run | Job |
| --- | ---: | --- | --- |
| Composition and rescue windows | 170 + 150 | [50025447333](https://github.com/thantiklermcirony/bounded-observer/actions/runs/50025447333) | [Successful](https://github.com/thantiklermcirony/bounded-observer/actions/runs/50025447333/job/154209321612) |
| The One Law | 810 | [50025447219](https://github.com/thantiklermcirony/bounded-observer/actions/runs/50025447219) | [Successful](https://github.com/thantiklermcirony/bounded-observer/actions/runs/50025447219/job/154209320699) |
| From inside | 682 | [50025447340](https://github.com/thantiklermcirony/bounded-observer/actions/runs/50025447340) | [Successful](https://github.com/thantiklermcirony/bounded-observer/actions/runs/50025447340/job/154209320726) |

### Source comparison

During preparation on 18 December 2026, all **99 tracked files** in the following paths matched their Git blob identifiers at the tested commit, byte for byte. The same paths were unchanged through [e88b4347f8107620b2e68c9223461f5ca2646c16](https://github.com/thantiklermcirony/bounded-observer/commit/e88b4347f8107620b2e68c9223461f5ca2646c16). That later push ran the site and general tests only.

| Compared paths | Files | Lean sources |
| --- | ---: | ---: |
| [formal/](../formal/) | 29 | 20 |
| [papers/one-law-2026-12-17/formal/](../papers/one-law-2026-12-17/formal/) | 35 | 31 |
| [papers/from-inside-2026-12-17/formal/](../papers/from-inside-2026-12-17/formal/) | 29 | 23 |
| [Living map extractor](../papers/from-inside-2026-12-17/living-map/MapAll.lean) | 1 | 1 |
| [.github/scripts/lean_audit.py](../.github/scripts/lean_audit.py) and [one_law_audit.py](../.github/scripts/one_law_audit.py) | 2 | 0 |
| [.github/workflows/lean.yml](../.github/workflows/lean.yml), [one-law.yml](../.github/workflows/one-law.yml) and [from-inside.yml](../.github/workflows/from-inside.yml) | 3 | 0 |

The comparison includes all 75 earlier Lean sources. The map extractor is an analysis tool outside the three theorem audits. The private helper in Diary has no separate public axiom report. These receipts apply to the earlier proof sources and ledger at the recorded commit. Revised ledger references and the new standalone model require their own checks after upload.

## Proposed link echo · local Lean verification

One new [Lean source](echo/LinkEcho.lean) contains twelve named declarations. The direct file check succeeded with Lean 4.37.0-rc2 on Windows. A second run using the same source with additional axiom reports in memory covered all twelve declarations. The only dependencies reported were `propext`, `Classical.choice` and `Quot.sound`.

* The source SHA-256 at review was `73fe4ee6c190068c4f9ce8a9c9fd8f2808d1659b0eac4049ca806a4ebfe0eafe` with LF line endings.
* Replay with `python proofs/build_index.py --check --verify-echo` using the pinned compiler.
* The [new workflow](../.github/workflows/echo-proof.yml) repeats this check. Its first hosted run is pending.

The receipt covers the conditional algebra. Experimental preparation, control and observation remain independent questions.
