# Lean verification receipts

[Proof directory](README.md) · [Check link echo](echo/README.md) · [Check IDA](ida/README.md)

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
* The [standalone workflow](../.github/workflows/echo-proof.yml) repeats this check. [Hosted run history](https://github.com/thantiklermcirony/bounded-observer/actions/workflows/echo-proof.yml) records the status for each revision.

The receipt covers the conditional algebra. Experimental preparation, control and observation remain independent questions.

## IDA · local Lean verification

The [IDA models](ida/README.md) passed local verification with Lean 4.37.0-rc2 on Windows. Each source imports only `Std`. The verifier inspected all 28 named declarations, including two private helpers, with warnings treated as errors. All reported dependencies belong to `propext`, `Classical.choice` and `Quot.sound`.

| File | Public | Private | SHA-256 at review, UTF-8 with LF endings |
| --- | ---: | ---: | --- |
| [FollowUp](ida/FollowUp.lean) | 4 | 0 | `b5b1ef0405f7450d6c4a540dd2b37738bc0b87f522322fecd98b1a224271c85a` |
| [IDAGain](ida/IDAGain.lean) | 11 | 2 | `cc28bdf95c69c87593193ae697c3673ea9c36bc4b5f921fd38e4f31109bae52d` |
| [ReturnModel](ida/ReturnModel.lean) | 11 | 0 | `f9a2282af5096da9a19a53f37238e5670fc5357095be14f61040c8ad2bdbb6e8` |

Replay with `python proofs/build_index.py --check --verify-ida`. The [workflow](../.github/workflows/echo-proof.yml) runs the same command in a separate step. This receipt covers the local run only. The conditional mathematics makes no finding about a person's health.
